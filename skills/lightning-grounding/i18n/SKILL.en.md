---
name: lightning-grounding
description: Lightning protection, grounding and equipotential bonding troubleshooting: earth-resistance measurement (three-pole method, clamp meter method, soil resistivity), steps to reduce excessive earth resistance, equipotential bonding and continuity resistance, surge protective device (SPD) inspection (connecting lead ≤0.5m, decoupling distance, degradation indicator, backup protection), and periodic lightning-protection inspection (air-termination strips, down-conductors, test joints, lap welds). Use when the user asks what earth resistance is acceptable, how to perform a lightning-protection inspection, how to do equipotential bonding, how to select or inspect an SPD, what to do when earth resistance fails, or why PE is live or the enclosure gives a tingling shock. Not for rolling-sphere lightning-protection design calculations or a substitute for statutory inspection reports issued by qualified agencies.
---

# Lightning Protection, Grounding and Equipotential Bonding

> **Disclaimer**: This skill only compiles publicly available standards and field experience for reference. It does not constitute a specific engineering conclusion for design, installation, acceptance, testing, or safety assessment; actual engineering work must be judged by qualified organizations and personnel against current standards, design documents, and on-site measurements.

> **English reference translation**: This file mirrors the Chinese `SKILL.md` for readability only. All criterion values, standard codes, and the installed standard-profile annotation (`region-profile` in `SKILL.md`) follow the Chinese `SKILL.md`; this file is not separately annotated or maintained as an independent source.

## Purpose

Organize frequent field questions — "how many ohms is acceptable for grounding", "how to measure without being fooled by false readings", "what must be bonded for equipotential", "why does equipment still burn out with an SPD installed" — into criteria with standard sources and an operating sequence. Grounding problems feature **simple criteria but traps in measurement and connection details**: the same earth grid reads 3Ω after rain and 9Ω in a dry spell; the same SPD row can fail completely if its lead is 1m too long. This skill is organized as "measure accurately → judge compliance → how to reduce resistance if it fails → hidden traps in equipotential bonding and SPDs".

## Core principles

1. **Safety first**: Do not measure earth resistance during thunderstorms, standing water, or frozen soil (readings are distorted and there is a lightning-risk; GB/T 21431-2023 and local inspection codes require measurement with no precipitation, no standing water, and no frozen soil). Before opening a test link or grounding bolt, confirm the grounding is not in use by operating equipment (where protective and functional earth are shared, install a temporary bridge first); work at height (roof air-termination strips, down-conductors) follows high-altitude work procedures.
2. **Licensing boundary**: Periodic inspection of lightning-protection systems must be performed and reported by an agency holding lightning-protection-device inspection qualification (local inspection codes specify qualified agencies and instruments within calibration validity). This skill provides **self-check methods and criterion interpretation** to help read reports and investigate non-conformities; it does not replace a statutory inspection report.
3. **Outside-in**: Inspect in the order "air-termination system → down-conductors → earthing arrangement → equipotential bonding → SPD → shielding" (GB/T 21431-2023 Appendix A inspection items); visually check obvious items (broken wire, corrosion, cold joint) before using instruments.
4. **Accurate measurement matters more than obtaining a number**: before measuring, know whether the earth grid is independent or shared, whether the connection point can be disconnected, and whether underground metal is bypassing it; record instrument, probe spacing, and weather, and retest at the same point/position for year-on-year comparability.
5. **Standard values carry standard numbers; empirical values are labeled as such**: every numeric criterion here either carries a standard clause number or is marked "empirical / subject to design documents"; the two are never mixed.
6. **Look it up, do not guess**: for standard clauses, regional inspection codes, or manufacturer SPD parameters not covered locally, check the standard text or manufacturer data per "When information is unavailable" and cite the source; if not found, state "unverified".

## When not to use

