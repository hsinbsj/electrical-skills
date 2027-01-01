---
name: factory-equipment
description: Electrical repair of individual factory machines: AC/DC/inverter welding machines, angle grinders, bench grinders, hacksaws/bandsaws, and machine-tool electrics, including a six-step general repair method. Use when the user asks why a welder will not arc, arcs unstably, an angle grinder will not turn, a bench grinder will not start, a saw has an electrical fault, or a machine-tool motor will not run. Not for production-line interlinked faults, distribution-room system problems, or brand-specific VFD fault codes.
---

# Electrical Repair of Individual Factory Machines

> **Disclaimer**: This skill only compiles publicly available standards and field experience for reference. It does not constitute a specific engineering conclusion for design, installation, acceptance, testing, or safety assessment; actual engineering work must be judged by qualified organizations and personnel against current standards, design documents, and on-site measurements.

> **English reference translation**: This file mirrors the Chinese `SKILL.md` for readability only. All criterion values, standard codes, and the installed standard-profile annotation (`region-profile` in `SKILL.md`) follow the Chinese `SKILL.md`; this file is not separately annotated or maintained as an independent source.

## Purpose

Provide electrical troubleshooting flows for common individual factory machines (welders, angle grinders, bench grinders, saws, machine tools): probability-ranked cause tables, actionable verification methods, and repair safety essentials. Determine the risk level first and read the safety red lines (`references/safety.md`).

## Core principles

1. **Safety first**: After de-energizing welders/inverter equipment, **wait for capacitor discharge** (large capacitors store energy); never open live units or touch circuit boards and power devices.
2. **Outside-in, simple before complex**: Check power cord/plug/fuse/switch first, then motor and windings, and only then core components. Sixty percent of failures are in the periphery!
3. **General six-step repair**: Ask (how it failed) → Look (indicators/burn marks/fuses) → Listen (pickup sound/abnormal noise) → Measure (power, then control, then components) → Compare (against a healthy unit of the same model) → Replace (start with cheap, easy-to-swap parts).
4. **Do not fabricate parameters**: Winding resistance and insulation values follow the equipment nameplate and manual; check official sources per "When information is unavailable".
5. **Handheld tool safety**: Never remove the guard; RCD protection is mandatory (≤30mA); insulation per GB/T 3787-2017: Class I ≥2MΩ, Class II ≥7MΩ, Class III ≥1MΩ (500V megohmmeter).
6. **Look it up, do not guess**: For models, codes, parameters, or criteria not covered locally, check the official manual or national standard first per "When information is unavailable" and cite the source; if not found, state "unverified".

## When not to use

- Production-line interlinked faults — see production-lines
- Distribution room / transformer system problems — see power-calculation
- Brand-specific VFD fault codes — see vfd-fault-codes

## When information is unavailable

Reference material covers common models and frequent entries only. When a model, code, parameter, or criterion is not listed, **do not guess**:

1. **Check local files first**: Search `SKILL.md` and `references/` by brand, series, or code; answer only from a hit and name the source file.
2. **Then consult official sources online**: Search manufacturer manuals, official FAQs, and standard texts. Official channels: manufacturer websites; the National Public Service Platform for Standards Information `openstd.samr.gov.cn` (does not include construction, environmental protection, or food-safety GB standards — for construction standards use the Ministry of Housing and Urban-Rural Development website); IEC standards at `webstore.iec.ch`.
3. **Rank sources**: Official manuals, official FAQs, and standard texts may be used directly; distributor pages, forum posts, and blogs are leads only, not conclusions.
4. **Cite the source**: Give the document name and section or link; never cite a link you have not opened. Where a conflict exists with the accompanying manual, the accompanying manual prevails.
5. **Stop if unverified**: Without network access or official material, state "unverified", give only diagnostic direction, and ask the user for the nameplate model, manual page, or photo.

Safety red lines are unaffected: the LOTO, discharge, and voltage-verification rules in `references/safety.md` always take priority.

## Workflow

### Scenario 1: Welding machines

**AC arc welders (BX1 moving-core / BX3 moving-coil)**:
| Symptom | Common causes | Action |
|---|---|---|
| No arc, no open-circuit voltage | Primary winding open, supply phase loss, poor switch contact, broken electrode cable core | Measure primary circuit voltage and winding continuity |
| Hard to strike, low current | Poor secondary contact, electrode lead too thin/long (voltage drop), inter-turn short, core out of position | Replace with thicker/shorter lead; check winding insulation and connections |
| Welding current not adjustable | Adjustment mechanism jammed, handle slipping | Clean and lubricate; repair mechanism |
| Overheating, frequent trips | Used above duty cycle, blocked air path, fan failure | Operate within duty cycle; clean dust; repair fan |
| Primary fuse blows repeatedly | Primary winding short, rectifier breakdown | Measure insulation and components; **never replace a fuse with iron wire** |

**DC / inverter welders (mainly ZX7)**:
| Symptom | Common causes |
|---|---|
| Fan runs on power-up, no welding output | Driver board failure, IGBT breakdown, secondary fast-recovery diode breakdown, control board fault |
| Trips / explodes as soon as welding starts | IGBT breakdown shorting the rectifier bridge, capacitor failure |
| Low or unstable output current | Fast-recovery diode degradation, abnormal current feedback (Hall sensor / shunt) |
| Frequent protection trips | Overheating (fan, air path), low input voltage, duty cycle exceeded |

