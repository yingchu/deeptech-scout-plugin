# 由 scripts/build_plugin.py 從 utils/number_audit.py 複製產生，請改原檔後重跑，不要直接編輯本檔。
"""
Phase 2.5 機械式數字驗算（2026-12-11）

LLM 事實查核擅長「這個說法有沒有證據」，但抓不到報告**內部**的算術矛盾。
2026-09-09 量子運算報告就同時寫了：
  - 2023 年 8.6 億美元、CAGR 13–26.6% → 2035 年 500 億美元（實際只到 37–145 億）
  - 各細分市場加總 > 500 億美元的總市場，光雲端一項就等於 500 億

本模組分兩段：
1. extract_claims()：請 LLM 只「抽取」數字主張成 JSON（不判斷對錯）。
2. check_*()：由 Python 驗算——判斷交給程式，不交給 LLM。
另有 unmatched_numbers()：報告中帶單位的數字是否出現在原始證據裡（純字串比對）。

所有函式失敗時回傳空結果，不中斷報告管線。
"""

from __future__ import annotations

import json
import re
from typing import Callable, Iterable

# 隱含終值與宣稱終值相差超過此比例 → 標記（CAGR 四捨五入、年份口徑差異留緩衝）
GROWTH_TOLERANCE = 0.15
# 細分加總超過總額此比例 → 標記
PART_WHOLE_TOLERANCE = 0.05
# 同一指標不同數值相差超過此比例 → 標記
SAME_METRIC_TOLERANCE = 0.05


# ── 1. LLM 抽取 ────────────────────────────────────────────────────────────────

EXTRACT_PROMPT = """你是數據抽取員。請從下列報告中，**只抽取**以下三類數字主張，輸出 JSON，不要判斷對錯、不要補值。

1. growth：同時提到「起始值＋成長率（CAGR）＋終值」或其中三者中的至少兩項的市場規模主張。
   欄位：label, start_value, start_year, end_value, end_year, cagr_low, cagr_high, unit, quote
2. part_whole：某整體的「總額」與其細分項目數值（例如各細分市場規模、各技術的市場區隔表）。
   **總額與細分常寫在不同章節**：細分表格沒有總計列時，請到全文找同一市場的總規模（例如整體市場規模預測），
   把兩者配成一組；whole_label 註明總額出自哪一段。細分項目全部列入 parts。
   欄位：whole_label, whole_value, unit, parts:[{{label, value}}], quote（細分的原文）
3. same_metric：同一個指標（同一定義、同一年份）在報告不同段落出現不同數值。
   欄位：metric, unit, values:[{{value, where, quote}}]

規則：
- 所有金額換算成同一單位，並在 unit 寫明（例如「億美元」）；1 billion = 10 億。
- 百分比寫成數字，例如 13% → 13。
- 缺的欄位填 null。quote 是報告原文片段（≤ 80 字），必須逐字複製。
- 找不到就輸出空陣列。只輸出 JSON 物件：{{"growth": [], "part_whole": [], "same_metric": []}}

報告：
{report}
"""


def _parse_json(text: str) -> dict:
    if not text:
        return {}
    m = re.search(r"\{.*\}", text, re.S)
    if not m:
        return {}
    try:
        data = json.loads(m.group(0))
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def extract_claims(report: str, invoke: Callable[[str], str]) -> dict:
    """invoke(prompt) -> 文字。回傳 {"growth": [...], "part_whole": [...], "same_metric": [...]}。"""
    try:
        data = _parse_json(invoke(EXTRACT_PROMPT.format(report=report)))
    except Exception as e:
        print(f"[number_audit] 抽取失敗：{e}")
        data = {}
    return {k: data.get(k) or [] for k in ("growth", "part_whole", "same_metric")}


# ── 2. Python 驗算 ─────────────────────────────────────────────────────────────

def _num(x):
    try:
        if x is None or x == "":
            return None
        return float(str(x).replace(",", ""))
    except (TypeError, ValueError):
        return None


