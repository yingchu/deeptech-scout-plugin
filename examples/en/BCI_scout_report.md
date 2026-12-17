# Brain-Computer Interfaces Scout Report

> **About this example**: generated automatically by the Deep Tech Scout plug-in on 2026-12-17 as a test run (English request, plus an imported CSV of Taiwan government tech-transfer records). Numbers were checked by code against the source data; **the text and inferences were not reviewed by a human**. It does not represent any organization's position and is not investment or policy advice. Check the original links under "References" before citing.

## 📝 Executive summary

Brain-computer interfaces (BCIs) are moving from laboratory demonstrations toward everyday clinical use. In this scan, US federal funding is concentrated on implanted systems that restore speech and movement, on the hardware and tissue-biology problems that keep those implants working for years, and on a smaller set of non-invasive wearables headed for consumer and rehabilitation markets [1]. Nature reported long-term independent use of an intracortical BCI for speech and cursor control [2], and the NIH-funded 12th International Brain-Computer Interface Meeting describes BCI performance approaching able-bodied typing and speaking [1].

The most important shift in this data is that the bottleneck is no longer decoding accuracy in one patient; it is durability, power and scale. The scout tool places every implant-biocompatibility and closed-loop record in the last two years, and the arXiv papers converge on the same constraints: decoders that fit an implant's power budget, that transfer to new users from a few trials, and that survive electrode failure [1][3].

The question for a reader is therefore which layer of the stack becomes the scarce, licensable asset as speech and motor BCIs approach home use: the electrode and wireless chip, the tissue-compatibility treatment, or the low-power decoder.

The answer from this scan points to five signals. First, IN VIRTUALIS LLC moved from an NSF SBIR Phase I award ($295,000.00, 2024) to a Phase II award ($1,250,000.00, 2026) for an AI middleware layer that turns minimal biosignals into multi-step actions, the clearest commercialization step in the data [1]. Second, NIH is funding miniaturized and wireless stimulation hardware at the top of this sample's award range: NeuroFlex flexible high-density arrays for epilepsy ($953287, 2025) and the RICE rice-grain-sized cortical stimulator for treatment-resistant depression ($824522, 2026) [1]. Third, a cluster of 2026 NIH awards targets the foreign-body response that degrades chronic recordings, from inflammation biology ($581794) to cholinergic signaling ($394915) [1]. Fourth, speech restoration is widening from paralysis to post-stroke aphasia, with an intracortical neuroprosthesis award ($529407) and a personalized language-decoding R01 ($690331) [1]. Fifth, Taiwan's only recent entry is an ITRI closed-loop deep brain stimulation algorithm for Parkinson's disease (2024), which places Taiwan in the closed-loop neuromodulation direction rather than in speech or motor BCIs [4].

## 1. Key findings

**A commercial non-invasive BCI company has cleared the SBIR Phase I to Phase II gate.** IN VIRTUALIS LLC received NSF SBIR Phase I funding in 2024 ($295,000.00) for a bi-directional mind-machine interface aimed at people with paralysis, and Phase II in 2026 ($1,250,000.00) to build an AI middleware layer that converts minimal biosignals into context-aware, multi-step actions for activities of daily living [1]. This is the largest R&D award in the sample. No other source in this scan confirms the product independently. Our judgment is that the company is betting that the value lies in intent-inference software rather than in sensors, which lets it ride on whichever headset wins. The alternative explanation is that Phase II reflects NSF's appetite for accessibility technology more than market pull. A Phase II follow-on, a commercial partnership or a product launch would confirm the commercial path; no further award or announcement within the medium term would weaken it.

