# Brain-Computer Interfaces Scout Report

> **About this example**: generated automatically by the Deep Tech Scout plug-in on 2026-12-17 as a test run (English request, plus an imported CSV of Taiwan government tech-transfer records). Numbers were checked by code against the source data; **the text and inferences were not reviewed by a human**. It does not represent any organization's position and is not investment or policy advice. Check the original links under "References" before citing.

## 📝 Executive summary

Brain-computer interface (BCI) research in this sample is spread across six technical directions. Most of the public money sits in implant hardware, wearable non-invasive systems and decoding theory [1]. Translation is starting to show in small-business awards (NSF SBIR, NIH SBIR Fast-track) and in clinical speech results reported in top journals [1][5].

The most important change in this data is how quickly intracortical speech neuroprostheses are moving. All of the speech-decoding records in the sample are from the last two years, and the research has shifted from proving that decoding works to cutting calibration time and moving to new users without retraining. "A generalizable speech neuroprosthesis" reports a transformer decoder with a 50% lower word error rate than per-user models that can be fine-tuned on fewer than 200 sentences. In 2026 Nature also ran "Long-term independent use of an intracortical brain–computer interface for speech and cursor control" [2][5]. The catch is that this direction has the least public project funding behind it: one NIH fellowship-scale award against seven papers [1][3][5].

So the question for a reader is this: as speech BCIs move from the lab to daily use, which parts of the stack will hold the value, and where can a Taiwan player plug in?

The answer rests on five signals. (1) Decoder generalization is now the pace-setter. Few-shot cross-subject decoding (Ji-Hoon Heo, Jun-Young Kim) and the generalizable transformer decoder both target the cost of bringing on each new patient [3][5]. (2) Power-constrained on-implant computing is emerging as its own problem. "Low-Rank Recurrent Spiking Encoder for Implantable Speech Brain-Computer Interfaces" designs a spiking encoder because fully implantable devices "run within a tight power budget" [3], and that is a chip-design problem. (3) Electrode longevity is drawing commercialization money: the NIH SBIR Fast-track "Development of an Acoustic Implant Protection System" received award lines of $1204215 and $1035183 to keep electrode impedance from rising [1]. (4) AI middleware for non-invasive BCIs is the largest new award in the set: IN VIRTUALIS LLC's SBIR Phase II at $1,250,000.00 in 2026 [1]. (5) In Taiwan, 「帕金森氏症閉迴路深腦電刺激演算系統」 (closed-loop deep brain stimulation algorithm for Parkinson's disease) from 工研院生醫所 (ITRI Biomedical Technology and Device Research Laboratories) in 2024 is the only recent domestic record. It points to closed-loop neuromodulation, not speech BCI, as Taiwan's current entry point [4].

## 1. Key findings

**Speech BCIs have shifted from accuracy to scalability.** "An Accurate and Rapidly Calibrating Speech Neuroprosthesis" (NEJM, 2024) reported 99.6% accuracy on a 50-word vocabulary after 30 minutes of calibration. It sustained 97.5% accuracy over 8.4 months in a man with ALS who had four microelectrode arrays implanted [5]. The 2026 papers go after a different bottleneck: per-user data. "A generalizable speech neuroprosthesis" fine-tunes on fewer than 200 sentences [5], and the shared-response-model paper adapts across subjects with few examples [3]. Other sources back this up: a 2026 Nature item reports long-term independent use for speech and cursor control [2], and Cell Reports extends decoding to a person with long-standing anarthria and locked-in syndrome [5]. Our judgment is that the field's next competition is over onboarding cost and patient breadth, not peak accuracy. Another reading is that these results come from a few academic trial groups and may not carry over to commercial devices. The next confirming event would be a device company reporting cross-patient decoder reuse in a regulated trial.

**On-implant computing is becoming its own constraint.** The spiking-encoder paper says plainly that dense recurrent decoders do not fit fully implantable power budgets [3]. "From deep brain stimulation to brain–computer interfaces" argues that DBS, BCIs and speech neuroprostheses share one closed-loop stack: sensing, decoding, stimulation or output, power and telemetry, and chronic validation. It says those shared stages set the pace of translation [5]. Inferring from both, low-power neural-decoding silicon is a horizontal component that serves several device types. This matters for a semiconductor-heavy region. Another reading is that decoding stays off-body (on a phone or cloud) and on-implant compute remains minimal. A hardware-aware decoder benchmark or an implant ASIC announcement from a BCI company would settle it.