def _fmt(x: float) -> str:
    return f"{x:,.1f}".rstrip("0").rstrip(".")


def check_growth(claim: dict) -> str | None:
    """起始值 × (1+CAGR)^年數 是否到得了宣稱終值。"""
    s, e = _num(claim.get("start_value")), _num(claim.get("end_value"))
    y0, y1 = _num(claim.get("start_year")), _num(claim.get("end_year"))
    lo, hi = _num(claim.get("cagr_low")), _num(claim.get("cagr_high"))
    if None in (s, e, y0, y1) or s <= 0 or e <= 0 or y1 <= y0:
        return None
    if lo is None and hi is None:
        return None
    lo = lo if lo is not None else hi
    hi = hi if hi is not None else lo
    n = y1 - y0
    end_lo, end_hi = s * (1 + lo / 100) ** n, s * (1 + hi / 100) ** n
    if end_lo * (1 - GROWTH_TOLERANCE) <= e <= end_hi * (1 + GROWTH_TOLERANCE):
        return None
    implied = ((e / s) ** (1 / n) - 1) * 100
    unit = claim.get("unit") or ""
    rate = f"{_fmt(lo)}%" if lo == hi else f"{_fmt(lo)}–{_fmt(hi)}%"
    span = _fmt(end_lo) if lo == hi else f"{_fmt(end_lo)}–{_fmt(end_hi)}"
    return (f"成長率算不到終值：{int(y0)} 年 {_fmt(s)} {unit}以年增 {rate} 推算，"
            f"{int(y1)} 年只有約 {span} {unit}，但報告寫 {_fmt(e)} {unit}"
            f"（要達到需年增約 {implied:.0f}%）。原文：「{claim.get('quote', '')}」")


def check_part_whole(claim: dict) -> str | None:
    """細分加總不可超過總額；多個細分時單一項不應等於總額。"""
    whole = _num(claim.get("whole_value"))
    parts = [(p.get("label", "?"), _num(p.get("value"))) for p in claim.get("parts") or []]
    parts = [(lbl, v) for lbl, v in parts if v is not None]
    if whole is None or whole <= 0 or len(parts) < 2:
        return None
    unit = claim.get("unit") or ""
    total = sum(v for _, v in parts)
    msgs = []
    if total > whole * (1 + PART_WHOLE_TOLERANCE):
        msgs.append(f"細分加總 {_fmt(total)} {unit} 超過總額 {_fmt(whole)} {unit}")
    big = [lbl for lbl, v in parts if v >= whole * (1 - PART_WHOLE_TOLERANCE)]
    if big:
        msgs.append(f"「{'、'.join(big)}」單項就等於或超過總額")
    if not msgs:
        return None
    return (f"部分大於整體（{claim.get('whole_label', '')}）：{'；'.join(msgs)}。"
            f"原文：「{claim.get('quote', '')}」")


def check_same_metric(claim: dict) -> str | None:
    vals = [(_num(v.get("value")), v.get("where", "")) for v in claim.get("values") or []]
    vals = [(x, w) for x, w in vals if x is not None]
    if len(vals) < 2:
        return None
    lo, hi = min(x for x, _ in vals), max(x for x, _ in vals)
    if hi <= 0 or (hi - lo) / hi <= SAME_METRIC_TOLERANCE:
        return None
    unit = claim.get("unit") or ""
    listing = "；".join(f"{w}：{_fmt(x)} {unit}" for x, w in vals)
    return f"同一指標前後不一致（{claim.get('metric', '')}）：{listing}"


def _in_text(value, text: str) -> bool:
    """抽出的數字必須逐字出現在報告裡（容許 8.60 / 8.6、1,234 / 1234）。"""
    v = _num(value)
    if v is None:
        return True  # 缺值由各 check 自行略過
    flat = text.replace(",", "")
    cands = {_fmt(v), f"{v:g}", str(int(v)) if v == int(v) else f"{v}"}
    return any(c and c in flat for c in cands)