**Implant hardware funding is shifting to wireless, flexible and miniaturized form factors.** NIH funded NeuroFlex, wireless, mechanically flexible, stimulation-capable depth and surface high-density microelectrode arrays for epilepsy ($953287, 2025), and RICE, a rice-grain-sized intracranial cortical electrical stimulator targeting treatment-resistant depression where TMS fails to achieve remission in 40-70% of cases ($824522, 2026) [1]. NSF supports Dartmouth College's monolithic 3D neuroelectronics from BEOL deterministic rolling ($364,082.00, 2024) and Pennsylvania State Univ University Park's I-Corps for patient-specific, cost-effective soft neural implants ($50,000.00, 2025) [1]. Nature's long-term independent-use report supports the view that home use is where hardware limits now bite [2]. We judge that the epilepsy and depression indications, not paralysis, may be the first volume markets for these new arrays, because they already have established neurosurgical pathways. An alternative reading is that these are still one-off academic prototypes. The next confirming event would be a first-in-human or early feasibility filing from either program.

**Chronic implant durability has become its own funded research direction.** All four implant-biocompatibility projects are new in 2026 [1]: "Effects of Cortical Implants on Inflammatory and Cell Death Responses" ($581794) addresses the foreign-body response that limits long-term microelectrode stability; a VA-backed synthetic platelet-inspired nanoparticle therapy aims to improve microelectrode recording performance; "Investigating and Augmenting Cholinergic Signaling for Enhanced Neuroprosthetic Performance" ($394915) works on the biological side of decoder performance; and instrumented brain organoid transplantation for chronic stroke ($649688) merges regenerative and recording approaches. Separately, the arXiv paper "Beyond Reconstruction Error" studies how to keep a calibrated EEG decoder working when electrodes fail [3]. Our judgment is that durability is now the gating factor for home-use BCIs. An alternative explanation is that NIH simply rotated funding into a fashionable sub-field. Results showing stable recordings over longer implant periods in animal models would confirm the direction.

**Speech BCIs are expanding from paralysis to aphasia and to data-efficient decoding.** NIH funds "Restoring Speech with an Intracortical Neuroprosthesis for Post-Stroke Agrammatic Aphasia" ($529407, 2026), "Personalized brain computer interfaces for decoding language" ($690331, 2026), an articulatory BCI fellowship ($43752) and "Bayesian time warping for data-efficient communication brain-computer interfaces" ($55114) [1]. arXiv papers in 2026 propose a low-rank recurrent spiking encoder for fully implantable speech BCIs within a tight power budget, few-shot cross-subject intracortical speech decoding, and zero-shot intention decoding focused on the speech planning phase [3]. The Nature report on long-term independent speech and cursor use corroborates the clinical trajectory [2]. Our judgment is that the field is moving from proof of concept to scaling, where few-shot calibration and on-implant decoding matter more than peak accuracy. The alternative is that aphasia, which damages language networks themselves, proves much harder than paralysis. Early feasibility results from the aphasia neuroprosthesis award would confirm or refute this.

**Non-invasive stimulation and sensing are competing to remove surgery from the picture.** NIH funds novel magnetic nanotransducers for non-invasive deep-tissue neural stimulation ($594533, 2026) and an ultra-low-power on-chip machine-learning system for sub-scalp EEG devices ($313321, 2026) [1]. arXiv work demonstrates visual image category decoding with wearable time-domain fNIRS and a 2.5D registration method so that functional-ultrasound BCIs record the same patch of cortex across sessions [3]. Taken together, these define a "minimally invasive" middle tier between scalp EEG and penetrating arrays. The alternative explanation is that these approaches remain far below intracortical signal quality and will stay niche. A head-to-head performance report against intracortical decoding would decide it.

**Taiwan's footprint in this data is narrow and mostly dated.** Four of the five Taiwan records retained by the tool date from 2010–2016: National Taiwan University's ultrasonic wireless neural stimulator (2010), Chang Gung University's brain potential signal separation system (2010), and two NCSIST Missile and Rocket Research Division brainwave analysis methods (2014, 2016) [4]. The only recent entry is ITRI Biomedical Technology and Device Research Laboratories' "Closed-loop deep brain stimulation algorithm system and method for Parkinson's disease" (2024), recorded with a title only and no abstract [4]. Our judgment is that Taiwan has relevant capabilities in ultrasound power transfer and closed-loop stimulation but no visible activity in the speech and motor BCI direction that dominates US funding. The alternative is that this dataset (government tech-transfer records) simply misses university and company R&D. A licensing announcement or clinical partnership for the ITRI algorithm would show whether this capability is moving toward use.