**Electrode longevity is where SBIR money has gone.** The Acoustic Implant Protection system ran as an NIH SBIR Fast-track with an added ICORPs customer-discovery supplement ($54991). That sequence points to a company preparing to sell to implant makers [1]. Dartmouth College's "Monolithic 3D Neuroelectronics from BEOL Deterministic Rolling" ($364,082.00) borrows back-end-of-line semiconductor processes to build 3D neural probes [1]. Pennsylvania State Univ University Park's I-Corps on patient-specific soft implants ($50,000.00, 2025) targets manufacturing cost [1]. Our judgment is that the chronic-recording problem is being attacked from both maintenance (acoustic) and materials or process (flexible, monolithic 3D) angles. The scout brief flags this direction as cooling (29% of records from the last two years). That may mean the work has moved into private companies rather than slowed down.

**Non-invasive BCIs are drifting toward AI middleware and new sensing modes.** IN VIRTUALIS LLC moved from SBIR Phase I ($295,000.00, 2024) to Phase II ($1,250,000.00, 2026). The Phase II goal is an "artificial intelligence middleware layer that transforms minimal biosignals into context-aware, multi-step actions" [1]. On the research side, 2026 arXiv work covers wearable high-density time-domain fNIRS decoding of visual categories (Gao Wang, Yingying Huang) and functional-ultrasound BCIs through the intact skull (Omer Shalev, Yuval Tamir) [3]. Our judgment is that value in non-invasive BCI is moving from raw signal quality to intent inference layered on weak signals. The opposing view is that EEG-class signals limit any middleware. The Phase II outcome reports will show which is right.

**Brain-to-brain interfacing has unusually broad NSF backing.** Three institutions hold the same HCC award, "Brain to Brain Interfacing Achieving Direct Bidirectional Noninvasive Brain-to-Brain Communication": North Carolina Agricultural & Technical State University ($549,484.00), Northern Illinois University ($599,707.00) and North Carolina State University ($599,707.00) [1]. This is a speculative, early-stage line. It is notable because a multi-site award on such a long-horizon topic shows funder interest beyond restoring lost function. It is better treated as a signal to watch than one to act on.

## 2. Scout map

Investment by record count is heaviest in chronic implant electrodes and in the theory of neural population learning. Speech neuroprostheses are the only direction the scout brief marks as rising, and they rest mostly on papers and news rather than funded projects. Non-invasive applications and EEG and fNIRS decoding are steady, carried by 2024–2026 NSF awards and a dense stream of 2026 arXiv papers. None of the records carries a TRL label, so maturity below is inferred from award type.

| Sub-direction | In one sentence | Projects / papers / news | Lead organizations | Maturity | Momentum |
|---|---|---|---|---|---|
| Chronic implant electrodes and longevity | Flexible, nanoelectronic and wireless electrodes that keep recording for years | 16 / 0 / 1 | Pennsylvania State Univ University Park, Dartmouth College, Baylor University, Brown University | No TRL label; SBIR Fast-track and I-Corps suggest early commercialization | cooling |
| Neural population learning models | Theory of how brains learn BCI control and how decoders should be built | 9 / 4 / 0 | University of Minnesota-Twin Cities, University of Washington, University of Alabama at Birmingham, Oregon State University | No TRL label; basic research (CAREER, CRCNS) | cooling |
| Non-invasive EEG and fNIRS decoding | Signal processing and foundation models for scalp EEG, fNIRS and ultrasound | 4 / 8 / 0 | 中科院飛彈火箭研究所, Lawrence Technological University, 學界科專辦公室 | No TRL label; mostly research papers | steady |
| Intracortical speech neuroprostheses | Decoding attempted speech from implanted arrays into text or synthesized voice | 1 / 7 / 2 | Academic trial groups (author-level in data) | No TRL label; human clinical studies | rising |
| Non-invasive BCI applications | Wearable BCIs for robot control, VR access, stroke rehab and brain-to-brain links | 10 / 0 / 0 | IN VIRTUALIS LLC, North Carolina Agricultural & Technical State University, San Diego State University Foundation, Northern Illinois University | No TRL label; SBIR Phase II is the most advanced | steady |
| Closed-loop stimulation and motor restoration | Bidirectional sensing plus stimulation for movement, sensation and Parkinson's | 5 / 2 / 0 | University of Massachusetts Amherst, 學界科專辦公室, 工研院生醫所 | No TRL label; Taiwan records include prototypes | cooling |

