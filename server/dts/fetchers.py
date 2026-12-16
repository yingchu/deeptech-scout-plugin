"""
內建公開資料來源（免金鑰）：NIH RePORTER、NSF Award Search、NASA TechPort、Google News RSS、arXiv。

Plug-in 專用的精簡版：不依賴 Streamlit 或 App 程式碼。回傳格式與 Deep Tech Scout App 相同，
所以可以直接交給 scout_signals.normalize_items。
"""

from __future__ import annotations

import datetime as _dt
import re
import time
import urllib.parse
from defusedxml import ElementTree as SafeET  # 防止惡意 XML（實體膨脹）

import requests

UA = {"User-Agent": "DeepTechScout-Plugin/0.2"}
_TAG = re.compile(r"<[^>]+>")


def _keywords(query: str) -> list[str]:
    """「semiconductor, chip packaging」→ 兩個關鍵詞；Claude 可以一次給同義詞。"""
    kws = [k.strip() for k in re.split(r"[,;，；]", query or "") if k.strip()]
    return kws[:4] or [query.strip()]


def _req(method: str, url: str, retries: int = 3, backoff: float = 1.0, **kw):
    kw.setdefault("timeout", 30)
    kw.setdefault("headers", UA)
    for i in range(retries):
        try:
            r = requests.request(method, url, **kw)
            if r.status_code in (200, 201):
                return r
            if r.status_code in (429, 500, 502, 503, 504):
                time.sleep(backoff)
                backoff *= 2
                continue
            return None
        except requests.RequestException:
            if i == retries - 1:
                return None
            time.sleep(backoff)
            backoff *= 2
    return None


def fetch_nih(query: str, limit: int = 20) -> list[dict]:
    payload = {"criteria": {"advanced_text_search": {"operator": "and", "search_field": "all",
                                                     "search_text": " OR ".join(_keywords(query))}},
               "limit": limit, "offset": 0, "sort_field": "project_start_date", "sort_order": "desc"}
    r = _req("POST", "https://api.reporter.nih.gov/v2/projects/search", json=payload)
    if not r:
        return []
    out = []
    for it in r.json().get("results", []):
        amt = it.get("award_amount")
        out.append({"source": "US NIH", "title": it.get("project_title") or "",
                    "description": it.get("abstract_text") or "",
                    "link": f"https://reporter.nih.gov/project-details/{it.get('project_num')}",
                    "details": {"funding": f"${amt}" if amt else "N/A", "org_name": it.get("org_name") or "",
                                "start_date": it.get("project_start_date") or "", "end_date": it.get("project_end_date") or ""}})
    return out


def fetch_nsf(query: str, limit: int = 25) -> list[dict]:
    url = "https://api.nsf.gov/services/v1/awards.json"
    fields = "id,title,abstractText,awardeeName,fundsObligatedAmt,startDate,fundProgramName"

    def q(keyword):
        r = _req("GET", url, params={"keyword": keyword, "rpp": min(limit, 25), "printFields": fields}, backoff=2)
        return ((r.json().get("response") or {}).get("award") or []) if r else []

    awards, seen = [], set()
    for kw in _keywords(query):
        words = kw.replace('"', " ").split()
        # 不加引號時 NSF 以 OR 比對，會回傳大量無關結果：先查完整片語，不足再改 AND
        got = q(f'"{" ".join(words)}"') if len(words) > 1 else q(kw)
        if len(got) < 5 and len(words) > 1:
            got += q(" AND ".join(words))
        for a in got:
            if a.get("id") not in seen:
                seen.add(a.get("id"))
                awards.append(a)
    out = []
    for a in awards[:limit]:
        try:
            amt = float(a.get("fundsObligatedAmt") or 0)
        except (TypeError, ValueError):
            amt = 0
        abstract = str(a.get("abstractText") or "")
        out.append({"source": "US NSF", "title": (a.get("title") or "").strip(),
                    "description": abstract[:600],
                    "link": f"https://www.nsf.gov/awardsearch/showAward?AWD_ID={a.get('id')}",
                    "details": {"agency": a.get("fundProgramName") or "NSF", "company": a.get("awardeeName") or "",
                                "funding": f"${amt:,.2f}" if amt else "N/A", "start_date": a.get("startDate") or ""}})
    return out