## 2. Scout map

US funding in this scan is spread across seven directions. Non-invasive wearable BCIs and cortical dynamics science carry the most project records, but much of the cortical dynamics count is conferences and education rather than device R&D. The implant-side directions (speech and motor neuroprostheses, wireless implant hardware, biocompatibility, closed-loop neuromodulation) are smaller, but the scout tool places nearly all of their records in the last two years. EEG decoding algorithms are paper-heavy: all of the arXiv decoding papers are from 2026, yet the direction is labeled cooling because its funded projects are older. No direction in this sample has patents, so industry follow-through cannot be observed directly.

| Sub-direction | In one sentence | Projects / papers / news | Lead organizations | Maturity | Momentum |
|---|---|---|---|---|---|
| Speech and motor neuroprostheses | Intracortical BCIs restoring speech, language and movement in paralysis | 6 / 3 / 1 | NIH awardees (institutions not listed); arXiv authors Eunyeong Ko, Ha-Na Jo | Not labeled | steady |
| Wireless implant hardware | Miniaturized, flexible, wireless electrodes and implant chips | 8 / 0 / 0 | Pennsylvania State Univ University Park, Dartmouth College, Baylor University, Brown University | Not labeled | steady |
| Implant biocompatibility and longevity | Reducing tissue response to keep chronic implant recordings stable | 4 / 0 / 0 | NIH awardees (institutions not listed) | Not labeled | steady |
| Closed-loop neuromodulation | Stimulation systems that sense and adapt, including DBS and non-invasive stimulation | 5 / 0 / 0 | University of Massachusetts Amherst, ITRI Biomedical Technology and Device Research Laboratories | Not labeled | steady |
| Non-invasive wearable BCIs | EEG, fNIRS and ultrasound BCIs for rehab, XR and robot control | 11 / 2 / 0 | IN VIRTUALIS LLC, North Carolina Agricultural & Technical State University, San Diego State University Foundation, Northern Illinois University | Not labeled | steady |
| EEG decoding algorithms | Machine learning and signal processing to decode brain signals | 6 / 9 / 0 | NCSIST Missile and Rocket Research Division, University of Minnesota-Twin Cities, Oregon State University, Auburn University | Not labeled | cooling |
| Cortical dynamics science | Basic neuroscience of cortical circuits plus BCI field-building | 10 / 1 / 0 | University of Pittsburgh, University of Washington, Boston College, Colorado State University | Not labeled | steady |

## 3. Direction-by-direction reading

### Speech and motor neuroprostheses

The anchor projects are all NIH awards from 2026: "Personalized brain computer interfaces for decoding language" ($690331), "Restoring Speech with an Intracortical Neuroprosthesis for Post-Stroke Agrammatic Aphasia" ($529407) and "From concepts to tools: improving participant engagement in brain computer interface early feasibility studies" ($424433) [1]. On the motor side, the VA-linked "Development of FES+BMI Neuroprosthesis for At-Home Use for Persons with Chronic Tetraplegia" (2025) combines functional electrical stimulation with an intracortical brain-machine interface to restore brain-controlled hand grasping at home [1]. The brief reports that 100% of this direction's records are from the last two years.

Together these show the field moving from demonstrations in single participants toward home use, new patient groups (aphasia) and trial operations (participant engagement in early feasibility studies). The arXiv work on spiking encoders for implantable speech decoding and on few-shot cross-subject adaptation addresses exactly what scaling requires [3]. The counter-signal in the brief is that there are research projects but no patents in this sample, so commercial follow-through is not visible here. This direction depends directly on the wireless implant hardware and biocompatibility directions: home use needs both a fully implantable device and stable chronic recordings.