_KEY_FIELDS = {
    "growth": lambda c: [c.get("start_value"), c.get("end_value"), c.get("cagr_low"), c.get("cagr_high")],
    "part_whole": lambda c: [c.get("whole_value")] + [p.get("value") for p in c.get("parts") or []
                                                      if isinstance(p, dict)],
    "same_metric": lambda c: [v.get("value") for v in c.get("values") or [] if isinstance(v, dict)],
}


def check_claims(claims: dict, report: str | None = None) -> list[str]:
    """report 有給時，數字不在原文裡的主張整筆略過（防 LLM 抽取時自行計算或編造，
    2026-12-11 實測曾把 500 億的總額抽成原文沒有的 765 億）。"""
    out = []
    for fn, key in ((check_growth, "growth"), (check_part_whole, "part_whole"),
                    (check_same_metric, "same_metric")):
        for c in claims.get(key) or []:
            if isinstance(c, dict):
                if report is not None and not all(_in_text(x, report) for x in _KEY_FIELDS[key](c)):
                    print(f"[number_audit] 略過一筆 {key}：數字不在報告原文中")
                    continue
                try:
                    msg = fn(c)
                except Exception:
                    msg = None
                if msg:
                    out.append(msg)
    return out


# ── 3. 數字 vs. 證據（字串比對）──────────────────────────────────────────────────

_NUM_UNIT = re.compile(
    r"(?<![\d.])(\d{1,3}(?:,\d{3})+|\d+)(?:\.(\d+))?\s*(%|％|億|萬|兆|百萬|千萬|billion|million|B\b|M\b)",
)


_CUR_NUM = re.compile(r"(?:US\$|NT\$|CAD\s?\$|USD\s?|EUR\s?|€|\$|£)\s?(\d{1,3}(?:,\d{3})+|\d+)(?:\.(\d+))?")
# 幣別寫在後面的金額：「999,999 元」「2,500,000 美元」（2026-12-16 補）
_CUR_SUFFIX = re.compile(r"(\d{1,3}(?:,\d{3})+|\d+)(?:\.(\d+))?\s?(?:新台幣|新臺幣|台幣|臺幣|美元|歐元|日圓|日元|英鎊|加幣|人民幣|韓元|元)")


def _variants(intpart: str, frac: str | None) -> set[str]:
    base = intpart.replace(",", "")
    out = {base + (f".{frac}" if frac else "")}
    if len(base) > 3:
        out.add(f"{int(base):,}" + (f".{frac}" if frac else ""))
    return out


def _fmt_num(v: float) -> str:
    return (f"{v:.4f}".rstrip("0").rstrip(".")) if v != int(v) else str(int(v))


# 換算後必須緊接對應單位，避免「67」這種短數字隨處命中
_UNIT_EQUIV = {  # 報告單位 → [(乘數, 證據中的單位 regex)]
    "億": [(0.1, r"\s*(?:B\b|billion|bn\b)"), (100, r"\s*(?:M\b|million|百萬)"), (10000, r"\s*萬")],
    "兆": [(1000, r"\s*(?:B\b|billion|bn\b)"), (10000, r"\s*億")],
    "B": [(10, r"\s*億")], "billion": [(10, r"\s*億")],
    "M": [(0.01, r"\s*億"), (100, r"\s*萬")], "million": [(0.01, r"\s*億"), (100, r"\s*萬")],
    "百萬": [(0.01, r"\s*億"), (1, r"\s*(?:M\b|million)")],
}


def _converted_match(intpart: str, frac: str | None, unit: str, ev: str) -> bool:
    """單位換算後比對：670 億 ↔ $67B、1,922 億 ↔ USD 192.2B、4.5B ↔ 45 億。"""
    try:
        v = float(intpart.replace(",", "") + (f".{frac}" if frac else ""))
    except ValueError:
        return False
    for mult, unit_re in _UNIT_EQUIV.get(unit, []):
        n = _fmt_num(round(v * mult, 4))
        if re.search(rf"(?<![\d.]){re.escape(n)}{unit_re}", ev, re.IGNORECASE):
            return True
    return False


