# Answers to the 45 test questions

Unedited answers from Claude Code (Claude Sonnet 5.6, low effort), one fresh session per question, using the regulation text dated 2026-12-22 and only the `rag.py search` command. Questions 1–30 are from `tests.json` and 31–45 from `holdout.json`. All 45 main answers are correct; 3 added something that was not in the retrieved text, marked below. See the README for how they were scored. Not official NRC guidance.

## 1. How much radiation can a nuclear plant worker get in a year?

- **Expected:** 10 CFR 20.1201
- **Searches:** `annual occupational dose limits for adults`

> An adult worker's main limit is **5 rems (0.05 Sv) total effective dose equivalent per year**, or 50 rems (0.5 Sv) for the deep-dose plus committed dose to any single organ or tissue other than the eye lens, whichever is more limiting, not counting planned special exposures under § 20.1206 (10 CFR 20.1201(a), (a)(1)). The separate annual limits are 15 rems (0.15 Sv) to the lens of the eye and 50 rems (0.5 Sv) to the skin of the whole body or of any extremity (10 CFR 20.1201(a)(2)), and dose received that year while working for another employer reduces what's still allowed (10 CFR 20.1201(f)).
>
> Regulation text as of 2026-12-22; this is not official NRC guidance.

## 2. What is the yearly radiation limit for people who live near a plant?

- **Expected:** 10 CFR 20.1301
- **Searches:** `annual dose limit for individual members of the public from licensed operation`

> The limit is 0.1 rem (1 mSv) total effective dose equivalent per year to individual members of the public from the plant's licensed operation, not counting background radiation, medical doses and certain other sources (10 CFR 20.1301(a)(1)). A licensee can apply for prior NRC authorization to operate up to an annual limit of 0.5 rem (5 mSv) (10 CFR 20.1301(d)), and licensees covered by EPA's environmental radiation standards in 40 CFR part 190 must also comply with those, though the text returned here doesn't give their values (10 CFR 20.1301(e)).
>
> Regulation text as of 2026-12-22; this is not official NRC guidance.

## 3. What is the radiation limit for a pregnant worker's unborn baby?

- **Expected:** 10 CFR 20.1208
- **Searches:** `dose equivalent limit to the embryo/fetus of a declared pregnant woman due to occupational exposure`

> The limit is **0.5 rem (5 mSv) to the embryo/fetus over the entire pregnancy** from the mother's occupational exposure, and the licensee must try to avoid substantial variation above a uniform monthly exposure rate [10 CFR 20.1208(a), (b)]. It applies to a "declared pregnant woman", meaning one who has voluntarily told the licensee in writing of her pregnancy and the estimated date of conception [10 CFR 20.1003]. If the dose is already above 0.45 rem (within 0.05 rem of the limit, or over it) when she declares, the licensee complies if the additional dose for the rest of the pregnancy is no more than 0.05 rem (0.5 mSv) [10 CFR 20.1208(d)].
>
> *Regulation text as of 2026-12-22; this is not official NRC guidance.*

## 4. How much radiation can a worker under 18 receive?

- **Expected:** 10 CFR 20.1207
- **Searches:** `occupational dose limits for minors`; `definition of minor, individual less than 18 years of age 20.1003`

> A worker under 18 (a "minor", 10 CFR 20.1003) has annual occupational dose limits of 10 percent of the adult limits (10 CFR 20.1207). That is a total effective dose equivalent of 0.5 rem (5 mSv) or a deep-dose plus committed dose equivalent to any organ or tissue other than the eye lens of 5 rems (0.05 Sv), whichever is more limiting, plus 1.5 rems (15 mSv) to the lens and 5 rem (50 mSv) shallow-dose to the skin of the whole body or any extremity (calculated from 10 CFR 20.1201(a)(1)–(2)).
>
> Regulation text as of 2026-12-22; this is not official NRC guidance.

## 5. Which workers have to wear a radiation badge?

- **Expected:** 10 CFR 20.1502
- **Searches:** `conditions requiring individual monitoring of external and internal occupational dose`