## 3. Direction-by-direction reading

### Intracortical speech neuroprostheses

The strongest records are clinical. "An Accurate and Rapidly Calibrating Speech Neuroprosthesis" (2024) set the accuracy baseline [5]. "A generalizable speech neuroprosthesis" (2026) attacks the training-data burden with a transformer decoder fine-tunable on fewer than 200 sentences [5]. "Decoding intended speech with an intracortical brain-computer interface in a person with long-standing anarthria and locked-in syndrome" (2026) widens the eligible patient group [5]. The only funded project is the NIH award "An articulatory brain-computer interface approach for restoring expressive communication to people with paralysis" (2026, $43752), a fellowship-scale grant [1]. On the computational side, three 2026 arXiv papers by overlapping author groups (Eunyeong Ko, Ha-Na Jo; Ji-Hoon Heo, Jun-Young Kim) cover low-power spiking encoders, few-shot cross-subject adaptation and zero-shot intention decoding [3].

Taken together, the technical frontier has moved to generalization and power. The scout brief's counter-signal applies: papers and news far outnumber funded projects and patents, so public attention runs ahead of visible R&D investment in this sample. Much of the clinical funding likely sits in programs or companies outside these databases. This direction depends on the chronic-electrode work, because long-term independent use needs stable arrays, and on the decoding-theory work in "Neural Decoding for Brain-Machine Interfaces: A Review and Roadmap via the Lens of Signal Separation" [3].

**Question worth digging into**: Which elements of a speech BCI (implant, on-body ASIC, decoder model, language model) are likely to be licensable separately, and who owns each today?

### Chronic implant electrodes and longevity

The largest single funding lines in the dataset belong to the NIH SBIR Fast-track "Development of an Acoustic Implant Protection System to Improve Performance and Longevity of Neural Interfaces" (2022; $1204215, $1035183, $500248), plus an ICORPs supplement of $54991 [1]. Dartmouth College's monolithic 3D neuroelectronics award ($364,082.00, 2024) uses BEOL processing to make 3D probes [1]. Baylor University ($150,000.00) and Brown University ($383,560.00) share "Large-Scale Wireless RF Networks of Microchip Sensors" for implantable microdevice ensembles [1]. Older NIH work, "A Nanoelectronic Strategy for Reliable Chronic Neural Recording" ($342344 per year line), set the research base [1].

Together these show chronic reliability being attacked through maintenance, materials and wireless distributed sensing. The counter-signals in the brief are no patents in the sample and few records from the last two years (29%), so this direction may have gone private. The Nature news item "Neural interface without a scalpel" and the "China and Neuralink step up competition" headline suggest commercial competition is active outside these databases [2].

**Question worth digging into**: Do BEOL-based 3D neural probes, like Dartmouth College's approach, create an opening for semiconductor foundries as electrode suppliers?

### Non-invasive EEG and fNIRS decoding