**Question worth digging into**: Can few-shot, low-power speech decoders reduce per-patient calibration enough to make speech BCIs viable beyond specialized trial centers?

### Wireless implant hardware

The two largest NIH awards in this direction are NeuroFlex ($953287, 2025), aimed at replacing commercial subdural and stereotactic depth electrodes in epilepsy evaluation, and RICE ($824522, 2026), a rice-grain-sized cortical stimulator for treatment-resistant depression [1]. A fiber implant for long-term deep-brain imaging and manipulation in Alzheimer disease mouse models ($683028, 2026) extends the hardware to research tools [1]. NSF funds Dartmouth College's monolithic 3D neuroelectronics ($364,082.00, 2024) and Pennsylvania State Univ University Park's I-Corps on patient-specific soft implants ($50,000.00, 2025); Baylor University and Brown University hold a shared collaborative award on large-scale wireless RF networks of microchip sensors ($150,000.00 and $383,560.00, 2024), which we treat as a single effort [1].

The common thread is breaking the trade-off between electrode density, network coverage, data transmission and power, which NeuroFlex's abstract names explicitly [1]. The I-Corps award is the only explicit market-discovery step. Counter-signal: no patents in the sample. National Taiwan University's 2010 ultrasonic wireless neural stimulator, which uses ultrasound to deliver both power and stimulation parameters and avoid battery replacement, belongs to this direction and is an early instance of the wireless-power approach [4].

**Question worth digging into**: Which indication, epilepsy monitoring or depression stimulation, will be the first to adopt wireless high-density arrays at volume?

### Implant biocompatibility and longevity

All four projects are 2026 NIH awards: inflammatory and cell-death responses to cortical implants ($581794), synthetic platelet-inspired nanoparticle therapy to improve microelectrode recording performance (VA), augmenting cholinergic signaling for neuroprosthetic performance ($394915), and instrumented brain organoid transplantation for chronic stroke ($649688) [1]. None of the NIH records list the host institution.

These projects treat the brain's foreign-body response as the limiting factor for long-term implant use, a claim made directly in the inflammation project's abstract [1]. The brief lists no counter-signal for this direction, but it is the smallest direction in the map and has no patents. It is the enabling layer for speech and motor neuroprostheses: if the platelet-inspired or cholinergic approaches work, they could become add-on therapies that any implant maker would license.

**Question worth digging into**: Could anti-inflammatory or nanoparticle co-therapies become a licensable add-on for implanted electrode makers?

### Closed-loop neuromodulation

NIH funds novel magnetic nanotransducers for non-invasive deep-tissue stimulation ($594533, 2026) and an ultra-low-power on-chip ML system for sub-scalp EEG devices for real-time intervention in brain disorders ($313321, 2026); NSF funds University of Massachusetts Amherst's closed-loop hybrid intelligence with optogenetic-neuromorphic co-designed cell interfaces ($425,000.00, 2025) [1]. NIH also supports a 2026 conference on electrical stimulation of olfaction, framed as the analogue of cochlear implants for smell ($59682) [1]. From Taiwan, ITRI Biomedical Technology and Device Research Laboratories' closed-loop deep brain stimulation algorithm for Parkinson's disease (2024) is in this direction [4].

The direction is converging on "sense, decide, stimulate" loops implemented on low-power chips. Counter-signal: no patents in the sample, and the ITRI record carries no abstract, so its stage cannot be assessed. This direction links to wireless implant hardware (stimulation-capable arrays) and to EEG decoding (on-chip classifiers).

**Question worth digging into**: What does the ITRI closed-loop Parkinson's DBS algorithm need to reach licensing, and who are the likely device partners?

### Non-invasive wearable BCIs