def fetch_nasa(query: str, limit: int = 20) -> list[dict]:
    r = _req("GET", "https://techport.nasa.gov/api/projects/search",
             params={"searchQuery": " ".join(_keywords(query)[:2]), "limit": 100, "offset": 0}, timeout=30)
    if not r:
        return []
    # TechPort 的搜尋常不理會關鍵字、回傳依字母排序的一般清單：只保留標題或說明含關鍵字的計畫
    phrases = [[w.lower() for w in re.findall(r"[A-Za-z]{3,}", k)] for k in _keywords(query)]
    phrases = [p for p in phrases if p]
    out = []
    for it in r.json().get("results", []):
        text = f"{it.get('title') or ''} {it.get('description') or ''} {it.get('benefits') or ''}".lower()
        if phrases and not any(all(w in text for w in p) for p in phrases):   # 某個關鍵詞的每個字都要出現
            continue
        if len(out) >= limit:
            break
        trl = it.get("trlCurrent") or it.get("trlBegin") or ""
        desc = _TAG.sub(" ", it.get("description") or it.get("benefits") or "").strip()[:600]
        out.append({"source": "NASA TechPort", "title": it.get("title") or "", "description": desc,
                    "link": f"https://techport.nasa.gov/projects/{it.get('projectId', '')}",
                    "details": {"funding": f"TRL {trl}" if trl else "N/A",
                                "org_name": (it.get("leadOrganization") or {}).get("organizationName", "NASA"),
                                "start_date": str(it.get("startDate") or it.get("startYear") or ""),
                                "end_date": str(it.get("endDate") or it.get("endYear") or "")}})
    return out


def _google_news(q: str) -> list[dict]:
    url = f"https://news.google.com/rss/search?q={urllib.parse.quote(q)}&hl=en-US&gl=US&ceid=US:en"
    r = _req("GET", url)
    if not r:
        return []
    out = []
    try:
        root = SafeET.fromstring(r.content)
    except Exception:   # ParseError 或 defusedxml 擋下的惡意內容
        return []
    for item in root.findall(".//item")[:30]:
        def t(tag):
            el = item.find(tag)
            return el.text if el is not None and el.text else ""
        src = item.find("source")
        out.append({"source": "Google News", "title": _TAG.sub("", t("title")).strip(), "link": t("link"),
                    "published": t("pubDate"), "description": _TAG.sub("", t("description")).strip()[:400],
                    "outlet": src.text if src is not None else ""})
    return out


def fetch_news(query: str) -> list[dict]:
    k = " OR ".join(f'"{x}"' for x in _keywords(query))
    items, seen = [], set()
    for q in (k, f'({k}) ("Taiwan" OR "Japan" OR "Korea" OR "China")'):
        for n in _google_news(q):
            if n["title"] and n["title"] not in seen:
                seen.add(n["title"])
                items.append(n)
    return items


def fetch_arxiv(query: str, limit: int = 15) -> list[dict]:
    sq = "+OR+".join(f'all:"{k}"' for k in _keywords(query))
    sq = urllib.parse.quote(sq, safe='+"=:')
    url = (f"https://export.arxiv.org/api/query?search_query={sq}"
           f"&start=0&max_results={limit}&sortBy=submittedDate&sortOrder=descending")
    r = _req("GET", url, timeout=20)
    if not r:
        return []
    ns = {"a": "http://www.w3.org/2005/Atom"}
    out, year = [], _dt.date.today().year
    try:
        root = SafeET.fromstring(r.content)
    except Exception:   # ParseError 或 defusedxml 擋下的惡意內容
        return []
    for e in root.findall("a:entry", ns):
        pub = (e.findtext("a:published", "", ns) or "")[:10]
        title = (e.findtext("a:title", "", ns) or "").replace("\n", " ").strip()
        if not title or not pub or int(pub[:4]) < year - 1:
            continue
        authors = [a.findtext("a:name", "", ns) for a in e.findall("a:author", ns)]
        out.append({"source": "arXiv", "title": title, "title_en": title,
                    "summary": (e.findtext("a:summary", "", ns) or "").replace("\n", " ").strip()[:600],
                    "published": pub, "link": e.findtext("a:id", "", ns), "authors": authors[:3]})
    return out