def unmatched_numbers(report: str, evidence: str, limit: int = 15) -> list[str]:
    """報告中帶單位的數字（%、億、萬…），在原始證據裡完全找不到者。

    字串比對（含千分位變體），另做億／兆／B／M／百萬之間的單位換算；用途是提示，不是判決。
    evidence 請傳**未截斷**的全文，否則會誤報。
    """
    if not report or not evidence:
        return []
    # 歐式小數「7690272,5」先轉成「7690272.5」，再拿掉千分位
    ev = re.sub(r"(\d{4,}),(\d{1,2})(?!\d)", r"\1.\2", evidence).replace(",", "")
    seen, out = set(), []
    unit_matches = list(_NUM_UNIT.finditer(report))
    spans = [(m.start(), m.end()) for m in unit_matches]
    # 只有幣別、沒有單位的金額（€2,100,000、$422,478）也要查；與帶單位的重疊就略過
    cur_matches = [m for m in _CUR_NUM.finditer(report)
                   if not any(a <= m.start(1) < b for a, b in spans)
                   and len(m.group(1).replace(",", "")) >= 4]
    cur_spans = [(m.start(1), m.end(1)) for m in cur_matches]
    cur_matches += [m for m in _CUR_SUFFIX.finditer(report)
                    if not any(a <= m.start(1) < b for a, b in spans + cur_spans)
                    and len(m.group(1).replace(",", "")) >= 4]
    for m in sorted(unit_matches + cur_matches, key=lambda x: x.start()):
        token = m.group(0).strip()
        if token in seen:
            continue
        seen.add(token)
        nums = _variants(m.group(1), m.group(2))
        # 前後不可緊接其他數字：「2,100,000」不可因為是「21000000」的子字串就算找到
        if any(re.search(rf"(?<![\d.]){re.escape(n.replace(',', ''))}(?!\d)", ev) for n in nums):
            continue
        if m.re is _NUM_UNIT and _converted_match(m.group(1), m.group(2), m.group(3), ev):
            continue
        start = max(0, m.start() - 20)
        ctx = report[start:m.end() + 10].replace("\n", " ")
        out.append(f"「{token}」在原始證據中找不到（上下文：…{ctx}…）")
        if len(out) >= limit:
            break
    return out


# ── 4. 彙整 ──────────────────────────────────────────────────────────────────

def audit_report(report: str, invoke: Callable[[str], str] | None = None,
                 evidence: str | None = None) -> dict:
    """回傳 {"arithmetic": [...], "unmatched": [...]}；任何一段失敗就留空。"""
    arithmetic = check_claims(extract_claims(report, invoke), report) if invoke else []
    unmatched = unmatched_numbers(report, evidence) if evidence else []
    return {"arithmetic": arithmetic, "unmatched": unmatched}


def format_findings(result: dict) -> str:
    """轉成查核意見格式（編號清單）；沒有發現則回傳空字串。"""
    lines: list[str] = []
    for msg in result.get("arithmetic") or []:
        lines.append(f"[數字驗算] {msg}")
    for msg in result.get("unmatched") or []:
        lines.append(f"[證據比對] {msg}")
    return "\n".join(f"{i}. {x}" for i, x in enumerate(lines, 1))


SENTINEL = "未發現重大問題"


def merge_notes(sections: Iterable[tuple[str, str]]) -> str:
    """合併多位審閱者 / 驗算的意見。

    任何一段有實質內容，就**移除**「未發現重大問題」哨兵字樣——
    下游（UI 計數與 Phase 3 prompt）以這個字樣判斷是否跳過修正。
    """
    kept = [(title, body.strip()) for title, body in sections
            if body and body.strip() and SENTINEL not in body]
    if not kept:
        return f"查核結果：{SENTINEL}。"
    return "\n\n".join(f"### {title}\n{body}" for title, body in kept)