IN VIRTUALIS LLC's SBIR Phase II ($1,250,000.00, 2026) following Phase I ($295,000.00, 2024) is the standout [1]. San Diego State University Foundation's ubiquitous BCI for supplementing cognitive and motor functions ($497,881.00, 2025) and a brain-to-brain interfacing collaboration funded at North Carolina Agricultural & Technical State University ($549,484.00, 2025), Northern Illinois University and North Carolina State University ($599,707.00 each, 2024) round out the newer work; we treat the brain-to-brain awards as a single collaborative effort [1]. The University of Texas at Austin's I-Corps on a wearable BCI for in-home stroke rehabilitation ($50,000.00, 2024) is a second market-discovery signal [1].

The direction splits between assistive and rehabilitation products (IN VIRTUALIS, UT Austin) and longer-range research (brain-to-brain communication, robot control at Emory University and Florida International University under one shared title) [1]. arXiv work on time-domain fNIRS visual decoding and functional-ultrasound registration shows sensing modalities beyond EEG [3]. The brief's counter-signal is research projects with no patents. This direction depends on EEG decoding algorithms for usable accuracy.

**Question worth digging into**: Is AI intent-inference middleware, rather than sensor hardware, the defensible layer in non-invasive BCIs?

### EEG decoding algorithms

The 2026 arXiv papers dominate: NERVE, an EEG foundation model robust to noise and electrode-cortex variability; "An information budget for neural decoding" by Michael X Cohen, which separates how much information a recording contains from how well a decoder extracts it; a signal-separation review of neural decoding for brain-machine interfaces by Yangang Li and Yueming Wang; HiFuse for EEG visual decoding; and a missing-channel recovery study [3]. NSF funds University of Minnesota-Twin Cities' CAREER award on nonlinear factor analysis ($114,668.00, 2026), which shares its title with an Oregon State University award ($500,000.00, 2022) and likely continues the same program, and Auburn University's manifold-based BCI framework ($194,964.00, 2022) [1].

The brief labels this direction cooling, with 67% of records from the last two years, and flags that it is mostly older projects with few recent additions. Part of this comes from the imported Taiwan records: NCSIST Missile and Rocket Research Division's "A method for brainwave analysis" (2016) and "Software design applying wavelet-transform analysis to brainwave assessment" (2014), and Chang Gung University's brain potential signal separation system (2010) [4]. Read against the 2026 papers, the pattern suggests academic activity has moved to foundation models and robustness, while dedicated funding lags. It feeds every other direction.

**Question worth digging into**: Will EEG foundation models such as NERVE reduce per-user calibration enough to matter for consumer and rehabilitation BCIs?

### Cortical dynamics science

This direction mixes basic neuroscience with field-building. Basic science includes motor-cortex connectivity ($79552, 2025), visual continuity across blinks (two linked awards), University of Washington's CAREER on neural population mechanisms of learning ($345,822.00, 2026) and University of Alabama at Birmingham's anterior cingulate mapping ($983,730.00, 2022) [1]. Field-building includes the 12th International Brain-Computer Interface Meeting ($59434, 2026), Colorado State University's 11th meeting ($29,941.00, 2024), University of Pittsburgh's 2027 workshop on intracortical microstimulation for restoring touch and sight ($20,000.00), and TERC Inc's NeuroVivid career program for neurodivergent youth ($1,297,760.00, 2023) [1].

The largest award here is an education program, not R&D, so this direction's size overstates its technology signal. The Pittsburgh workshop matters because intracortical microstimulation adds sensory feedback, which bi-directional BCIs need. The counter-signal is research projects without patents.

**Question worth digging into**: How close is intracortical microstimulation for restoring touch to being integrated into motor BCIs?

## 4. Links to Taiwan

Taiwan institutions appear in three directions, all through the imported government tech-transfer records [4]. In closed-loop neuromodulation, ITRI Biomedical Technology and Device Research Laboratories' closed-loop deep brain stimulation algorithm for Parkinson's disease (2024) is the most recent and most relevant entry; it parallels the US move toward on-chip closed-loop control seen in the ultra-low-power ML implant project [1][4]. In wireless implant hardware, National Taiwan University's 2010 ultrasonic wireless neural stimulator anticipated today's wireless-power work such as NeuroFlex and RICE [1][4]. In EEG decoding, NCSIST Missile and Rocket Research Division (2014, 2016) and Chang Gung University (2010) hold signal-analysis methods, recorded under the MOEA Technology Development Program for Academia (TDPA) Office for the university items [4].