- Rolling-sphere protection-range calculation, expected annual lightning strikes, lightning-protection class determination — design calculations, refer to the design institute and GB 50057 text
- Protective-earthing coordination, breaker/RCD selection — see cable-sizing, power-calculation, contactor-wiring
- Main troubleshooting path for VFD/servo/PLC interference and communication faults — see plc-vfd-troubleshooting, servo-motion-troubleshooting (this skill covers "grounding and shielding practice" only)
- Antistatic grounding workmanship in petrochemical/oil-depot explosive atmospheres — follow industry-specific codes

## Common misconceptions

| Common claim | Actual situation | Basis |
|---|---|---|
| "Earth resistance must be 1Ω" | Lightning-protection grounding is assessed by class: impulse earth resistance for Class I and II should not exceed 10Ω, Class III not 30Ω; a shared earthing arrangement is determined by the minimum requirement among connected systems (for electronic information systems without data, design often takes ≤1Ω) | GB 50057-2010 Chapter 4; GB/T 21431-2023 5.5.3.10 (Table 5); civil-building electrical design shared grounding ≤1Ω (subject to design documents) |
| "Lower earth resistance is always safer" | Lightning protection relies on equipotential bonding and a continuous discharge path, not a single low resistance; a low earth resistance with a cold-soldered down-conductor or corroded test link is effectively no grounding | GB/T 21431-2023 5.5.2.12 (down-conductor joint continuity resistance ≤0.2Ω) |
| "A clamp earth-resistance meter measures anything you clip it onto" | Clamp-meter / loop-impedance methods require a closed loop and read an approximate loop value; a single-point earth with no return path gives a physically meaningless reading, and parallel down-conductors cannot be evaluated individually; building lightning-protection inspection uses the three-pole method as authoritative | GB/T 21431-2023 5.5.3.10.3, Appendix E (three-pole method); loop condition is a general measurement principle |
| "Equipotential bonding just means connecting to the PE bar" | An equipotential bonding bar and a PE bar are not the same thing; main (MEB) / local (LEB) equipotential bonding connects to the equipotential terminal board with at least two connections to the earthing arrangement | GB 50343-2012 6.3.1, 6.4.1 |
| "Installing an SPD protects against lightning" | Total connecting lead length should not exceed 0.5m, otherwise lead inductance voltage drop raises the effective protection level Up/f; overcurrent backup protection and a degradation indicator are also required | GB 50343-2012 5.4.3 items 8, 10; 6.5.1 |
| "In a TN-S system N and PE both connect to the same bar" | Downstream of the main cabinet, N and PE must be separated; a TN system must use TN-S downstream of the main distribution board | Local lightning-protection inspection codes (TN branch-circuit requirements) |

## Query routing

Locate the right section first, then read it; for anything not in this table follow "When information is unavailable".

| User question | Start with |
|---|---|
| What earth resistance is acceptable, how to measure it correctly | Scenario 1 |
| How to lower excessive earth resistance | Scenario 2 |
| What to bond and the continuity-resistance limits | Scenario 3 |
| How to inspect an SPD, wiring and degradation criteria | Scenario 4 |
| Periodic lightning-protection inspection, air-termination and down-conductor self-checks | Scenario 5 |
| Live PE, tingling enclosure, disturbed communications | Scenario 6 |

## When information is unavailable

<!-- shared:lookup-fallback:start -->
Reference material covers common models, frequent entries, and general clauses only. When a model, code, parameter, occupancy, or criterion is not listed, **do not guess**:

1. **Check local files first**: Search `SKILL.md` and `references/` by brand, series, code, occupancy, or standard number; answer only from a hit and name the source file.
2. **Then consult official sources online**: Follow the skill-specific channels below; if none are listed, use the general channels (manufacturer manuals and official FAQs, the National Public Service Platform for Standards Information `openstd.samr.gov.cn`, the Ministry of Housing and Urban-Rural Development website, IEC `webstore.iec.ch`).
3. **Rank sources**: Standard and code texts, official manufacturer manuals and test reports may be used directly; distributor pages, design-institute articles, and forum posts are leads only, not conclusions.
4. **Cite the source**: Give the standard and clause number, or the document name and section/link; never cite material you have not opened; where a conflict exists with the accompanying manual, the accompanying manual prevails.
5. **Stop if unverified**: Without network access or the source text, state "unverified", give only diagnostic direction and no specific numbers, and ask the user for the nameplate model, manual page, or source document.