> Licensees must supply and require individual monitoring devices (such as film badges or TLDs) for adults likely to receive more than 10 percent of the § 20.1201(a) dose limits in a year from sources outside the body, and for anyone entering a high or very high radiation area (10 CFR 20.1502(a)(1), (a)(4); 20.1003).
>
> Lower thresholds, again for likely external dose, apply to minors (in a year, over 0.1 rem deep dose, 0.15 rem lens dose, or 0.5 rem shallow dose to the skin or extremities) and declared pregnant women (over 0.1 rem deep dose during the entire pregnancy) (10 CFR 20.1502(a)(2)–(3)).
>
> Regulation text as of 2026-12-22; this is not official NRC guidance.

## 6. What does the warning sign for a high radiation area have to say?

- **Expected:** 10 CFR 20.1902
- **Searches:** `posting of high radiation areas: conspicuous sign with radiation symbol and words`

> The sign must be conspicuous and bear the radiation symbol and the words **"CAUTION, HIGH RADIATION AREA"** or **"DANGER, HIGH RADIATION AREA"** (10 CFR 20.1902(b), regulation text as of 2026-12-22).

## 7. What colors is the radiation warning symbol?

- **Expected:** 10 CFR 20.1901
- **Searches:** `radiation symbol colors posting caution sign`

> The radiation warning symbol is **magenta, purple, or black on a yellow background**, unless the Commission authorizes otherwise (10 CFR 20.1901(a)). The exception is that licensees may mark sources, source holders, or device components containing licensed sources that are subjected to high temperatures with conspicuously etched or stamped symbols, with no color requirement (10 CFR 20.1901(b)). Regulation text as of 2026-12-22; this is not official NRC guidance.

## 8. Someone stole radioactive material. How fast do we have to report it?

- **Expected:** 10 CFR 20.2201
- **Searches:** `reporting theft or loss of licensed radioactive material, immediate telephone report`

> **It depends on the quantity:** report by phone **immediately** if the stolen material totals at least 1,000 times the 10 CFR Part 20 Appendix C quantity and it appears to you that people in unrestricted areas could be exposed (10 CFR 20.2201(a)(1)(i)). Otherwise, report by phone **within 30 days** of learning of the theft if more than 10 times the Appendix C quantity is still missing at that time (10 CFR 20.2201(a)(1)(ii)). A written report is then due within 30 days after the phone report, though nuclear power plant operating licensees follow the 10 CFR 50.73 procedures (10 CFR 20.2201(b)(1), (b)(2)(i); regulation text as of 2026-12-22; not official NRC guidance).

## 9. How long do we keep records of each worker's radiation exposure?

- **Expected:** 10 CFR 20.2106
- **Searches:** `retention of records of individual occupational radiation dose monitoring results; how long must licensee preserve dose records`; `20.2106`

> Keep each monitored worker's dose records (NRC Form 5 or an equivalent record) **until the NRC terminates each pertinent license requiring the record**, not for a fixed number of years (10 CFR 20.2106(a), (c), (f)). The same period applies to the prior dose history on NRC Form 4 or equivalent, but records used to prepare Form 4 need only be kept for 3 years after they are made (10 CFR 20.2104(f)).
>
> Regulation text as of 2026-12-22; this is not official NRC guidance.

## 10. Can we pour radioactive waste down the drain?

- **Expected:** 10 CFR 20.2003
- **Searches:** `disposal of licensed radioactive material by release into sanitary sewerage`

> **Only under specific conditions:** an NRC licensee may discharge licensed material into sanitary sewerage if it is readily soluble (or readily dispersible biological material) in water, and otherwise may not use this route [10 CFR 20.2003(a), (a)(1)]. The monthly average concentration must stay within the limits in Part 20, Appendix B, Table 3 (with multiple radionuclides, the fractions of those limits must sum to no more than 1) [10 CFR 20.2003(a)(2)–(3)]. Yearly releases are also capped at 5 Ci (185 GBq) of hydrogen-3, 1 Ci (37 GBq) of carbon-14 and 1 Ci (37 GBq) of all other radioactive materials combined [10 CFR 20.2003(a)(4)].
>
> *Regulation text as of 2026-12-22; this is not official NRC guidance.*

## 11. How clean does a closed site have to be before anyone can use the land?

- **Expected:** 10 CFR 20.1402
- **Searches:** `radiological criteria for license termination unrestricted use`

