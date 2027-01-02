---
name: plc-vfd-troubleshooting
description: PLC and VFD troubleshooting: indicator interpretation, I/O point checks, communication faults, program-loss recovery, and three-step VFD trip localization (outside-in). Use when the user asks why PLC I/O points do not actuate, RUN/ERROR lamps are abnormal, RS485 communication drops, a VFD reports generic OC/OU/LU codes, or interference causes false operation. Not for brand-specific VFD fault-code meanings or servo drive alarms.
---

# PLC and VFD Troubleshooting

> **Disclaimer**: This skill only compiles publicly available standards and field experience for reference. It does not constitute a specific engineering conclusion for design, installation, acceptance, testing, or safety assessment; actual engineering work must be judged by qualified organizations and personnel against current standards, design documents, and on-site measurements.

> **English reference translation**: This file mirrors the Chinese `SKILL.md` for readability only. All criterion values, standard codes, and the installed standard-profile annotation (`region-profile` in `SKILL.md`) follow the Chinese `SKILL.md`; this file is not separately annotated or maintained as an independent source.

## Purpose

Provide a systematic PLC/VFD troubleshooting flow: outside-in, ranked by field frequency (empirical), with specific numeric criteria. Most alarms (empirically about 70% in the field) are not in the VFD itself but on the input side / output side / parameters — rule out the periphery before opening the unit.

## Core principles

1. **Outside-in**: fixed order: supply → peripheral wiring and loads → components → main board/program. Never start by suspecting core components or opening the unit.
2. **De-energize and discharge first**: after disconnecting VFD mains supply, allow full discharge (all panel indicators off, measured DC bus <50V, Yaskawa GA700 manual criterion); never touch circuit boards or power modules live.
3. **Do not fabricate fault codes**: code meanings **vary by brand and model** and must be checked against the accompanying manual / brand official documentation; this skill gives priority checks for generic code directions only; look up the official manual per "When information is unavailable", and if still not found state "unverified" and ask for brand and model.
4. **Record parameters before acting**: record original parameters before commissioning/changes so they can be restored.
5. **Match replacement parts**: power modules/capacitors/driver ICs must be the same specification; when replacing a power module also inspect the drive circuit, or the new module will fail again.
6. **Look it up, do not guess**: for models, codes, parameters, or criteria not covered locally, check the official manual or national standard first per "When information is unavailable" and cite the source; if not found, state "unverified".

## When not to use

- Brand-specific VFD fault-code meanings — see vfd-fault-codes
- Servo drive alarms — see servo-motion-troubleshooting
- Control-circuit wiring design — see motor-control, contactor-wiring

## Query routing

Locate the right section first, then read it; for anything not in this table follow "When information is unavailable".

| User question | Start with |
|---|---|
| PLC lamp meanings, I/O points not actuating, program loss | Scenario 1 |
| Three-step localization of a VFD trip | Scenario 2 |
| Troubleshooting direction for generic codes such as OC/OU/LU/OH | Scenario 3 |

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

- PLC indicator lamps, I/O addressing, and module errors: PLC manufacturer manuals and system guides; VFD parameters and trip thresholds: VFD manufacturer manuals and official FAQs.

## Workflow

### Scenario 1: PLC troubleshooting (in order)

1. **Read indicator lamps**:
   - POWER off → supply problem (AC220V/DC24V);
   - RUN off, ERROR red → program/hardware fault;
   - BAT on → low battery voltage (risk of losing program on power loss; replace promptly, keeping power on during replacement).
2. **Input points (X/I)**: measure voltage between terminal and COM with a multimeter (sinking NPN conducting reads about DC24V or 0V depending on model; subject to the PLC manual); lamp on but no program signal → check address mapping; lamp off → check button/sensor/supply/common terminal.
3. **Output points (Y/Q)**: relay output — check contact continuity (electrical life order of 100,000+ operations per manufacturer catalog, sharply reduced with inductive loads; subject to accompanying manual); transistor output — measure output voltage (short circuit easily breaks it down; **a freewheeling diode must be placed across DC inductive loads**); output lamp on but device does not move → check external circuit (intermediate relay, contactor coil, fuse, air path).
4. **Communication faults**: RS485 A/B reversed? one 120Ω termination resistor at each end only (TIA/EIA-485-A standard), shield grounded at one end; check baud rate/station number/protocol consistency; for Ethernet/Profinet check IP conflicts, cable, switch lamps, packet loss.
5. **Program and interference**: false operation from poor grounding / VFD interference → separate power and weak-current runs, add shielding and ferrite cores; program loss → battery, interference, misoperation; restore backup.
6. **I/O access error**: program accesses an I/O address absent from hardware configuration, or the module is missing/faulty/poor backplane contact (handled by OB122 on S7-300/400); verify program addresses against hardware configuration, module presence, and wiring.