Safety red lines are unaffected: the de-energizing, voltage-verification, and lock-out/tag-out rules in `references/safety.md` always take priority.
<!-- shared:lookup-fallback:end -->

**Skill-specific channels**:

- Standard texts: National Public Service Platform for Standards Information `openstd.samr.gov.cn` (excludes construction GB standards — for those use the MOHURD website), local housing/meteorological authority pages.
- Manufacturer SPD parameters: manufacturer manuals and type-test reports. Search patterns: `"<standard number> <clause> text"`, `"<manufacturer> <model> SPD manual pdf"`.

## Workflow

### Scenario 1: Earth-resistance measurement (most common and most often done wrong)

1. **Ask three things first**: Is the measured electrode an independent earth or a shared grid? Can the connection point be disconnected? Who set the criterion (lightning-protection inspection report, design requirement, local power utility)? — where a shared grid cannot be disconnected, the three-pole method reads the combined resistance of the whole grid and can only evaluate the grid as a whole, not an individual device.
2. **Measure soil resistivity first**: Wenner four-pole method — four probes equally spaced (spacing a) in a straight line; ρ = 2πaR (GB/T 21431-2023 Appendix F, F.2.1 equal-spacing/Wenner method); keep probes away from trees, riverbanks, underground metal, earthing arrangements, and high-voltage lines (local inspection code 4.3.1). Soil resistivity determines the reduction method below.
3. **Three-pole layout** (GB/T 21431-2023 Appendix E): earth electrode under test G, potential electrode P, current electrode C in a straight line with P between G and C; for small electrodes, common field spacing is potential electrode 20m and current electrode 40m; for large grids use d_GC = (4~5)D and d_GP = (0.5~0.6)d_GC (D = maximum diagonal of the grid, local inspection code Appendix C). Move the potential electrode three times along the line (about 5% of d_GC each time); take the middle value only if the relative error among the three readings does not exceed 5% (same Appendix C).
4. **Clamp-meter / loop-impedance method**: applicable only where a closed loop exists (reads an approximate loop value; a single independent earth with no return path gives a physically meaningless reading); building lightning-protection inspection uses GB/T 21431-2023 Appendix E three-pole method as authoritative; DL/T 887—2024 applies only to overhead transmission-line towers and is not a basis for building lightning protection; verify abnormal readings with the three-pole method.
5. **Record**: instrument model and serial number, calibration validity, date and weather, soil wet/dry/frozen state, probe spacing and lead orientation, readings and converted values — retest at the same position next time or data are not comparable (local inspection codes require the same position, instrument, and method each time).
6. **Common false readings**:
   - Measuring right after rain/irrigation → noticeably low reading; measure with no precipitation or standing water (GB/T 21431-2023); field experience is to wait 3~7 sunny days;
   - Probes driven into concrete, backfill, underground pipework, or next to another earth electrode → relocate and retest;
   - Test leads coiled or running parallel to high-voltage lines → change direction and lay straight (local inspection code 4.3.2);
   - Probe spacing shortened arbitrarily → must follow GB/T 21431-2023 Appendix E 20m/40m or the layout formula above.

### Scenario 2: Earth resistance too high — how to reduce it

Follow "improve soil and layout first, then structure, chemical reduction last", from low to high cost and side effects:

1. **Check for measurement error or a broken conductor**: rule out instrument, probes, and corroded joints first. Backfill settlement, excavation damage, or pipework modification can cause a sudden rise (GB/T 21431-2023 5.5.3 inspection items).
2. **Deepen and replace soil**: top of a man-made earth electrode buried depth should not be less than 0.6m (GB 50169-2016 8.1.8), preferably below the local frost line; vertical electrode length preferably 2.5m and spacing not less than 5m (too close causes mutual shielding, reducing the benefit of added rods).
3. **Expand the earth grid**: horizontal electrodes, radial electrodes, ring earth grid; in high-resistivity rocky areas, where a foundation earth grid or ring grid covers the area required by GB 50057-2010 4.3.6 (Class II) / 4.4.6 (Class III), impulse earth resistance need not be specified (GB 50057-2010 5.4.6 and the clauses above).
4. **Remote earth**: where low-resistivity ground (greenbelt, riverbank) is nearby, extend remotely, observing safe distance from buildings and underground services.
5. **Chemical resistance-reducer / ionic electrode**: risks corroding electrodes and losing effectiveness over time; requires manufacturer data and re-verification; resistance reducers containing strong electrolytes corrosive to steel must not be used.
6. **Shared earthing**: combine lightning-protection, functional, and protective earthing into one arrangement, with earth resistance determined by the minimum requirement among them (GB 50057-2010 Chapter 4); assess potential difference and interference between equipment before combining.
7. **Check worst season**: earthing arrangement design must account for seasonal factors such as dry and frozen soil and meet requirements in every season (GB 50169-2016 8.1.9).

### Scenario 3: Equipotential bonding and continuity resistance

1. **Metal parts that must be bonded** (GB/T 21431-2023 5.5.5 lightning equipotential bonding; local inspection codes): metallic pipes and cable sheaths entering/leaving the building, PE bar and exposed metal in distribution cabinets/panels, metal enclosures of UPS and battery cabinets, metal enclosures of electronic equipment, metal raceways/trays, racks, raised-floor pedestals, metal doors/windows/partitions, roof metal equipment.
2. **Cross-sections** (minimum bonding conductor cross-sections, GB 50057-2010): between bonding bars and between bonding bar and earthing arrangement — copper 16mm², aluminium 25mm², iron 50mm²; from indoor metal installation to bonding bar — copper 6mm², aluminium 10mm², iron 16mm².
3. **Continuity resistance criteria** (GB/T 21431-2023):
   - Joint continuity resistance between upper/lower ends of dedicated down-conductors and air-termination/earthing arrangement ≤0.2Ω; overall resistance of natural down-conductor from air-termination to earthing arrangement ≤0.2Ω (5.5.2.12);
   - Electrical continuity resistance of shielding mesh, metal pipes/trays, large metal parts, doors/windows, cable shields preferably ≤0.2Ω (5.5.4.2, 5.5.5.6);
   - For Class I and Class II lightning-protection buildings in explosive atmospheres, where continuity resistance at long-metal-work elbows, valves, or flanges exceeds 0.03Ω, bridge with a metallic conductor; after bridging, continuity resistance ≤0.2Ω (5.5.5.1.1 a), 5.5.5.5); flanges with no fewer than 5 bolts need not be bridged in non-corrosive environments (5.5.5.1.1 a)); parallel long metal parts with clear distance <100mm must be bridged, with bridging points ≤30m apart (5.5.5.1.1 b)).
4. **Measurement**: use a four-wire continuity tester / micro-ohmmeter (GB/T 18216.4 requires minimum output current 0.2A and resolution 1mΩ); press probes onto the two connection terminals, not on paint or rust; an ordinary multimeter low-ohms range cannot resolve 0.03Ω differences.
5. **Common errors**:
   - Bonding conductors daisy-chained (one wire linking several metal parts — one break disables all);
   - Non-metallic pipe joints without a bridge;
   - Equipotential terminal board not connected to the earthing arrangement, or connecting conductor undersized;
   - N bar and PE bar mixed downstream of the main cabinet in a TN-S system;
   - Only local room bonding (LEB) with no main bonding (MEB) — incoming services not bonded at the LPZ0/LPZ1 boundary.

