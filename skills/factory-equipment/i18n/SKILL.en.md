---
name: factory-equipment
description: Electrical repair of individual factory machines: AC/DC/inverter welding machines, angle grinders, bench grinders, hacksaws/bandsaws, and machine-tool electrics, including a six-step general repair method. Use when the user asks why a welder will not arc, arcs unstably, an angle grinder will not turn, a bench grinder will not start, a saw has an electrical fault, or a machine-tool motor will not run. Not for production-line interlinked faults, distribution-room system problems, or brand-specific VFD fault codes.
---

# Electrical Repair of Individual Factory Machines

> **Disclaimer**: This skill only compiles publicly available standards and field experience for reference. It does not constitute a specific engineering conclusion for design, installation, acceptance, testing, or safety assessment; actual engineering work must be judged by qualified organizations and personnel against current standards, design documents, and on-site measurements.

> **English reference translation**: This file mirrors the Chinese `SKILL.md` for readability only. All criterion values, standard codes, and the installed standard-profile annotation (`region-profile` in `SKILL.md`) follow the Chinese `SKILL.md`; this file is not separately annotated or maintained as an independent source.

## Purpose

Provide electrical troubleshooting flows for common individual factory machines (welders, angle grinders, bench grinders, saws, machine tools): field-frequency-ranked cause tables, actionable verification methods, and repair safety essentials. Determine the risk level first and read the safety red lines (`references/safety.md`).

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

## Query routing

Locate the right section first, then read it; for anything not in this table follow "When information is unavailable".

| User question | Start with |
|---|---|
| AC/DC/inverter welder faults | Scenario 1 |
| Angle grinder dead, heavy sparking, RCD tripping | Scenario 2 |
| Bench grinder dead, vibration, wheel safety | Scenario 3 |
| Saw not raising/lowering, blade breakage, poor clamping | Scenario 4 |
| Machine-tool spindle dead, servo alarm, E-stop will not reset | Scenario 5 |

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

- Machine-specific parameters and service data for welders, angle grinders, bench grinders, saws, and machine tools: manufacturer websites and accompanying manuals.
- Safety standard texts: `openstd.samr.gov.cn` and the Ministry of Housing and Urban-Rural Development website.

## Workflow

### Scenario 1: Welding machines

The complete symptom → cause → action tables for AC arc welders (BX1 moving-iron / BX3 moving-coil) and DC/inverter welders (mainly ZX7) are in `references/factory-equipment.md` sections 1.1 and 1.2 and are not duplicated here.

**Service notes**: discharge the large capacitors after de-energizing; when replacing an IGBT also check the drive board and snubber circuit; secondary rectifier diodes must be the same model and batch; apply thermal paste and tighten to spec.

### Scenario 2: Angle grinder (universal-motor handheld tool)

The angle-grinder fault table (dead / heavy sparking / weak and hot / abnormal noise / RCD tripping) is in `references/factory-equipment.md` section 2.

**Safety red line**: the guard must be fitted and must not be removed (GB/T 3883.203-2025); the wheel must be crack-free and its marked maximum speed not below the tool no-load speed; an RCD is mandatory (≤30mA, GB/T 13955-2017 5.7 a)).

### Scenario 3: Bench grinder

- Motor does not turn: bad capacitor, open winding; slow start: reduced capacitance; shaft play / heavy vibration: unbalanced wheel, bad bearings; lamp not lit: 36V/24V safety-voltage lighting, check lighting transformer/bulb (AQ 7007-2013 5.3.2.5).
- **Safety red lines**: replace any wheel with cracks/chips immediately; guards and rests are mandatory (gap ≤3mm and less than 1/2 of the smallest dimension of the workpiece, GB 4674-2009 Clause 4.8); **side grinding is prohibited** (Clause 4.11); perform a ring test (tap and listen for a clear sound) before mounting a new wheel.
- Maintenance: grease bearings every six months; periodically check anchor bolts and guards.

### Scenario 4: Saws (hacksaw / bandsaw)

The saw fault table (no raise/lower, blade breakage, poor clamping, no coolant, motor overheating) is in `references/factory-equipment.md` section 4.

Maintenance: change hydraulic oil and filter at manufacturer intervals, clean swarf from the coolant tank, and check limit-switch reliability.

### Scenario 5: Machine-tool electrics (lathe / mill / drill / machining centre)

The machine-tool fault table (spindle dead, wrong rotation, no coolant, CNC servo alarm, limit failure, E-stop will not reset, no lighting, frequent contactor burn-out) is in `references/factory-equipment.md` section 5.

**Maintenance**: clean quarterly; retighten terminals annually with power off; check that protection settings have not been changed (a shift-handover focus); back up CNC parameters and PLC programs on schedule and replace encoder batteries with power on; guideway/screw lubrication affects load current — judge abnormal heating together with mechanical checks.

## Key criteria

- AC arc welder open-circuit voltage **60-80V** (GB/T 15579.1: ≤80V RMS, 113V peak for AC open-circuit voltage in environments with low electric-shock risk); duty cycle (e.g. 35%, 60%) determines continuous operating capability.
- Replace angle-grinder brushes at about 1/3 of original length (or if chipped/sparking), length subject to the model's manual; insulation per GB/T 3787 (Class II tools ≥7MΩ).
- Grinder rest gap **≤3mm** and less than half the smallest dimension of the workpiece (GB 4674-2009 Clause 4.8); side grinding prohibited (use the peripheral face only; Clause 4.11).
- Inverter welder repair **requires discharge** (large capacitors); inspect the driver board when replacing an IGBT.

## Output format

- **Scenario and risk level** in one sentence
- **Most likely causes** (ranked by field frequency (empirical) + verification method)
- **Troubleshooting steps** (numbered, marked "de-energized OK / instrument required / licensed personnel required")
- **Key criteria** (voltage, resistance, insulation values)
- **Safety red lines** (discharge, guards, RCD)

## References

- `references/safety.md` — safety red lines and discharge requirements (mandatory reading)
- `references/factory-equipment.md` — welder principles and fault tables, detailed six-step general repair method