The 2026 arXiv stream dominates. "NERVE: Noise-Variability-Robust EEG Foundation Model with Soft Electrode-Cortical Interactions" (Hyunwoo Seo, Byeongyeon So) builds a robust EEG foundation model [3]. "Decoding of visual image categories with time-domain fNIRS" (Gao Wang, Yingying Huang) shows wearable visual decoding [3]. "Beyond Reconstruction Error" (Jiwoon Lee, Youngshin Kang) asks whether missing-channel repair keeps decoder predictions intact [3]. On the funded side, Lawrence Technological University bought an fNIRS system with $175,476.00 in NSF instrumentation funds [1]. Taiwan's DoIT records here are older signal-processing work: 「腦電位訊號分離系統及其方法」 (EEG signal separation system and method) from 長庚大學醫學系所 (Chang Gung University, School of Medicine) under 學界科專辦公室 (Academic Technology Development Program Office), 2010, patent granted. The others are 「一種腦電波分析的方法」 (a brainwave analysis method, 2016) and 「小波轉換分析應用於評估腦電波軟體設計」 (wavelet-transform EEG evaluation software, 2014, prototype) from 中科院飛彈火箭研究所 (NCSIST Missile and Rocket Research Division) [4].

The direction is converging on foundation models and robustness to real-world noise. 75% of records come from the last two years. Its link to the non-invasive applications direction is direct: middleware such as IN VIRTUALIS LLC's needs exactly these robust decoders.

**Question worth digging into**: Can Taiwan's existing EEG signal-processing know-how (Chang Gung University, NCSIST) be repositioned toward EEG foundation-model data or edge inference?

### Non-invasive BCI applications

IN VIRTUALIS LLC's progress from SBIR Phase I ($295,000.00, 2024) to Phase II ($1,250,000.00, 2026) is the clearest commercialization path in the sample [1]. San Diego State University Foundation's "A Ubiquitous Brain-Computer Interface for Supplementing Cognitive and Motor Functions" ($497,881.00, 2025) aims for a general-purpose BCI rather than a single-task one [1]. University of Texas at Austin's I-Corps project ($50,000.00, 2024) tests a wearable BCI for in-home stroke rehabilitation [1]. Robot-control research runs at Emory University ($324,028.00) and Florida International University ($480,000.00) [1].

The pattern is a move from single-task BCIs to general, AI-mediated, home-use systems. The brief's counter-signal is that the sample has no patents, so industry uptake is not visible yet. This direction draws on EEG and fNIRS decoding and connects to the stroke-rehabilitation side of closed-loop restoration.

**Question worth digging into**: Does in-home BCI stroke rehabilitation (University of Texas at Austin I-Corps) have a reimbursement and device path that a Taiwan rehabilitation-device maker could follow?

### Neural population learning models

University of Washington's CAREER award "Dissecting and guiding neural population mechanisms of learning" ($345,822.00, 2026) studies how coordinated firing changes during learning, with the aim of speeding recovery [1]. University of Alabama at Birmingham's NCS-FO award ($983,730.00, 2022) maps anterior cingulate dynamics in humans [1]. Michael X Cohen's "An information budget for neural decoding" separates how much information a recording contains from how well a decoder extracts it. The paper notes that decoding accuracy underpins "neural-data regulation" [3].

This is the conceptual layer under every other direction. Its regulatory angle, where decoding accuracy is treated as evidence of what neural data reveals, is an unexpected link to neural-privacy policy. The brief flags it as cooling (46% of records from the last two years), with no patents.

**Question worth digging into**: How might "information budget" metrics shape emerging neural-data privacy rules, and what would that mean for BCI device makers?

### Closed-loop stimulation and motor restoration

University of Massachusetts Amherst's "Closed-Loop Hybrid Intelligence with Optogenetic-Neuromorphic Co-Designed Cell Interfaces" ($425,000.00, 2025) co-designs neuromodulation and neuromorphic devices [1]. In Taiwan, 工研院生醫所's 「帕金森氏症閉迴路深腦電刺激演算系統」 (2024) is the most recent domestic record [4]. 臺灣大學 (National Taiwan University) developed 「超音波無線傳輸裝置及應用超音波無線傳輸裝置之神經刺激器」 (ultrasonic wireless power-and-data neural stimulator, 2010, prototype). It uses ultrasound to deliver both energy and stimulation parameters, which removes battery replacement [4]. The 2026 review "From deep brain stimulation to brain–computer interfaces" puts DBS and BCI on one closed-loop architecture [5].

This direction is where Taiwan's records are most current and most specific. The brief's counter-signals are no patents in the sample and mostly older projects. Ultrasonic power and telemetry ties back to the chronic-implant direction's wireless work.