### Scenario 2: Three-step VFD trip localization (70% of alarms are not in the unit)

1. **Check the input side**: measure R/S/T three-phase voltage with a multimeter; should be balanced; supply deviation per GB/T 12325 is ±7% (353~407V), VFD allowable range per nameplate (commonly ±10%). Unbalance/phase loss → upstream breaker ageing, one fuse blown, burnt contactor contact, loose terminal.
2. **Check the output side**: disconnect motor cable and run with no load. Normal no-load but trips with load → degraded motor insulation, cable earth fault, mechanical jam, **not a broken VFD**.
3. **Check parameters**: acceleration/deceleration times too short (for high-inertia fan/pump acceleration, empirically suggest ≥10s, not a standard value), V/F curve, rated current, protection values altered; **record original parameters before commissioning**.

### Scenario 3: Common generic VFD fault codes (generic directions; specifics per manual)

| Code (generic) | Meaning | Priority checks |
|---|---|---|
| OC / E.OC | Overcurrent | Acceleration time too short, load jam, output short, motor insulation, IGBT module |
| OL / OLU | Overload | Excessive load, mechanical jam, rated-current parameter too low, phase loss |
| OU / E.OV | DC overvoltage | Deceleration time too short, braking unit not enabled, braking resistor open or miswired |
| LU / E.UV | Undervoltage | Input phase loss, ageing rectifier, blown fast fuse, voltage detection circuit |
| OH / E.OH | Overheat | Fan stopped, blocked air path, dried thermal grease, high ambient temperature |
| SC | Output short circuit | Motor cable insulation, wiring short |
| GF / EF | Earth fault / external (great brand variation: Fuji EF = earth fault, Delta EF = external fault) | Confirm meaning by brand first; cable insulation/wiring; external interlock (thermal relay, limit, E-stop) operated |
| CE / COMM | Communication fault | Communication cable, station number, parameters, interference |
| brake flt | Brake fault | Braking-unit wiring (**never connect a braking resistor to the UDC+/UDC- bus — it will burn the charge resistor**) |

## Key criteria

- Input three-phase voltage essentially balanced (supply deviation GB/T 12325: ±7% for three-phase up to 20kV; VFD allowable range per nameplate, commonly ±10%); control-cabinet ambient temperature preferably ≤40℃ (explanation to GB 50053-2013 Clause 6.3.1), humidity 20%-80% non-condensing (>85%RH add dehumidifier heater).
- VFD maintenance: dust cleaning at least annually, shorten by dust buildup (ABB ACS880 maintenance table / Danfoss FC 280 manual / Siemens G120); inspect fan bearings at 2000h, **replace every 2~5 years (per manufacturer)** (typical life 10,000~40,000h); measure electrolytic capacitance annually, **replace below 80% of rated** (Mitsubishi catalog replacement criterion; FR-A800 manual Pr.258 ageing display outputs Y90 warning below 85%; typical life about 10 years in normal environment); full-unit check annually (de-energized, blow dust, disconnect motor cable, measure output-to-earth insulation, criterion per manual).
- Harmonics: where the upstream breaker trips or heats frequently, consider an input reactor (Danfoss design guide commonly 3%~5% impedance, select per VFD manual; harmonic limits per GB/T 14549) to suppress harmonic current.
- After repair: first check three-phase output balance with no load, then observe current and temperature under load.

## Output format

- **Scenario and risk level** in one sentence
- **Troubleshooting steps** (numbered, marked "de-energized OK / instrument required / licensed personnel required")
- **Possible causes** (ranked by field frequency (empirical) + verification method)
- **Key criteria** (voltage, resistance, interval values)
- **Safety red lines** (de-energize and discharge, never open live)

## References

- `references/safety.md` — safety red lines and VFD DC-bus discharge requirements (mandatory reading)
- `references/plc-vfd.md` — indicator interpretation, I/O details, fault-code table, detailed maintenance intervals
