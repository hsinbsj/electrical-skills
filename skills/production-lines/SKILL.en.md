---
name: production-lines
description: Automated production-line troubleshooting: high-frequency fault localization for automotive body welding/final assembly lines, logistics sorting lines, robot and AGV lines, downtime diagnostic roadmaps, and interlinked communication diagnosis. Use when the user asks how to investigate a line stoppage, a robot-cell alarm, a sorting-line sensor false trigger, lost PLC-to-PLC communication, or a slowing cycle time. Not for individual-machine repair or general electrical wiring questions.
---

# Automated Production-Line Troubleshooting

> **Disclaimer**: This skill only compiles publicly available standards and field experience for reference. It does not constitute a specific engineering conclusion for design, installation, acceptance, testing, or safety assessment; actual engineering work must be judged by qualified organizations and personnel against current standards, design documents, and on-site measurements.

> **English reference translation**: This file mirrors the Chinese `SKILL.md` for readability only. All criterion values, standard codes, and the installed standard-profile annotation (`region-profile` in `SKILL.md`) follow the Chinese `SKILL.md`; this file is not separately annotated or maintained as an independent source.

## Purpose

Provide a systematic troubleshooting flow for automated production lines (automotive welding/painting/final assembly, logistics sorting, robot/AGV lines): a rapid-localization roadmap, probability-ranked fault tables, and concrete verification methods. Determine the risk level first and read the safety red lines (`references/safety.md`).

## Core principles

1. **Check HMI alarm numbers and alarm history first** — in most cases the first alarm is the root cause and later alarms are cascade effects.
2. **Check the safety circuit first**: E-stops, safety doors, light curtains/grids, safety relays, two-hand buttons — an open safety circuit presents as "whole line dead, no button works".
3. **Check energy sources next**: three-phase supply (phase loss), air pressure (commonly 0.5~0.7MPa, empirical value; subject to equipment manual/nameplate), hydraulic pressure, cooling water.
4. **Isolate a single station before investigating interlocks**: switch the line to single-station manual mode and test station by station; drill down only after locating the specific station.
5. **Check communications last**: Profinet/EtherCAT/DeviceNet/Modbus faults present as "one station offline, random stoppages".
6. **Always back up before changing programs or parameters**, recording version and who made the change.
7. **Safety first**: before restoring a line and energizing after clearing a fault, confirm personnel evacuation and safety-circuit reset, following LOTO.
8. **Look it up, do not guess**: for models, codes, parameters, or criteria not covered locally, check the official manual or national standard first per "When information is unavailable" and cite the source; if not found, state "unverified".

## When not to use

- Individual-machine repair — see factory-equipment
- General electrical wiring questions — see contactor-wiring, motor-control
- Maintenance regimes and ledgers — see maintenance-plan

## When information is unavailable

Reference material covers common models and frequent entries only. When a model, code, parameter, or criterion is not listed, **do not guess**:

1. **Check local files first**: Search `SKILL.md` and `references/` by brand, series, or code; answer only from a hit and name the source file.
2. **Then consult official sources online**: Search manufacturer manuals, official FAQs, and standard texts. Official channels: manufacturer websites; the National Public Service Platform for Standards Information `openstd.samr.gov.cn` (does not include construction, environmental protection, or food-safety GB standards — for construction standards use the Ministry of Housing and Urban-Rural Development website); IEC standards at `webstore.iec.ch`.
3. **Rank sources**: Official manuals, official FAQs, and standard texts may be used directly; distributor pages, forum posts, and blogs are leads only, not conclusions.
4. **Cite the source**: Give the document name and section or link; never cite a link you have not opened. Where a conflict exists with the accompanying manual, the accompanying manual prevails.
5. **Stop if unverified**: Without network access or official material, state "unverified", give only diagnostic direction, and ask the user for the nameplate model, manual page, or photo.

Safety red lines are unaffected: the LOTO, discharge, and voltage-verification rules in `references/safety.md` always take priority.

## Workflow

### Scenario 1: Whole-line stoppage rapid-localization roadmap

```
Whole-line stoppage
 ├─ Read HMI first alarm → follow its prompt (most common direct hit)
 ├─ No alarm → check safety circuit (E-stop/door/light curtain/safety relay indicators)
 ├─ Safety OK → check energy sources (three-phase power, air, hydraulic) + upstream breaker
 ├─ Single-station manual test → locate the specific station
 │    ├─ Station dead → check that station's supply, PLC I/O, drive alarm, mechanical jam
 │    └─ Station OK → check communications and upstream/downstream interlock signals
 └─ Random stoppage → check interference, grounding, shielding, loose terminals, network packet loss
```

### Scenario 2: Automotive welding / final-assembly line high-frequency faults