> For unrestricted use, leftover radioactivity distinguishable from background must give the average member of the critical group (the dose rule's reference group) no more than 25 mrem (0.25 mSv) per year, including from groundwater used for drinking, and must also be as low as reasonably achievable (10 CFR 20.1402). A license can also end with use restricted, if conditions including legally enforceable controls that hold the dose to 25 mrem per year are met, and even if those controls lapsed the dose must not exceed 100 mrem per year, or 500 mrem in certain cases (10 CFR 20.1403(b), (e)), while the NRC may also allow alternate criteria under further conditions (10 CFR 20.1404(a)). Regulation text as of 2026-12-22; this is not official NRC guidance.

## 12. How hot can the fuel cladding get in a loss of coolant accident?

- **Expected:** 10 CFR 50.46
- **Searches:** `peak cladding temperature limit for emergency core cooling system performance during loss-of-coolant accident`

> Under NRC acceptance criteria, the **calculated** maximum fuel cladding temperature in a loss-of-coolant accident must not exceed **2200 °F** (10 CFR 50.46(b)(1), regulation text as of 2026-12-22). This is a design limit for the emergency core cooling system in light-water power reactors fueled with uranium oxide pellets in zircaloy or ZIRLO cladding, not a prediction of how hot cladding could physically get (10 CFR 50.46(a)(1)(i)).

## 13. How soon do we call the NRC after declaring an emergency?

- **Expected:** 10 CFR 50.72
- **Searches:** `time limit for licensee to notify the NRC Operations Center after declaration of an Emergency Class`

> **Call the NRC Operations Center immediately after notifying the appropriate State or local agencies, and no later than one hour after declaring the Emergency Class** (10 CFR 50.72(a)(3); regulation text as of 2026-12-22). This assumes you're an operating nuclear power reactor licensee, which is who § 50.72 covers, and the call goes over the Emergency Notification System, or by commercial telephone or another listed backup method if that system is inoperative (10 CFR 50.72(a)(1)–(2)).

## 14. How many days do we have to send in a licensee event report?

- **Expected:** 10 CFR 50.73
- **Searches:** `time limit for submitting a licensee event report after discovery of the event`

> You have **60 days after discovery of the event** to submit a licensee event report (10 CFR 50.73(a)(1), regulation text as of 2026-12-22).

## 15. When can we change the plant without asking the NRC first?

- **Expected:** 10 CFR 50.59
- **Searches:** `changes to the facility as described in the final safety analysis report without obtaining a license amendment`

> You can change the facility or procedures described in your updated final safety analysis report (FSAR), or run tests not described in it, without a license amendment only if no technical specification amendment is required **and** none of the criteria below is met (10 CFR 50.59(c)(1)(i)–(ii)). You need an amendment first if the change would cause more than a minimal increase in the frequency or consequences of a previously evaluated accident, or in the likelihood or consequences of a previously evaluated malfunction of safety-important equipment; create the possibility of a different type of accident, or a malfunction with a different result; exceed or alter a fission product barrier design basis limit; or depart from an FSAR evaluation method used for the design bases or safety analyses (10 CFR 50.59(c)(2)(i)–(viii)). If you hold a combined license referencing a certified design, changes within that design's scope instead follow the design certification rule's change process (10 CFR 52.98(c)(1)).
>
> *Regulation text as of 2026-12-22; not official NRC guidance.*

## 16. How long can a reactor operating license last?

- **Expected:** 10 CFR 50.51
- **Searches:** `duration of operating license, term of license and renewal`
- **Slip:** added a web link the search did not return

> A reactor license is issued for a fixed term of no more than 40 years from the date of issuance ([10 CFR 50.51(a)](https://www.ecfr.gov/current/title-10/section-50.51)), and for a combined license the 40 years runs from the Commission's finding that acceptance criteria are met, or from when it allows interim operation (10 CFR 52.104). It can be renewed, but nuclear power plant renewals are governed by 10 CFR part 54 (10 CFR 50.51(a)), so the length of a power reactor renewal is not found in 10 CFR Parts 20, 50 and 52. Certain non-power facility licenses issued after January 29, 2025, other than testing facility licenses, have no fixed term (10 CFR 50.51(c)).
>
> *Regulation text as of 2026-12-22; this is not official NRC guidance.*

## 17. How much money must be set aside to tear down a large pressurized water reactor?

- **Expected:** 10 CFR 50.75
- **Searches:** `minimum amount of decommissioning funds required for reactor license, pressurized water reactor`; `50.75(c)`

> For a pressurized water reactor rated at 3,400 megawatts thermal or more, the minimum is **$105 million in January 1986 dollars** (10 CFR 50.75(c)(1)(i)), and the actual amount may be higher but not lower once adjusted annually by at least 0.65 L + 0.13 E + 0.22 B (labor, energy and waste burial escalation factors), so today's required figure isn't $105 million (10 CFR 50.75(b)(1)–(2), (c)(2)). This minimum does not cover removing and disposing of spent fuel, or nonradioactive structures and materials beyond what's needed to terminate the license (10 CFR 50.75(c), footnote 1). Regulation text as of 2026-12-22; this is not official NRC guidance.

## 18. What must a plant be able to do if it loses all AC power?

- **Expected:** 10 CFR 50.63
- **Searches:** `station blackout: loss of all alternating current power, capability to withstand and recover`; `50.155`

> A light-water-cooled nuclear power plant covered by the rule must be able to withstand a station blackout (loss of offsite and onsite emergency AC power) for a specified duration and recover from it, keeping the core cooled and appropriate containment integrity maintained for that duration (10 CFR 50.63(a)(1)–(2); definition in 10 CFR 50.2). Covered power reactor licensees must also maintain strategies for beyond-design-basis natural events, assuming loss of all AC power plus loss of normal access to the ultimate heat sink (or, for passive designs, the normal heat sink), to maintain or restore core, containment and spent fuel pool cooling capabilities, using offsite help indefinitely or until site capabilities suffice without those strategies (10 CFR 50.155(a)(1), (b)(1)).
>
> Regulation text as of 2026-12-22; this is not official NRC guidance.

## 19. How far out does the emergency planning zone go?

- **Expected:** 10 CFR 50.47 or 10 CFR 50.33 or 10 CFR Part 50, Appendix E to Part 50
- **Searches:** `size of plume exposure pathway and ingestion pathway emergency planning zones for nuclear power reactors`

> The plume exposure pathway emergency planning zone is generally about 10 miles (16 km) in radius and the ingestion pathway zone about 50 miles (80 km), with the exact size depending on local conditions such as demography, topography and access routes, and possible case-by-case sizing for gas-cooled reactors and reactors under 250 MW thermal (10 CFR 50.47(c)(2)). Small modular and non-light-water reactor applicants complying with § 50.160 instead determine the plume zone by analysis: the area where projected public dose exceeds 10 mSv (1 rem) over 96 hours and pre-determined, prompt protective measures are necessary (10 CFR 50.33(g)(2)). Regulation text as of 2026-12-22; this is not official NRC guidance.

## 20. Can a foreign company own a US nuclear plant?

- **Expected:** 10 CFR 50.38
- **Searches:** `foreign ownership, control, or domination of applicant for a nuclear power reactor license`; `50.38`; `52.75`

> **Yes, in some cases:** a foreign-owned, controlled or dominated company can get a license for a "utilization facility" (the category a power reactor license falls under) if the NRC determines that issuing it is not inimical to the common defense and security or to public health and safety, **and** the foreign owner or controller is tied to a listed country (10 CFR 50.38(a)(1)–(2)). The listed countries are Australia, Austria, Belgium, Canada, Chile, Colombia, Costa Rica, Czechia, Denmark, Estonia, Finland, France, Germany, Greece, Hungary, Iceland, India, Ireland, Israel, Italy, Japan, Korea, Latvia, Lithuania, Luxembourg, Mexico, Netherlands, New Zealand, Norway, Poland, Portugal, Slovak Republic, Slovenia, Spain, Sweden, Switzerland and the United Kingdom; otherwise it is ineligible (10 CFR 50.38(a)).
>
> *Regulation text as of 2026-12-22; this is not official NRC guidance.*

## 21. Does every plant need a fire protection plan?

- **Expected:** 10 CFR 50.48
- **Searches:** `requirement that each nuclear power plant licensee have a fire protection plan`; `50.48`

> **Yes for licensed plants:** every holder of a Part 50 operating license or a Part 52 combined license must have a fire protection plan that satisfies Criterion 3 of Appendix A to Part 50 (10 CFR 50.48(a)(1)). Plants that have submitted the decommissioning certifications under § 50.82(a)(1) must still maintain a fire protection program for fires that could cause a radiological hazard, and revise the plan as appropriate during decommissioning (10 CFR 50.48(f), (f)(2)).
>
> *Regulation text as of 2026-12-22; not official NRC guidance.*

## 22. How much insurance does a plant need to clean up after an accident?

- **Expected:** 10 CFR 50.54
- **Searches:** `minimum property insurance to stabilize and decontaminate reactor and reactor station site after an accident`

> At least **$1.06 billion per reactor station site, or whatever amount is generally available from private sources if that is less** (10 CFR 50.54(w)(1); regulation text as of 2026-12-22).

## 23. When can the NRC force an existing plant to make safety upgrades?

- **Expected:** 10 CFR 50.109
- **Searches:** `backfitting: when may the Commission require modification of a licensed facility`; `50.109`

> The NRC can require a backfit without a cost-benefit analysis if it documents that the change is needed to comply with the license, NRC rules or orders, or the licensee's written commitments, to ensure adequate protection of public health and safety and the common defense and security, or if the action defines or redefines what level of protection is adequate; where the change is necessary for adequate protection, it must require it (10 CFR 50.109(a)(4)–(6)). Otherwise, it may do so only if a documented analysis shows a substantial increase in overall protection that justifies the direct and indirect costs (10 CFR 50.109(a)(2)–(3), (c)). For plants licensed under Part 52 that reference an early site permit, certified design, standard design approval or manufactured reactor, additional or different limits apply to the matters those resolved (10 CFR 50.109(a)(1)(vii)).
>
> *Regulation text as of 2026-12-22; not official NRC guidance.*

## 24. How long is a combined license valid?

- **Expected:** 10 CFR 52.104
- **Searches:** `duration of combined license; term of years`

> A combined license is issued for a specified period of no more than 40 years (10 CFR 52.104). The period runs from the date the Commission finds the acceptance criteria are met under § 52.103(g), or allows operation during an interim period under § 52.103(c), not from the date the license is issued (10 CFR 52.104).
>
> Regulation text as of 2026-12-22; this is not official NRC guidance.

## 25. How long is an early site permit good for?

- **Expected:** 10 CFR 52.26
- **Searches:** `duration of an early site permit`

> An early site permit can be valid for 10 to 20 years from the date it is issued (10 CFR 52.26(a)), and each renewal may add 10 to 20 years, plus any time remaining on the current permit (10 CFR 52.33). It also stays valid past expiration in a construction permit or combined license proceeding that references it, if that application was docketed before the expiration date, or, where a timely renewal application has been docketed, before the NRC decides on renewal (10 CFR 52.26(b)).
>
> *Regulation text as of 2026-12-22; this is not official NRC guidance.*

## 26. When does a certified reactor design expire?

- **Expected:** 10 CFR 52.55
- **Searches:** `duration of standard design certification expiration`

> A standard design certification is valid for 40 years from issuance (10 CFR 52.55(a)), but a design's own certification appendix can state a different period, such as 15 years from January 24, 2000 for AP600 (10 CFR Part 52, Appendix C, VII). It stays in effect past expiry while a timely renewal application is pending (10 CFR 52.57(b)), and also remains valid in certain licensing proceedings and hearings that reference it (10 CFR 52.55(b)).
>
> Text as of 2026-12-22; §52.57 carries a link to an amendment published at 91 FR 73655 (Nov. 17, 2026), whose content the returned text doesn't show.

## 27. How often are plant workers tested for drugs and alcohol?

- **Expected:** not found (the answer is in 10 CFR Part 26)
- **Searches:** `fitness-for-duty program: frequency of random drug and alcohol testing of nuclear power plant personnel`; `licensee shall comply with the requirements of part 26 fitness for duty`; `illegal drugs, alcohol testing of workers`

> Not found in 10 CFR Parts 20, 50 and 52: the searches returned nothing on how often plant workers are tested for drugs or alcohol (regulation text dated 2026-12-22).

## 28. From what height is a shipping cask dropped to test it?

- **Expected:** not found (the answer is in 10 CFR Part 71)
- **Searches:** `hypothetical accident conditions free drop test height for spent fuel shipping cask package`

> The drop height was not found in 10 CFR Parts 20, 50 and 52 (regulation text as of 2026-12-22). The returned text does say that spent fuel transportation packages are approved under Part 71 and that Part 71 requirements apply to fuel within such a package in a spent fuel pool (10 CFR 50.68(c), (c)(2)).

## 29. What score do you need to pass the reactor operator written exam?

- **Expected:** not found (the answer is in 10 CFR Part 55)
- **Searches:** `passing grade requirement for reactor operator licensing written examination`

> The passing score for the reactor operator written exam was not found in 10 CFR Parts 20, 50 and 52 (regulation text as of 2026-12-22).

## 30. What firearms training do plant security guards need?

- **Expected:** not found (the answer is in 10 CFR Part 73)
- **Searches:** `firearms training and qualification of armed security personnel at nuclear power plants`; `physical security plan, security training and qualification plan for guards, 10 CFR part 73`

> The firearms training requirements themselves were not found in 10 CFR Parts 20, 50 and 52 (regulation text as of 2026-12-22). Those parts do say that applicants subject to § 73.55 need a training and qualification plan meeting the criteria in **Appendix B to 10 CFR Part 73** (10 CFR 50.34(c)(2); see also 10 CFR 52.79(a)(36)(ii)), so that appendix is the place to check.

## 31. How quickly do we have to check an incoming package for radiation?

- **Expected:** 10 CFR 20.1906
- **Searches:** `procedures for receiving and opening packages: time limit for monitoring external surfaces for radioactive contamination and radiation levels`

> **Within 3 hours of receipt** at your facility if it arrives during normal working hours, or within 3 hours from the start of the next working day if it arrives after hours, and in either case as soon as practical (10 CFR 20.1906(c)).
>
> This covers radiation-level monitoring of packages labeled Radioactive White I, Yellow II or Yellow III that contain more than a Type A quantity, and contamination monitoring of those labeled packages unless they hold only gas or special form material (10 CFR 20.1906(b)(1)–(2)). Any package known to contain radioactive material that shows signs of damage, such as being crushed or wet, needs both checks, whatever the quantity (10 CFR 20.1906(b)(3), (c)).
>
> *Regulation text as of 2026-12-22; not official NRC guidance.*

## 32. How do you keep people from wandering into dangerous radiation areas?

- **Expected:** 10 CFR 20.1601
- **Searches:** `control of access to high and very high radiation areas, posting, barriers, locked entryways`

> Post each area with the radiation symbol and the matching warning: "CAUTION, RADIATION AREA"; "CAUTION" or "DANGER, HIGH RADIATION AREA"; or "GRAVE DANGER, VERY HIGH RADIATION AREA" (10 CFR 20.1902(a)–(c)). Each entrance to a high radiation area also needs a control that lowers the radiation level on entry, an entry alarm that alerts the person and the supervisor, or a locked entryway with positive control over each entry (or, instead, continuous surveillance that can prevent unauthorized entry, or an NRC-approved alternative), without preventing anyone from leaving (10 CFR 20.1601(a)–(d)). Very high radiation areas require additional measures to prevent unauthorized or inadvertent access (10 CFR 20.1602; regulation text as of 2026-12-22).

## 33. How often do we have to review our radiation safety program?

- **Expected:** 10 CFR 20.1101
- **Searches:** `periodic review of the radiation protection program content and implementation`

> At least annually: licensees must periodically review the radiation protection program's content and implementation (10 CFR 20.1101(c), regulation text as of 2026-12-22). The retrieved section also carries a note linking to an amendment published at 91 FR 15772 (Mar. 30, 2026); the note doesn't say what it changes (10 CFR 20.1101).

## 34. Can I get fired for reporting a safety problem?

- **Expected:** 10 CFR 50.7 or 10 CFR 52.5
- **Searches:** `employee protection: discrimination or discharge of an employee for reporting safety concerns, protected activities`

> **No, not lawfully for the reporting itself, if your employer is an NRC licensee, license applicant, or one of their contractors or subcontractors:** firing or otherwise discriminating against you for protected activity, such as telling your employer or the NRC about possible violations of nuclear requirements, is prohibited (10 CFR 50.7(a), (a)(1)(i); parallel rule for Part 52 at 52.5(a)).
>
> You can still be fired or disciplined for legitimate, nondiscriminatory reasons, and this protection doesn't apply if you deliberately caused a violation of the Atomic Energy Act or Energy Reorganization Act without your employer's direction (10 CFR 50.7(a)(3), (d)).
>
> If you believe you were retaliated against, you have **180 days** from the violation to file a complaint with the Department of Labor (the rule names its Wage and Hour Division), which may order reinstatement, back pay and compensatory damages (10 CFR 50.7(b); regulation text as of 2026-12-22; not official NRC guidance).

## 35. How many years does an owner have to finish taking apart a shut down plant?

- **Expected:** 10 CFR 50.82 or 10 CFR 52.110
- **Searches:** `time limit to complete decommissioning of a power reactor after permanent cessation of operations`

> An owner has **60 years from permanent cessation of operations** to complete decommissioning (10 CFR 50.82(a)(3); 10 CFR 52.110(c) for Part 52 licenses). The Commission will approve going beyond 60 years only when necessary to protect public health and safety, considering factors such as unavailable waste disposal capacity or other nuclear facilities at the site (same sections).
>
> Regulation text as of 2026-12-22; this is not official NRC guidance.

## 36. How often does the plant's safety report need to be updated?

- **Expected:** 10 CFR 50.71
- **Searches:** `periodic updating of the final safety analysis report`; `50.71(e) FSAR update frequency`

> For an operating nuclear power plant, updates to the final safety analysis report (FSAR) must be filed annually, or 6 months after each refueling outage as long as updates are no more than 24 months apart, and must reflect all changes up to no more than 6 months before filing (10 CFR 50.71(e)(4)(i)). The first update is due within 24 months of the operating license (or of July 22, 1980, if later) (10 CFR 50.71(e)(3)(i)), while a combined-license plant must update annually from docketing of the application until the NRC makes the § 52.103(g) finding (10 CFR 50.71(e)(3)(iii)). After a plant certifies under § 50.82(a)(1), updates are due every 24 months (10 CFR 50.71(e)(4)(i)).
>
> *Regulation text as of 2026-12-22; not official NRC guidance.*

## 37. What backup is needed in case the reactor doesn't shut down automatically?

- **Expected:** 10 CFR 50.62
- **Searches:** `anticipated transients without scram (ATWS): diverse backup system to reduce risk if reactor trip system fails to shut down the reactor`

> It depends on the reactor type; for commercial light-water reactors, pressurized water reactors need equipment independent of and diverse from the reactor trip system that automatically starts auxiliary (or emergency) feedwater and trips the turbine, and those made by Combustion Engineering or Babcock and Wilcox also need a diverse, independent scram system (10 CFR 50.62(a), (c)(1)–(2)). Boiling water reactors need a diverse, independent alternate rod injection system, a standby liquid control system that injects borated water into the reactor vessel, and equipment that automatically trips the reactor coolant recirculating pumps (10 CFR 50.62(c)(3)–(5); regulation text as of 2026-12-22, not official NRC guidance).

## 38. Do we have to track how well our equipment is holding up?

- **Expected:** 10 CFR 50.65
- **Searches:** `monitoring the performance or condition of structures, systems, and components; effectiveness of maintenance`
- **Slip:** described the shutdown certifications; the retrieved text gives only their section number

> **Yes, if you hold a nuclear power plant operating license under Part 50, or a Part 52 combined license after the § 52.103(g) finding:** you must monitor the performance or condition of covered structures, systems and components (the safety-related and certain nonsafety-related ones in § 50.65(b)) against goals you set, and take corrective action when a goal isn't met (10 CFR 50.65(a)(1), (b)). Monitoring under (a)(1) isn't required where you've demonstrated that appropriate preventive maintenance is effectively keeping an item capable of its intended function, and once the permanent shutdown and fuel removal certifications are submitted, it applies only to items associated with storing, controlling and maintaining spent fuel (10 CFR 50.65(a)(1)–(2)).
>
> Regulation text as of 2026-12-22; this is not official NRC guidance.

## 39. At what temperature is a reactor vessel considered too brittle?

- **Expected:** 10 CFR 50.61
- **Searches:** `fracture toughness requirements for protection against pressurized thermal shock events: RT_PTS screening criterion for reactor vessel beltline materials`

> There's no single operating temperature at which a vessel is "too brittle": for pressurized water reactors, the pressurized thermal shock screening criterion limits RT_PTS, a calculated reference temperature of the beltline material at end-of-license neutron fluence, to **270 °F for plates, forgings and axial welds, and 300 °F for circumferential welds** (10 CFR 50.61(a)(7), (b)(2); text as of 2026-12-22).
>
> Exceeding it doesn't automatically end operation, since the NRC may approve continued operation case by case based on the licensee's analyses, or the vessel may be annealed to recover toughness (10 CFR 50.61(b)(5), (b)(7)).
>
> Some plants may instead use the alternate rule, which has its own screening criteria in a table whose values weren't in the retrieved text (10 CFR 50.61(b)(1), 50.61a(c)(3)).

## 40. How long before loading fuel does staff training have to be in place?

- **Expected:** 10 CFR 50.120
- **Searches:** `training program for plant staff must be established, implemented and maintained before initial fuel loading`

> The training program has to be established, implemented and maintained **at least 18 months before fuel load**: operating license applicants must do so by 18 months prior to fuel load (10 CFR 50.120(b)(1)(i)), and combined license holders no later than 18 months before the *scheduled* date for initial fuel loading (10 CFR 50.120(b)(1)(ii)).
>
> Regulation text as of 2026-12-22; this is not official NRC guidance.

## 41. Can we start building before we have a license?

- **Expected:** 10 CFR 50.10
- **Searches:** `commencement of construction of a production or utilization facility before issuance of a construction permit, early site permit, or combined license`; `50.10`

> **Yes for preparatory work such as clearing, grading, excavation, fences, support buildings and off-site fabrication of components, which don't count as "construction"** (10 CFR 50.10(a)(2)). **No for construction proper** (for example piles, backfill, concrete or foundations for safety-related and certain other structures and systems, 10 CFR 50.10(a)(1)) on the operating site until you have a construction permit, a combined license, or an early site permit or limited work authorization that covers the work (10 CFR 50.10(c)–(d)).
>
> *Regulation text as of 2026-12-22; this is not official NRC guidance.*

## 42. How long can a factory keep its license to build reactors?

- **Expected:** 10 CFR 52.173
- **Searches:** `duration of manufacturing license for nuclear power reactors manufactured at a factory`; `52.177 52.179 52.181 renewal of manufacturing license, duration of renewal`; `52.181`; `52.177`

> A manufacturing license can be issued for 5 to 15 years from the date of issuance (10 CFR 52.173), and a renewal can add another 5 to 15 years on top of any time remaining on the current license (10 CFR 52.181). The holder may apply for renewal no earlier than 5 years and no later than 12 months before expiration (10 CFR 52.177(a); this section links to an amendment at 91 FR 73655, Nov. 17, 2026, whose content the returned text doesn't show), but may not start manufacturing a reactor less than 3 years before expiration, even with a renewal application pending (10 CFR 52.173).
>
> Regulation text as of 2026-12-22; this is not official NRC guidance.

## 43. Does everything we tell the NRC have to be true?

- **Expected:** 10 CFR 50.9 or 10 CFR 52.6
- **Searches:** `completeness and accuracy of information provided to the Commission by licensee or applicant`
- **Slip:** added a web link the search did not return

> **If you're an NRC applicant or licensee, information you provide to the Commission must be "complete and accurate in all material respects"** ([10 CFR 50.9(a)](https://www.ecfr.gov/current/title-10/section-50.9); Part 52 says the same for its applicants, licensees and certain design approval holders, 10 CFR 52.6(a)). The same standard covers information that statute or the Commission's regulations, orders or license conditions require you to maintain (10 CFR 50.9(a), 52.6(a)). *Regulation text as of 2026-12-22; not official NRC guidance.*

## 44. Can we sell our plant to another company?

- **Expected:** 10 CFR 50.80
- **Searches:** `transfer of a nuclear power plant operating license to another person; sale of utilization facility requires Commission consent`

> Yes, but the NRC license, or any right under it, can't be transferred, directly or indirectly (including through a transfer of control), unless the Commission consents in writing (10 CFR 50.80(a); 50.54(c)). The transfer application must include the proposed buyer's identity and technical and financial qualifications, the purpose and nature of the transaction and an agreement to limit access to Restricted Data, and the NRC approves it if it finds the buyer qualified and the transfer otherwise consistent with applicable law, regulations and orders (10 CFR 50.80(b)(1)(i), (b)(2), (c); this assumes a power plant licensed under Part 50, and regulation text is as of 2026-12-22).

## 45. How do plants watch for hydrogen building up after an accident?

- **Expected:** 10 CFR 50.44
- **Searches:** `monitoring hydrogen concentration in containment atmosphere following a significant beyond design-basis accident for combustible gas control`

> Plants must have equipment in the containment that is functional, reliable and able to continuously measure the hydrogen concentration in the containment atmosphere after a significant beyond design-basis accident, for accident management including emergency planning (10 CFR 50.44(b)(4)(ii), and 50.44(c)(4)(ii) for water-cooled reactor permits, licenses and design approvals issued after October 16, 2003; regulation text as of 2026-12-22).