**Question worth digging into**: What is the transfer and licensing status of ITRI's closed-loop Parkinson's DBS algorithm, and which DBS hardware makers could adopt it?

## 4. Links to Taiwan

Taiwan institutions appear in two directions. In closed-loop stimulation, 工研院生醫所's 2024 closed-loop Parkinson's DBS algorithm and 臺灣大學's ultrasonic wireless neural stimulator prototype give Taiwan an algorithm asset and a wireless-power concept [4]. In non-invasive EEG decoding, 長庚大學醫學系所 holds a granted EEG separation patent, and 中科院飛彈火箭研究所 developed wavelet-based EEG evaluation software and a brainwave analysis method [4]. No Taiwan institution appears in intracortical speech BCIs, chronic electrode hardware or neural population theory in this data.

Outside Taiwan, three kinds of potential partner stand out. Dartmouth College's BEOL-based 3D neural probes [1] are a process-level fit for Taiwan's semiconductor back-end, so they are a candidate for joint development or foundry partnership. The spiking-encoder and few-shot decoding author groups (Eunyeong Ko, Ha-Na Jo; Ji-Hoon Heo, Jun-Young Kim) [3] work on low-power decoder designs that would need custom silicon. IN VIRTUALIS LLC [1] is a likely licensing counterpart or competitor for any Taiwan wearable-BCI or rehabilitation-device maker. Based on these records, we infer that Taiwan's most natural position is component supply (neural ASICs, probe fabrication, wireless power) plus closed-loop neuromodulation algorithms, not full speech-BCI systems.

## 5. Recommended actions

| Watch | Why | Next verifiable event | Time scale |
|---|---|---|---|
| 工研院生醫所 closed-loop Parkinson's DBS algorithm | Only recent Taiwan record; fits the shared DBS–BCI closed-loop stack | Tech-transfer or licensing announcement to a device maker | Near term (within 1 year), based on the 2024 output year |
| IN VIRTUALIS LLC | Largest new award ($1,250,000.00) and a clear Phase I to Phase II path | Phase II product or pilot deployment announcement | Medium term (1–3 years), typical of SBIR Phase II |
| Dartmouth College monolithic 3D neuroelectronics | BEOL semiconductor process applied to neural probes | Publication of 3D probe recordings or a foundry partnership | Medium term (1–3 years), 2024 award |
| Acoustic Implant Protection system (NIH SBIR Fast-track) | Highest funding lines; ICORPs customer discovery done | First commercial partner or regulatory filing | Near term (within 1 year), award lines date from 2022 |
| Speech-BCI decoder generalization (transformer and few-shot groups) | Shift from accuracy to onboarding cost | Cross-patient decoder reuse reported in a multi-participant trial | Medium term (1–3 years), clinical studies under way |

We hold three working hypotheses. First, low-power on-implant decoding will become a distinct chip category, as the spiking-encoder work implies. Second, the commercial value of speech BCIs will tilt toward decoders that generalize across patients. Third, ITRI's closed-loop DBS algorithm can be licensed to non-Taiwan DBS makers.

**Act now**: Contact 工研院生醫所 about the transfer status of the closed-loop Parkinson's DBS algorithm, and map Taiwan foundry and back-end capabilities against Dartmouth College's BEOL rolling process.

**Validate small**: Fund a small benchmark of spiking or low-rank speech-decoder models on existing Taiwan edge-AI silicon, using the published spiking-encoder design as the reference. In parallel, test whether Chang Gung University's EEG separation patent is still enforceable and licensable.

**Keep monitoring**: Track IN VIRTUALIS LLC's Phase II outcomes, NSF brain-to-brain awards (North Carolina Agricultural & Technical State University, Northern Illinois University, North Carolina State University) and long-term independent-use reports in Nature.

## 6. Sub-topics to dig into