### Scenario 4: Surge protective device (SPD) inspection

Follow four steps: "look at appearance → measure wiring → check coordination → test degradation":

1. **Look**: has the degradation indicator window/lamp operated (operated = failed, replace); bulging or scorched housing; heat-discoloured insulation on connecting leads; for remote signalling/counters check status logs (GB 50343-2012 8.1.8; local inspection codes).
2. **Measure connecting leads**: leads at both ends of the SPD must be short and straight, total length preferably ≤0.5m (GB 50343-2012 5.4.3 item 8, 6.5.1); the longer the lead, the greater the inductive voltage drop and the higher the effective protection level Up/f = Up + ΔU.
3. **Check protection-level coordination**: effective protection level Up/f must be below the impulse withstand voltage rating Uw of the protected equipment; where an additional SPD is installed at the equipment, leave a 20% margin (GB 50343-2012 5.4.3 item 10). Obtain Uw from the equipment manual or by overvoltage category.
4. **Check cascading coordination**: where line length between a voltage-switching SPD and a voltage-limiting SPD is <10m, or between two voltage-limiting SPDs <5m, install a decoupling device; SPDs with automatic energy coordination are exempt (GB 50343-2012 5.4.3 item 6).
5. **Check backup protection**: SPD requires overcurrent protective device and degradation indication (GB 50343-2012 5.4.3 item 6); for SPDs without built-in disconnector, coordinate upstream fuse/breaker with the main circuit (local inspection codes).
6. **Check parameters**:
   - First-stage (LPZ0/LPZ1 boundary) power SPD uses Class I test, Iimp by lightning protection level: A ≥20kA, B ≥15kA, C/D ≥12.5kA (10/350µs, GB 50343-2012 Table 5.4.3-3, recommended values for main distribution board); subsequent stages per that table;
   - Maximum continuous operating voltage Uc: AC side selected by system earthing type (TN-S phase-to-neutral 1.15U0, relevant values in GB 50057-2010 Chapter 6); signal-line SPD Uc must exceed 1.2 × maximum operating voltage of the line (GB 50343-2012 5.4.4).
7. **Degradation measurement** (remove module for offline test): measured leakage current of voltage-limiting SPD must not exceed manufacturer's declared maximum; where the manufacturer gives no value, generally ≤20µA; the ratio of varistor voltage U1mA to Uc is written differently across inspection codes (commonly 1.5~1.86, depending on AC/DC, manufacturer standard, and inspection code; subject to manufacturer specification and local inspection code).
8. **Common errors** (all violate GB 50343-2012 5.4.3 items 8, 10 and 5.4.4): SPD connected ahead of the breaker line side (loses backup protection); grounding lead looped around to the PE bar (exceeds 0.5m); a single SPD stage protecting precision equipment; degraded SPD not replaced; signal SPD Uc below line operating voltage causing continuous leakage heating.

### Scenario 5: Periodic lightning-protection inspection and self-check

1. **Interval**: 6 months for lightning-protection buildings in explosive/fire-hazard environments, 12 months for other protected buildings (GB/T 21431-2023 Chapter 6); new, altered, or extended works must be inspected before commissioning (local inspection codes). Perform a daily check after each lightning strike (GB 50343-2012 8.1.3).
2. **External lightning protection** (GB 50057-2010 and inspection codes):
   - Air-termination mesh: Class I ≤5m×5m or 6m×4m; Class II ≤10m×10m or 12m×8m; Class III ≤20m×20m or 24m×16m; rolling-sphere radii 30m, 45m, 60m respectively (GB 50057-2010 Appendix D and corresponding requirements of Table 5.2.12);
   - Air-termination strip support height preferably ≥150mm; spacing: horizontal flat/stranded conductor 500mm, single round conductor 1000mm, vertical conductor 1000mm; each support withstands 49N vertical pull;
   - Dedicated down-conductors ≥2; average spacing Class I ≤12m, Class II ≤18m, Class III ≤25m;
   - Earth-resistance test terminal / test link on two sides of the building at 0.3m~1.8m above ground;
   - Distance from exposed down-conductors to nearby electrical wiring checked per GB/T 21431-2023.