**Repair essentials**: discharge after de-energizing (large capacitors); when replacing an IGBT also inspect the driver board and snubber circuit; secondary rectifier diodes must be the same model and batch; apply thermal grease and proper fastening torque.

### Scenario 2: Angle grinder (universal-motor handheld tool)

| Symptom | Common causes | Action |
|---|---|---|
| Does not turn, no sound | Broken power cord core (most common), bad switch, worn-out carbon brushes | Test cord section by section; replace brushes (replace at about 1/3 of original length, or if chipped/sparking; length subject to the model's manual) |
| Intermittent running, heavy sparking | Poor brush contact, worn or oily commutator | Replace brushes, clean commutator (fine abrasive cloth), check spring pressure |
| Weak, overheating | Stator/rotor winding short or open, bearing damage, low voltage | Measure winding resistance; replace bearings |
| Abnormal noise, hot | Gearbox lacking lubricant, worn gears | Add specified grease; replace worn gears |
| Trips (RCD operates) | Degraded winding-to-earth insulation, moisture, damaged cable sheath | Measure insulation (GB/T 3787: Class I ≥2MΩ, Class II ≥7MΩ); dry or rewind |

**Safety red lines**: guard must be fitted and must not be removed (GB/T 3883.203-2025); wheel free of cracks, marked maximum operating speed not below the tool's rated no-load speed; RCD protection mandatory (≤30mA, GB/T 13955-2017 5.7 a)).

### Scenario 3: Bench grinder

- Motor does not turn: bad capacitor, open winding; slow start: reduced capacitance; shaft play / heavy vibration: unbalanced wheel, bad bearings; lamp not lit: 36V/24V safety-voltage lighting, check lighting transformer/bulb (AQ 7007-2013 5.3.2.5).
- **Safety red lines**: replace any wheel with cracks/chips immediately; guards and rests are mandatory (gap ≤3mm and less than 1/2 of the smallest dimension of the workpiece, GB 4674-2009 Clause 4.8); **side grinding is prohibited** (Clause 4.11); perform a ring test (tap and listen for a clear sound) before mounting a new wheel.
- Maintenance: grease bearings every six months; periodically check anchor bolts and guards.

### Scenario 4: Saws (hacksaw / bandsaw)

| Symptom | Common causes |
|---|---|
| Blade does not rise / descend | Faulty limit switch, sticking hydraulic valve, insufficient/dirty hydraulic oil |
| Blade breaks | Excessive tension, feed too fast, material too hard, worn guide blocks |
| Cannot clamp workpiece | Insufficient hydraulic pressure, worn clamp, cylinder seal leak |
| No coolant | Coolant pump blocked/damaged, blocked piping |
| Motor overheats | Excessive load, low voltage, winding problem |

Maintenance: change hydraulic oil and filter at the manufacturer's interval; clean iron filing from the coolant tank; verify limit switch reliability.

### Scenario 5: Machine-tool electrics (lathe / mill / drill / machining centre)

| Symptom | Common causes |
|---|---|
| Spindle does not turn | Contactor not picking up, thermal relay tripped, open button/limit switch, VFD alarm |
| Spindle rotates wrong way | Wrong phase sequence (swap two phases); VFD direction parameter |
| Coolant pump delivers nothing | Pump blocked/bad, contactor not picking up, low level |
| CNC servo alarm | Dirty encoder/scale, servo drive overload, broken cable, encoder battery alarm |
| Limit function fails | Oxidized limit-switch contacts, loose trip dog, improper soft-limit setting |
| Cannot reset after E-stop | E-stop not fully released, open safety circuit (series E-stops), faulty safety relay |
| Lighting / indication not lit | Control transformer fault (primary/secondary winding, fuse) |
| Contact contacts burn frequently | Excessive load current, frequent jogging, insufficient contact rating |

**Maintenance**: clean dust quarterly; de-energized terminal tightening annually; check whether protection settings have been altered (shift-handover focus); back up CNC parameters and PLC programs on schedule; replace encoder batteries with power on; guideway/leadscrew lubrication affects load current — investigate abnormal heating together with mechanical checks.

## Key criteria

- AC arc welder open-circuit voltage **60-80V** (GB/T 15579.1: ≤80V RMS, 113V peak for AC open-circuit voltage in environments with low electric-shock risk); duty cycle (e.g. 35%, 60%) determines continuous operating capability.
- Replace angle-grinder brushes at about 1/3 of original length (or if chipped/sparking), length subject to the model's manual; insulation per GB/T 3787 (Class II tools ≥7MΩ).
- Grinder rest gap **≤3mm** and less than half the smallest dimension of the workpiece (GB 4674-2009 Clause 4.8); side grinding prohibited (use the peripheral face only; Clause 4.11).
- Inverter welder repair **requires discharge** (large capacitors); inspect the driver board when replacing an IGBT.

## Output format

- **Scenario and risk level** in one sentence
- **Most likely causes** (ranked by probability + verification method)
- **Troubleshooting steps** (numbered, marked "de-energized OK / instrument required / licensed personnel required")
- **Key criteria** (voltage, resistance, insulation values)
- **Safety red lines** (discharge, guards, RCD)

## References

- `references/safety.md` — safety red lines and discharge requirements (mandatory reading)
- `references/factory-equipment.md` — welder principles and fault tables, detailed six-step general repair method