- [Sub-topic] Low-power neural decoding chips for implantable speech BCIs: what they mean for Taiwan's IC design houses. The spiking-encoder research frames power as the binding constraint.
- [Sub-topic] BEOL-processed 3D neural probes as a foundry opportunity. Dartmouth College's NSF project uses semiconductor back-end processes Taiwan already runs at scale.
- [Sub-topic] Licensing paths for ITRI's closed-loop Parkinson's DBS algorithm. It is the most recent Taiwan record and sits on the shared DBS–BCI stack.
- [Sub-topic] AI middleware for non-invasive BCIs (the IN VIRTUALIS LLC model) and what it means for Taiwan wearable-device makers. It has the largest new award in the sample.
- [Sub-topic] Neural-data information metrics and emerging neural-privacy rules. "An information budget for neural decoding" links decoding accuracy to regulation.

## 7. Data limitations

This scan used Google News (56 records), US NSF (25), US NIH (20), arXiv (15), Taiwan DoIT tech-transfer records (MOEA) (8) and SciSpace scholarly papers (6). Most of the news (53 items) did not attach to any one direction. Five records were workshops, conferences or education projects and were left unclassified. US federal awards dominate the sample, so US academic groups are overrepresented. Chinese and European BCI programs and private companies, including the Neuralink and China competition mentioned in the news, are visible only through headlines. No patents were collected, so the "no patents" counter-signals may reflect the sample, not real industry absence. Taiwan's DoIT records carry no funding amounts, and some are more than a decade old. No record had a TRL label, so maturity is inferred from award type.

---
**Data sources**
[1] Research projects (NIH / NSF / NASA) (45)
[2] Google News (56)
[3] arXiv (15)
[4] Taiwan DoIT tech-transfer records (MOEA) (8)
[5] SciSpace scholarly papers (6)

---
## References

Source records matched automatically by the titles, organizations and numbers mentioned in the report, with links to the originals. Matching may be incomplete.

**US NIH**