3. **Welding and corrosion protection** (GB 50169-2016 8.1.8): flat-steel lap ≥2 × strip width with welding on at least three sides; round-to-round and round-to-flat lap ≥6 × round-bar diameter with double-sided welding; treat welds against corrosion. Replace where cross-section corrosion exceeds 1/3 (GB 50343-2012 8.1.5).
4. **Touch/step voltage protection** (GB 50057-2010 and inspection codes): use natural down-conductors on ≥10 columns, or surface-layer soil resistivity within 3m of a down-conductor ≥50kΩ·m (or 5cm asphalt / 15cm gravel layer), or insulate exposed down-conductor below 2.7m with insulation withstand 100kV 1.2/50µs impulse (or at least 3mm cross-linked polyethylene), or install barriers and warning signs.
5. **Reading the report**: focus on four items — earth resistance and measurement conditions (weather, shared or not), continuity resistance, SPD status, and rectification recommendations; the report must be signed by the inspector and checker, issued by the technical lead, and stamped with the inspection seal.

### Scenario 6: Ground faults and interference (live PE, tingling enclosure, disturbed communication)

1. **PE bar / equipment enclosure live or tingling**: de-energize and verify no voltage immediately; de-energized measurement of insulation resistance PE-to-enclosure and PE-to-N; check for repeated N earthing or N/PE mixing in a TN-S system, or leakage from one device feeding back through PE. Never remove PE or "solve" it with a jumper before identifying the cause.
2. **Interference** (VFD, servo, PLC communication disturbed):
   - Shield grounding: single-ended grounding (control-cabinet side) for analogue low-level signals and encoder cables; HF/communication per manufacturer requirements; shields must not float at both ends;
   - Route power and signal cables separately, cross at right angles, avoid long parallel runs;
   - For VFD/servo, follow the manual for 360° shield bonding to PE (shield clamp), not a "pigtail" lead;
   - Equipotential: multipoint bonding among cabinet PE bar, mounting plate, motor enclosure, and metal tray to avoid antenna loops.
   - Main troubleshooting flows: plc-vfd-troubleshooting, servo-motion-troubleshooting.
3. **Sudden rise in earth resistance**: check broken down-conductor, corroded test link, excavation damage, or soil covered by concrete hardening (GB/T 21431-2023 earthing arrangement inspection items: backfill settlement, excavation damage); handle per Scenario 2.

## Key criteria