| Symptom | Common causes | Verification |
|---|---|---|
| Robot servo alarm (encoder/overload/position deviation) | Low encoder battery voltage, reducer wear, excessive load, broken drag-chain cable core | Read alarm code first; replace encoder battery on schedule (keep power on during replacement); check drag-chain cable continuity and shield |
| Unstable weld quality, cold welds | Worn/oxidized electrode cap, insufficient welding current, large panel gap, shunting | Dress/replace electrode caps; check welding-controller parameters and secondary circuit |
| Sudden whole-line stop with no alarm | Open safety circuit, communication station drop, upstream cabinet trip | Check safety relay lamps, switch lamps, upstream breaker |
| Conveyor not moving | VFD alarm, mechanical jam, photoeye/proximity switch failure | Check VFD code, hand-turn for binding, sensor signal |
| Clamp does not clamp / release | Reed switch failure, bad solenoid valve, bad PLC output | Check reed switch lamp, manual valve override, measure output point |
| Workpiece mislocation | Vision calibration drift, worn locating pin, lost zero | Recalibrate, mechanical check, return to home |
| Frequent random stops | Interference (VFD/welding current), poor grounding, wrong single-ended shield ground | Separate power and signal runs, check shield and grounding, add ferrite cores |

### Scenario 3: Logistics sorting line high-frequency faults

| Symptom | Common causes | Verification |
|---|---|---|
| High barcode read failure rate | Dirty lens, glare, creased/misplaced label, ageing light source, focus drift | Clean lens and light source, adjust focus and angle, check triggering photoeye |
| Parcel jam | Belt slip, seized roller, misaligned guide, oversize parcel | Check belt tension, roller rotation, guide clearance |
| Belt tracking off-centre | Non-parallel rollers, material buildup on drum, uneven tension | Track adjustment, clean material, adjust tension bolts |
| Conveyor will not start | VFD overload/overcurrent alarm, E-stop not reset, pull-cord switch operated, photoeye blocked | Check VFD code (overload often buildup or seized bearing), reset E-stop and pull cord |
| Wrong sorting chute | Encoder pulse loss, barcode-to-chute mapping error, PLC count deviation | Check encoder coupling and shield, verify WCS mapping, inspect counts |
| Random stops, communication faults | Network packet loss, hot switch, loose fibre, IP conflict | Network diagnostics, switch status, optical module |
| Inaccurate weighing | Load-cell off-centre loading, foundation vibration, calibration drift | Recalibrate, check mounting and vibration isolation |

### Scenario 4: Robot / AGV line high-frequency faults

| Symptom | Common causes |
|---|---|
| Robot body abnormal noise / judder | Reducer wear, loose belt, bad joint bearing, load exceeded |
| Position deviation, inaccurate picking | Zero/calibration drift, TCP offset, failed vision calibration, worn gripper |
| Servo alarm (overcurrent/overload/encoder) | Broken drag-chain cable core (high frequency), drive parameters, high reducer drag, low encoder battery |
| Communication loss | Loose/worn bus cable, improper shield grounding, station-number conflict, switch fault |
| Safety stop cannot be reset | Safety door/light curtain triggered, safety relay fault, safety PLC program alarm |
| AGV veering / lost navigation | Worn floor QR codes, dirty LiDAR, shifted reflector, low battery |
| Vision recognition failure | Light-source decay, dirty lens, calibration drift, reflective incoming material |

## Key criteria

- Air pressure commonly **0.5~0.7MPa** (empirical value; subject to equipment manual/nameplate); supply voltage deviation ±7% (GB/T 12325, three-phase up to 20kV); equipment allowable range per nameplate.
- Robot reducer oil change: per manufacturer interval (FANUC commonly 3 years or about 10000~11520 operating hours; each brand per its manual); encoder battery **1-2 years** (FANUC body about annually, controller main board about 2 years).
- Safety light curtain / light grid: clean and functionally test monthly; safety relay functional test every six months.
- Control cabinet / distribution room ambient temperature preferably ≤40℃ (explanation to GB 50053-2013: transformer-room exhaust ≤45℃, intake-to-exhaust temperature difference ≤15℃); freewheeling diode on DC inductive loads, single-ended shield grounding.

## Output format

- **Scenario and risk level** in one sentence
- **Troubleshooting steps** (numbered, marked "de-energized OK / instrument required / licensed personnel required")
- **Most likely causes** (ranked by probability + verification method)
- **Key criteria** (air pressure, voltage, interval values)
- **Safety red lines** (personnel evacuation, LOTO, energization confirmation)

## References

- `references/safety.md` — safety red lines and LOTO (mandatory reading)
- `references/production-lines.md` — line composition, maintenance priorities, detailed management recommendations