- [An articulatory brain-computer interface approach for restoring expressive communication to people with paralysis](https://reporter.nih.gov/project-details/1F31DC023776-01) ($43752, 2026-09-30T00:00:00)
- [Development of an Acoustic Implant Protection System to Improve Performance and Longevity of Neural Interfaces](https://reporter.nih.gov/project-details/4R44MH131514-02) ($1204215, 2022-09-05T00:00:00)
- [A Nanoelectronic Strategy for Reliable Chronic Neural Recording](https://reporter.nih.gov/project-details/5R01NS102917-03) ($342344, 2017-07-01T00:00:00)

**US NSF**

- [SBIR Phase II: Ai-mediated Neurotechnology for Enhanced Access to Virtual and Physical Reality](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2545788) (IN VIRTUALIS LLC, $1,250,000.00, 08/15/2026)
- [CAREER: Dissecting and guiding neural population mechanisms of learning](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2541111) (University of Washington, $345,822.00, 04/01/2026)
- [HCC: Small: Brain to Brain Interfacing Achieving Direct Bidirectional Noninvasive Brain-to-Brain Communication](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2554482) (North Carolina Agricultural & Technical State University, $549,484.00, 10/01/2025)
- [SHF: Small: A Ubiquitous Brain-Computer Interface for Supplementing Cognitive and Motor Functions](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2452012) (San Diego State University Foundation, $497,881.00, 07/01/2025)
- [NSF-RCF: FET: Small: Closed-Loop Hybrid Intelligence with Optogenetic-Neuromorphic Co-Designed Cell Interfaces](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2426857) (University of Massachusetts Amherst, $425,000.00, 06/15/2025)
- [I-Corps: Translation Potential of Patient-specific and Cost-effective Neural Implants for Neurological Disorder Treatment](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2516179) (Pennsylvania State Univ University Park, $50,000.00, 06/01/2025)
- [HCC: Small: Brain to Brain Interfacing Achieving Direct Bidirectional Noninvasive Brain-to-Brain Communication](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2508624) (Northern Illinois University, $599,707.00, 10/01/2024)
- [Monolithic 3D Neuroelectronics from BEOL Deterministic Rolling](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2347978) (Dartmouth College, $364,082.00, 09/01/2024)
- [Research Infrastructure: MRI: Track 1 Acquisition of a functional near-infrared spectroscopy (fNIRS) system for interdisciplinary cognitive neuroscience](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2408244) (Lawrence Technological University, $175,476.00, 09/01/2024)
- [SBIR Phase I:  Neurotechnology for Enhanced Access to Virtual and Physical Reality](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2423677) (IN VIRTUALIS LLC, $295,000.00, 08/15/2024)
- [HCC: Small: Brain to Brain Interfacing Achieving Direct Bidirectional Noninvasive Brain-to-Brain Communication](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2312853) (North Carolina State University, $599,707.00, 07/15/2024)
- [Collaborative Research: Large-Scale Wireless RF Networks of Microchip Sensors](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2322601) (Baylor University, $150,000.00, 06/01/2024)
- [Collaborative Research: Large-Scale Wireless RF Networks of Microchip Sensors](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2322600) (Brown University, $383,560.00, 06/01/2024)
- [I-Corps: Translation Potential of a Wearable, Brain-computer Interface System for In-home Stroke Rehabilitation](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2420836) (University of Texas at Austin, $50,000.00, 04/15/2024)
- [Non-Invasive Models of Human Brain-Computer-Interface Control of Robots](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2430423) (Emory University, $324,028.00, 01/01/2024)
- [NCS-FO A transformative approach for mapping spatial and temporal dynamics of anterior cingulate function in humans](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2220677) (University of Alabama at Birmingham, $983,730.00, 10/01/2022)
- [Non-Invasive Models of Human Brain-Computer-Interface Control of Robots](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2128465) (Florida International University, $480,000.00, 12/01/2021)

**Taiwan DoIT tech-transfer records (MOEA)**

- 一種腦電波分析的方法 (中科院飛彈火箭研究所, 2016)
- 小波轉換分析應用於評估腦電波軟體設計 (中科院飛彈火箭研究所, 2014)

**Google News**

- [Neural interface without a scalpel - Nature](https://news.google.com/rss/articles/CBMiX0FVX3lxTE9yNkZvQlctc0pXTjVOMXU0QzJqZmFrSHhIUzNfWHRkWVZlTDRkMlppQTBiNk1zd2dZZ3FvZnVRVEFTVnRob0lkQnR5WEpGVUFDam5NS0Y3UklpRU9EeS04?oc=5) (Wed, 25 Nov 2026 08:00:00 GMT)
- [Long-term independent use of an intracortical brain–computer interface for speech and cursor control - Nature](https://news.google.com/rss/articles/CBMiX0FVX3lxTFA5TUN2eFdLenpER2VBWV9iYzR6dy1CNkdUTHYyLVRYUHJmMlcwTjUzNW1Gek9ZbGd0bDU0MlJfTzBzVXd4Z2pid0FTMmxFeU5Mbk9aREM0dHk3clFzUFJF?oc=5) (Mon, 15 Jun 2026 07:00:00 GMT)

**arXiv**

- [An information budget for neural decoding](http://arxiv.org/abs/2612.25541v1) (2026-12-15)
- [Neural Decoding for Brain-Machine Interfaces: A Review and Roadmap via the Lens of Signal Separation](http://arxiv.org/abs/2612.24729v1) (2026-12-15)
- [NERVE: Noise-Variability-Robust EEG Foundation Model with Soft Electrode-Cortical Interactions](http://arxiv.org/abs/2612.23873v1) (2026-12-15)
- [Low-Rank Recurrent Spiking Encoder for Implantable Speech Brain-Computer Interfaces](http://arxiv.org/abs/2612.21597v1) (2026-12-14)
- [Decoding of visual image categories with time-domain fNIRS](http://arxiv.org/abs/2612.20661v1) (2026-12-13)

**SciSpace scholarly papers**

- [An Accurate and Rapidly Calibrating Speech Neuroprosthesis](https://scispace.com/papers/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis-5l8q5rkyw9gf) (2024)
- [Decoding intended speech with an intracortical brain-computer interface in a person with long-standing anarthria and locked-in syndrome](https://scispace.com/papers/decoding-intended-speech-with-an-intracortical-brain-c84lh38ma4od) (2026)
- [A generalizable speech neuroprosthesis](https://scispace.com/papers/a-generalizable-speech-neuroprosthesis-p9pzahbij1a0) (2026)