No Taiwan organization appears in speech and motor neuroprostheses, implant biocompatibility, or non-invasive wearable BCIs in this data. Based on Taiwan's semiconductor and medical-electronics base (inference), the directions most relevant to Taiwan industry are wireless implant hardware and ultra-low-power closed-loop chips: projects such as Dartmouth College's monolithic 3D neuroelectronics from BEOL processing and the sub-scalp ML implant are the kind of chip-level problems where Taiwan suppliers could become partners or licensees. IN VIRTUALIS LLC is a possible partner for Taiwan wearable makers seeking an intent-inference software layer. For ITRI's algorithm, the US closed-loop teams (University of Massachusetts Amherst; the NIH sub-scalp EEG project) are both potential collaborators and competitors.

## 5. Recommended actions

| Watch | Why | Next verifiable event | Time scale |
|---|---|---|---|
| IN VIRTUALIS LLC | Only SBIR Phase I to Phase II progression in the data; largest R&D award ($1,250,000.00) | Commercial partnership, product launch or follow-on funding | Medium term (1–3 years) |
| NeuroFlex (NIH, epilepsy arrays) | Top-funded hardware project ($953287); wireless, flexible, stimulation-capable | First-in-human or early feasibility study announcement | Medium term (1–3 years) |
| RICE stimulator (NIH, depression) | Miniaturized stimulator targeting an indication where TMS often fails | Preclinical results or device filing | Medium term (1–3 years) |
| Post-stroke aphasia neuroprosthesis (NIH) | Extends speech BCIs to a much larger patient group | Early feasibility results | Long term (3+ years) |
| ITRI closed-loop Parkinson's DBS algorithm | Taiwan's only recent BCI-adjacent tech-transfer record | Licensing or clinical partnership announcement | Near term (within 1 year) |
| Implant biocompatibility projects (NIH, 2026) | All new; address the main barrier to chronic use | Published chronic-recording stability results | Medium term (1–3 years) |

Hypotheses to test: (1) the scarce, licensable layer for home-use BCIs will be biocompatibility and low-power decoding, not electrodes alone; (2) epilepsy and depression, not paralysis, will be the first volume indications for new wireless arrays; (3) AI intent-inference middleware, as in the IN VIRTUALIS LLC Phase II, can make non-invasive BCIs useful despite weak signals.

**Act now**: Ask ITRI Biomedical Technology and Device Research Laboratories about the stage and licensing terms of the closed-loop Parkinson's DBS algorithm, and contact IN VIRTUALIS LLC about its middleware for wearable integration.

**Validate small**: Run a technical review of the NeuroFlex and RICE designs and of Dartmouth College's monolithic 3D neuroelectronics against Taiwan foundry and packaging capabilities.

**Keep monitoring**: Track the NIH biocompatibility awards and the aphasia neuroprosthesis for results, and follow outputs from the 12th International Brain-Computer Interface Meeting and the University of Pittsburgh microstimulation workshop.

## 6. Sub-topics to dig into

- [Sub-topic] Wireless high-density implant arrays and what they mean for Taiwan chip and packaging firms: NeuroFlex, RICE and Dartmouth College's 3D neuroelectronics map directly onto semiconductor capabilities.
- [Sub-topic] Closed-loop deep brain stimulation research projects and the position of ITRI's Parkinson's algorithm: the only recent Taiwan record, set against new US closed-loop work.
- [Sub-topic] Implant biocompatibility research projects as a licensable add-on: four new NIH projects target the main barrier to chronic use.
- [Sub-topic] AI intent-inference middleware for non-invasive BCIs: IN VIRTUALIS LLC's Phase II shows where commercial value may sit.
- [Sub-topic] Speech BCI research for post-stroke aphasia: a potential expansion from paralysis to a much larger population.