| Item | Criterion | Basis |
|---|---|---|
| Lightning-protection impulse earth resistance | Class I ≤10Ω; Class II ≤10Ω; Class III ≤30Ω | GB 50057-2010 Chapter 4; GB/T 21431-2023 5.5.3.10 (Table 5) |
| Shared earthing arrangement | Determined by the minimum requirement among connected systems; electronic information systems without data often designed ≤1Ω | GB 50057-2010 Chapter 4; civil-building electrical design (subject to design documents) |
| AC functional / protective earthing | Common requirement ≤4Ω (subject to design documents and local requirements) | Local lightning-protection inspection codes |
| Down-conductor-to-air-termination and down-conductor-to-earth continuity resistance | ≤0.2Ω | GB/T 21431-2023 5.5.2.12 |
| Continuity resistance of equipotential/shielding large metal parts | ≤0.2Ω | GB/T 21431-2023 5.5.4.2, 5.5.5.6 |
| Earthing arrangement electrical continuity | Continuity resistance between adjacent earthing arrangements ≤1Ω | GB/T 21431-2023 5.5.3.9 |
| SPD insulation resistance | Between live terminal and housing ≥50MΩ | GB/T 21431-2023 5.5.6.11 |
| Continuity resistance at long-metal-work elbows/flanges | Bridging required above 0.03Ω; flanges with ≥5 bolts need not be bridged in non-corrosive environments | GB/T 21431-2023 5.5.5.1.1 a), 5.5.5.5; GB 50057-2010 |
| Minimum equipotential bonding conductor cross-section | Between bars and to earthing arrangement: copper 16 / aluminium 25 / iron 50mm²; metal installation to bar: copper 6 / aluminium 10 / iron 16mm² | GB 50057-2010 |
| Man-made earth electrode | Top burial depth ≥0.6m; vertical electrode length preferably 2.5m, spacing ≥5m | GB 50169-2016 8.1.8 |
| Lap weld | Flat steel ≥2 × width (≥3 sides welded); round steel ≥6 × diameter (double-sided); corrosion protection on welds | GB 50169-2016 8.1.8 |
| Air-termination mesh / rolling-sphere radius | Class I 30m, ≤5×5 or 6×4m; Class II 45m, ≤10×10 or 12×8m; Class III 60m, ≤20×20 or 24×16m | GB 50057-2010 Appendix D, Chapter 5 |
| Dedicated down-conductors | ≥2; average spacing Class I ≤12m, Class II ≤18m, Class III ≤25m | GB 50057-2010 Chapter 5; local inspection codes |
| SPD connecting lead | Total length ≤0.5m | GB 50343-2012 5.4.3 item 8 |
| SPD protection level | Up/f = Up + ΔU < Uw, preferably 20% margin | GB 50343-2012 5.4.3 item 10 |
| SPD interstage distance | Switching–limiting <10m, limiting–limiting <5m requires decoupling | GB 50343-2012 5.4.3 item 6 |
| SPD degradation | Replace when indicator operates; leakage current ≤ manufacturer's declared maximum (generally ≤20µA if undeclared) | Local inspection codes (subject to manufacturer specification) |
| Inspection interval | Explosive/fire-hazard areas 6 months; others 12 months | GB/T 21431-2023 Chapter 6 |

## Output format

- **Problem classification** in one sentence (inaccurate measurement / high resistance / missing equipotential / SPD failure / failed inspection item)
- **Criteria**: passing value and standard with clause number (label empirical values as such)
- **Self-check steps** (numbered, marked "de-energized OK / instrument required / qualified agency required")
- **Prioritized checks** (ranked by field frequency (empirical))
- **Do not do** (common mistakes such as forcing a measurement without disconnecting the connection point, lowering the upstream SPD breaker rating, using PE as N)
- **Closing safety reminder** (no measurement in thunderstorms, work at height, licensed boundaries)

## References

- `references/safety.md` — shared safety red lines + supplementary lightning/grounding inspection rules (no measurement in rain, bridge before opening grounding, work at height; mandatory reading)
- `references/grounding-criteria.md` — grounding criteria quick reference: lightning classes and rolling sphere/mesh, electrode dimensions and lap welds, bonding cross-sections, continuity resistance, SPD parameters and degradation criteria, inspection interval and records
- Public standard sources: GB 50057-2010《建筑物防雷设计规范》Chapters 4, 5 and Appendix D; GB/T 21431-2023《建筑物雷电防护装置检测技术规范》Chapters 5, 6, 8 and Appendices A, D, E, F, G, J, K, L; GB 50343-2012《建筑物电子信息系统防雷技术规范》5.4.3, 5.4.4, 6.3, 6.4, 6.5, 8.1; GB 50169-2016《电气装置安装工程 接地装置施工及验收规范》8.1.8, 8.1.9; GB/T 18216.4 (equipotential tester output current and resolution); DL/T 887—2024《杆塔工频接地电阻测量方法》applies only to overhead transmission-line towers and is not a basis for building lightning protection; local lightning-protection device inspection codes (three-pole layout, continuity resistance criteria, SPD inspection items)