## 7. Data limitations

This scan used Google News (58), US NSF (25), US NIH (20), arXiv (15) and Taiwan DoIT tech-transfer records (8). Of the eight imported Taiwan records, the tool retained five in the analysis set; the two Chang Gung University biofeedback EEG devices and one NCSIST spectrum-analysis record were not available for grouping and are not discussed. No direction contains patents, and no record carries a TRL label, so maturity cannot be scored. NIH records do not list host institutions, so lead organizations for the implant directions are unnamed. Several NSF titles are shared by collaborative awards and are treated as single efforts. Most news items were general coverage not linked to any direction. Taiwan coverage comes only from government tech-transfer records, mostly from 2010–2016, so it misses current university, hospital and company R&D; some Taiwan names and titles are translated by us where no official English was found.

---
**Data sources**

[1] Research projects (NIH 20 / NSF 25)
[2] Google News (58)
[3] arXiv (15)
[4] Taiwan DoIT tech-transfer records (8)


---
## References

Source records matched automatically by the titles, organizations and numbers mentioned in the report, with links to the originals. Matching may be incomplete.

**US NIH**

- [Effects of Cortical Implants on Inflammatory and Cell Death Responses](https://reporter.nih.gov/project-details/1R01NS151302-01) ($581794, 2026-09-07T00:00:00)
- [Restoring Speech with an Intracortical Neuroprosthesis for Post-Stroke Agrammatic Aphasia](https://reporter.nih.gov/project-details/1DP2DC024816-01) ($529407, 2026-09-02T00:00:00)
- [12th International Brain-Computer Interface Meeting](https://reporter.nih.gov/project-details/1R13DC024083-01) ($59434, 2026-09-01T00:00:00)
- [Personalized brain computer interfaces for decoding language](https://reporter.nih.gov/project-details/1R01DC023940-01) ($690331, 2026-08-25T00:00:00)
- [Investigating and Augmenting Cholinergic Signaling for Enhanced Neuroprosthetic Performance](https://reporter.nih.gov/project-details/1R21NS144682-01A1) ($394915, 2026-07-01T00:00:00)
- [Bayesian time warping for data-efficient communication brain-computer interfaces](https://reporter.nih.gov/project-details/1F30DC023803-01) ($55114, 2026-05-01T00:00:00)
- [From concepts to tools: improving participant engagement in brain computer interface early feasibility studies](https://reporter.nih.gov/project-details/1R01MH137527-01A1) ($424433, 2026-03-01T00:00:00)
- [Development of FES+BMI Neuroprosthesis for At-Home Use for Persons with Chronic Tetraplegia](https://reporter.nih.gov/project-details/1I01RX005072-01A1) (2025-10-01T00:00:00)

**US NSF**

- [Conference: Workshop on Breakthrough Research in Intracortical Dynamics and Galvanizing Exploration of Sensorimotor Technology through Integrating Multi-species Data](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2624028) (University of Pittsburgh, $20,000.00, 01/15/2027)
- [CAREER: Nonlinear Factor Analysis for Sensing and Learning](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2702506) (University of Minnesota-Twin Cities, $114,668.00, 11/01/2026)
- [SBIR Phase II: Ai-mediated Neurotechnology for Enhanced Access to Virtual and Physical Reality](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2545788) (IN VIRTUALIS LLC, $1,250,000.00, 08/15/2026)
- [CAREER: Dissecting and guiding neural population mechanisms of learning](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2541111) (University of Washington, $345,822.00, 04/01/2026)
- [HCC: Small: Brain to Brain Interfacing Achieving Direct Bidirectional Noninvasive Brain-to-Brain Communication](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2554482) (North Carolina Agricultural & Technical State University, $549,484.00, 10/01/2025)
- [SHF: Small: A Ubiquitous Brain-Computer Interface for Supplementing Cognitive and Motor Functions](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2452012) (San Diego State University Foundation, $497,881.00, 07/01/2025)
- [NSF-RCF: FET: Small: Closed-Loop Hybrid Intelligence with Optogenetic-Neuromorphic Co-Designed Cell Interfaces](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2426857) (University of Massachusetts Amherst, $425,000.00, 06/15/2025)
- [I-Corps: Translation Potential of Patient-specific and Cost-effective Neural Implants for Neurological Disorder Treatment](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2516179) (Pennsylvania State Univ University Park, $50,000.00, 06/01/2025)
- [HCC: Small: Brain to Brain Interfacing Achieving Direct Bidirectional Noninvasive Brain-to-Brain Communication](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2508624) (Northern Illinois University, $599,707.00, 10/01/2024)
- [Monolithic 3D Neuroelectronics from BEOL Deterministic Rolling](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2347978) (Dartmouth College, $364,082.00, 09/01/2024)
- [SYMPOSIUM: 11th International Brain-Computer Interface Meeting](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2433860) (Colorado State University, $29,941.00, 09/01/2024)
- [SBIR Phase I:  Neurotechnology for Enhanced Access to Virtual and Physical Reality](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2423677) (IN VIRTUALIS LLC, $295,000.00, 08/15/2024)
- [HCC: Small: Brain to Brain Interfacing Achieving Direct Bidirectional Noninvasive Brain-to-Brain Communication](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2312853) (North Carolina State University, $599,707.00, 07/15/2024)
- [Collaborative Research: Large-Scale Wireless RF Networks of Microchip Sensors](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2322601) (Baylor University, $150,000.00, 06/01/2024)
- [Collaborative Research: Large-Scale Wireless RF Networks of Microchip Sensors](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2322600) (Brown University, $383,560.00, 06/01/2024)
- [I-Corps: Translation Potential of a Wearable, Brain-computer Interface System for In-home Stroke Rehabilitation](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2420836) (University of Texas at Austin, $50,000.00, 04/15/2024)
- [NeuroVivid: Developing and Testing a Maker Experience to Build Interest in Careers in Brain-Computer Interfaces Among Neurodivergent Youth](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2241380) (TERC Inc, $1,297,760.00, 04/01/2023)
- [NCS-FO A transformative approach for mapping spatial and temporal dynamics of anterior cingulate function in humans](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2220677) (University of Alabama at Birmingham, $983,730.00, 10/01/2022)
- [CAREER: Nonlinear Factor Analysis for Sensing and Learning](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2144889) (Oregon State University, $500,000.00, 05/01/2022)
- [CRII:CIF: Towards A Manifold-based Framework for the Brain-Computer Interface](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2153492) (Auburn University, $194,964.00, 05/01/2022)

**Taiwan DoIT tech-transfer records**

- [National Taiwan University's ultrasonic wireless neural stimulator (translated title)](http://www.ee.ntu.edu.tw/profile?id=45) (MOEA Technology Development Program for Academia (TDPA) Office, 2010)
- [Chang Gung University's brain potential signal separation system (translated title)](http://ctlp.cgu.edu.tw/bin/home.php?Lang=zh-tw) (MOEA Technology Development Program for Academia (TDPA) Office, 2010)
- Closed-loop deep brain stimulation algorithm system and method for Parkinson's disease (translated title) (ITRI Biomedical Technology and Device Research Laboratories, 2024)
- A method for brainwave analysis (translated title) (NCSIST Missile and Rocket Research Division, 2016)
- Software design applying wavelet-transform analysis to brainwave assessment (translated title) (NCSIST Missile and Rocket Research Division, 2014)

**arXiv**

- [An information budget for neural decoding](http://arxiv.org/abs/2612.25541v1) (2026-12-15)
- [2.5D registration for functional ultrasound brain-computer interfaces: a novel, computationally feasible approach towards reliable and consistent functional recording](http://arxiv.org/abs/2612.25261v1) (2026-12-14)
