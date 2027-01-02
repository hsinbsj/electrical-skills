---
name: servo-motion-troubleshooting
description: Servo drive and motion-control troubleshooting: five-category alarm classification (power/overload/encoder/position control/mechanical), excessive position deviation, homing failure, oscillation/gain tuning, vertical-axis brake sequencing, regenerative resistor, electronic gear ratio and inertia ratio. Use when the user asks about servo alarms (Mitsubishi MR-J4 AL.xx, Yaskawa Σ-7 A.xx, Delta ASDA AL0xx, Panasonic MINAS Err.xx), a servo not turning, inaccurate positioning, overshoot/oscillation, or lost home. Not for generic VFD fault-code lookup or ordinary motor control circuits.
---

# Servo Drive and Motion-Control Troubleshooting

> **Disclaimer**: This skill only compiles publicly available standards and field experience for reference. It does not constitute a specific engineering conclusion for design, installation, acceptance, testing, or safety assessment; actual engineering work must be judged by qualified organizations and personnel against current standards, design documents, and on-site measurements.

> **English reference translation**: This file mirrors the Chinese `SKILL.md` for readability only. All criterion values, standard codes, and the installed standard-profile annotation (`region-profile` in `SKILL.md`) follow the Chinese `SKILL.md`; this file is not separately annotated or maintained as an independent source.

## Purpose

Provide a systematic servo troubleshooting flow and tuning calculations: classify the alarm into five categories, then apply "outside-in" diagnosis with numeric criteria. Key differences from general VFD troubleshooting: the added **position loop** (excessive deviation / homing), **encoder system** (incremental/absolute/battery), and **vertical-axis brake sequencing** — three high-frequency traps around which this skill is organized.

## Core principles

1. **Safety first**: after de-energizing the main circuit, discharge before work (bus <50V; some Schneider servos require <42.4V DC, subject to the accompanying manual); **when a vertical axis with brake stops on an alarm, the mechanical brake is the last line of defence — never release the brake or disassemble it without fall-arrest measures (hoist/wedge)**; servo motor rotors are permanent magnets — prevent pinch injury and magnetization of tools during disassembly.
2. **Classify before acting**: sort servo alarms into five categories (power/overload/encoder/position control/mechanical); the category determines the diagnostic main line; the same "overload" code means different things on the motor side and drive side — distinguish them.
3. **Do not fabricate alarm codes**: codes vary by brand/model; this skill includes only high-confidence entries from public manuals (Mitsubishi MR-J4/JE, Yaskawa Σ-7, Delta ASDA-B2/B3, Panasonic MINAS A6); **for Inovance SV660 and Siemens V90 only provide the code-lookup path**; for codes not found, check the official manual per "When information is unavailable" and state "unverified" if still unavailable.
4. **Record parameters before tuning**: before adjusting gain/gear ratio/home parameters, copy originals or export a backup; being unable to restore scrambled parameters is a major field taboo.
5. **Change tuning one step at a time**: raise stiffness/gain from low in single steps, back off one step as soon as slight oscillation appears; never make a large jump at once (runaway/resonance risk).
6. **Look it up, do not guess**: for models, codes, parameters, or criteria not covered locally, check the official manual or national standard first per "When information is unavailable" and cite the source; if not found, state "unverified".

## When not to use

- Generic VFD fault codes — see vfd-fault-codes
- Ordinary motor control circuits (forward/reverse, star-delta) — see motor-control
- Mechanical body faults (couplings/leadscrews/bearings) — give direction only, do not cover mechanical workmanship

## Five alarm categories

| Category | Typical symptoms | Main diagnostic line |
|---|---|---|
| Power | Overvoltage/undervoltage/regeneration abnormal/main-circuit abnormal | Input voltage (per specification, commonly ≤±10%; supply quality per GB/T 12325 ±7%) → regenerative resistor and braking configuration → bus voltage → drive body |
| Overload | Motor overload / drive overload (I²t) | Inertia ratio (>30 × is a prime suspect, empirical criterion; subject to allowable value in the motor specification) → mechanical jam / brake not released → wrong electronic gear ratio → torque limit → sizing |
| Encoder | Communication abnormal / low battery / data lost / initial abnormal | Cable shielding and grounding → encoder battery voltage → interference source (power cables run together) → encoder body |
| Position control | Excessive position deviation / homing failure | Command pulse equivalent and gear ratio → gain → mechanical jam → command line (differential/open-collector) → DOG/Z-phase signal |
| Mechanical | Oscillation / abnormal noise / resonance / overshoot | Stiffness level → mechanical resonance (notch filter) → coupling/belt backlash → encoder interference |

## Query routing

Locate the right section first, then read it; for anything not in this table follow "When information is unavailable".

| User question | Start with |
|---|---|
| Which alarm category does this belong to | Five alarm categories |
| Excessive position deviation / following-error alarm | Scenario 1 |
| Homing failure | Scenario 2 |
| Oscillation, noise, overshoot | Scenario 3 |
| Encoder battery and lost home position | Scenario 4 |
| Vertical-axis brake timing | Scenario 5 |
| Regeneration alarm, regenerative resistor overheating | Scenario 6 |
| Electronic gear ratio, inertia ratio, regenerative resistor sizing | Tuning calculations, `scripts/servo_calc.py` |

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

- Servo alarm codes, parameters, and terminals: manufacturer manuals and official FAQs (Mitsubishi, Yaskawa, Delta, Panasonic; for Inovance SV660 and Siemens V90 only a lookup path is given — consult the corresponding manual); encoder specifications and allowable inertia ratio: motor datasheets.

## Workflow

### Scenario 1: Excessive position deviation (following-error alarm, e.g. AL.52 / AL009 / A.d0 / Err24.0)

1. **Distinguish fast from slow**: normal at low-speed JOG, alarm at high speed/in operation → command-side issue (pulse equivalent, gear ratio, command frequency exceeded); alarm even at low speed → mechanical side (jam, brake not released, torque limit).
2. **Command side**: verify electronic gear ratio (see Tuning calculations); whether host pulse output frequency exceeds servo response limit; whether pulse lines are differential (open-collector over long distance easily loses pulses).
3. **Mechanical side**: de-energized hand-rotation to confirm no binding; on a vertical axis confirm the brake is released (unreleased brake is a hidden leading cause); whether torque limit is set too low (stall-style deviation accumulation).
4. **Control side**: position-loop gain too low causing following error to exceed limit; raise stiffness/gain appropriately (one step at a time).

### Scenario 2: Homing failure

1. **Check the DOG (home deceleration) signal**: proximity-switch wiring and supply, oscilloscope/HL for waveform edges, debounce parameter; **relative position of limit and DOG**: DOG inside the limit and homing direction correct.
2. **Check homing-mode parameter and creep speed**: creep speed too high easily overruns the Z phase; starting position too close to DOG causes missed detection.
3. **Check interference**: DOG line routed with power cables, shield single-ended grounding; inductive switch falsely triggered by metal dust.
4. When an absolute system is switched to Z-phase homing, confirm home-position retention data are valid (battery healthy).

### Scenario 3: Oscillation / abnormal noise / overshoot (gain class)

1. **Raise stiffness level from low in single steps**; back off one step as soon as a slight "hum" appears — that is the gain ceiling for the current mechanics.
2. Fixed-frequency squeal/resonance → enable the notch filter (measure resonance frequency or use the manufacturer's auto-measurement function).
3. Low-frequency wobble from coupling/belt backlash or loose anchor bolts cannot be fixed by gain — repair the mechanics first.
4. Random judder from encoder-line interference: check shield grounding and separation from power cables (≥20cm or cross at right angles, field empirical practice).
5. When inertia ratio is too large (>30 ×, empirical criterion), gain cannot be raised: add a reducer, upsize the motor, or accept low stiffness.

### Scenario 4: Absolute encoder battery / lost home

1. Battery / absolute-position alarm (e.g. Mitsubishi AL.25 absolute position lost) → **do not rush to reset the home**: confirm battery voltage (commonly 3.6V lithium; replace below threshold; battery specification and voltage threshold subject to accompanying manual); the drive must be powered on when replacing the battery (replacing with power off still loses data).
2. Lost home (after battery change with power off / encoder data cleared) → re-set home per the mechanical origin (homing procedure + home-position write).
3. Multi-axis systems have independent batteries per axis; log replacement date per axis (battery life about 2~5 years, varies by brand; subject to manual, include in maintenance plan).

### Scenario 5: Vertical-axis brake sequencing (safety critical)

1. **Correct sequence**: enable builds torque → then output brake-release signal; stop/alarm: brake engages by spring force → then remove enable. Reversing the order inevitably causes load drop or brake wear.
2. Use the drive's "brake sequence output" function (e.g. SO output with timing parameters) for automatic sequencing; set delay by "torque-build confirmation", not an arbitrary fixed delay.
3. Commissioning a vertical axis: install mechanical fall-arrest first; after an alarm/E-stop confirm drop distance before resetting.
4. Check brake supply independently of the control circuit: a failed brake rectifier block (abnormal DC brake voltage) is a common cause of "motor fine but shaft will not hold".

### Scenario 6: Regeneration abnormal / regenerative resistor overheating (e.g. AL.30 / A.30 / AL005)

1. High-frequency acceleration/deceleration + large inertia → regenerative energy exceeds internal resistor capacity → external regenerative resistor required.
2. **External resistor terminal definitions and internal-resistor removal/shorting methods differ by model — always check that model's manual terminal diagram before wiring** — wrong wiring at best burns the resistor, at worst the braking unit/drive.
3. Resistance has a **manual-specified minimum allowable value** (prevents braking-unit overcurrent): may only be greater than or equal to, never less than; size power by average regenerative power (see Tuning calculations).
4. Resistor hot but no alarm → first calculate whether duty cycle exceeds design; derate at high ambient temperature.

## Tuning calculations

### Electronic gear ratio (command pulse equivalent)

Defining equation: **CMX / CDV = encoder feedback pulses per revolution ÷ command pulses required per motor revolution**, so that "command pulses × gear ratio = feedback pulses".

- Example: leadscrew lead 10 mm, command unit 1 μm, motor direct-coupled → 10000 μm travel per motor revolution, i.e. 10000 command pulses per revolution; 17-bit encoder (131072) → CMX/CDV = 131072 ÷ 10000 = 8192/625; 24-bit encoder (16777216) → 1048576/625. Substitute the actual pulses per revolution for your model (encoder resolution and gear-ratio formula subject to each brand's manual).
- With reducer/gears: divide by reduction ratio i (travel per motor revolution = lead ÷ i when the mechanism turns once for i motor turns); CMX/CDV upper limit and reduction rules subject to the drive manual.
- Encoder resolution differs by brand (Mitsubishi MR-J4 22-bit/4194304 pulses per revolution, Delta ASDA-B3 24-bit/16777216, ASDA-B2 17-bit/131072, Yaskawa Σ-7 24-bit, etc.) — **check the manual for the actual pulses per revolution of your model before substituting**.
- Symptoms of a wrong gear ratio: command-unit mismatch → wrong travel distance, instantaneous overrun at high speed → position-deviation alarm.

### Inertia-ratio criterion

- Load inertia reflected to the motor shaft divided by rotor inertia: **≤10 × for high-dynamic applications, ≤30 × for general applications**; above that, gain ceiling is low, oscillation and overload are likely. Allowable load inertia ratio differs by manufacturer specification (e.g. Yaskawa SGM7J normal 10 ×, small capacities up to 35 ×); subject to motor specification.
- Where the ratio measured by manufacturer auto-tuning differs greatly from reality (belt / flexible coupling), verify by manual estimation.

### Regenerative resistor sizing estimate

> Based on the rigid-body kinetic-energy formula (general formula in mechanical design handbooks) and engineering estimation; 0.85 is an empirical reduction factor; resistor selection also subject to the drive manual and resistor manufacturer's catalog.

- Single-deceleration regenerative energy E ≈ 0.5 × J_total × ω² (J_total reflected to motor shaft in kg·m², ω = angular velocity before deceleration in rad/s).
- Average regenerative power P ≈ E × decelerations per second × 0.85 (estimated regeneration efficiency factor).
- Selection: resistor rated power ≥ P ÷ resistor utilization factor; **resistance ≥ manual minimum allowable value**; leave 50% margin for frequent start/stop.

### Gain-tuning sequence

1. Stiffness level (vendor one-touch tuning or manual stiffness parameter) low to high, one step at a time;
2. Back off one step at the first sign of oscillation;
3. Fixed-frequency squeal → notch filter;
4. Finally fine-tune position-loop gain, verifying positioning overshoot and settling time.

## Key criteria

- Input voltage per drive specification (commonly ≤±10%; supply quality per GB/T 12325 ±7%); discharge bus <50V before work (some manufacturers require <42.4V DC, subject to accompanying manual).
- Inertia ratio: high dynamic ≤10 × / general ≤30 × (empirical criterion, subject to motor specification, see "Inertia-ratio criterion").
- Encoder battery: commonly 3.6V lithium, replace below threshold, **replace with drive powered on**; life 2~5 years (varies by brand; subject to manual).
- Brake sequencing: build torque before releasing brake, engage brake before removing enable; fall-arrest measures mandatory when commissioning vertical axes.
- Tune one step at a time; encoder resolution substituted into gear ratio subject to manual.

## Output format

- **Alarm-code confirmation** in one sentence (e.g. Delta ASDA-B3 AL009 = excessive position-control error)
- **Category**: which of the five categories
- **Troubleshooting steps** (numbered, marked "de-energized OK / instrument required / fall-arrest measures required")
- **Prioritized checks** (ranked by field frequency (empirical))
- **Tuning advice** (if applicable, with one-step-at-a-time reminder and original-parameter backup reminder)
- **Closing safety reminder** (discharge / fall arrest / licensed personnel)

## References

- `references/safety.md` — shared safety red lines (bus discharge, vertical-axis fall arrest, voltage-verification procedure; mandatory reading)
- `references/servo-alarm-codes.md` — four-brand high-confidence alarm-code tables + Inovance SV660 / Siemens V90 code-lookup paths
- Public manual sources: Mitsubishi MR-J4/JE User Manual (alarm-code chapter), Yaskawa Σ-7 Instruction Manual (alarm list), Delta ASDA-B2/B3 User Manual (abnormal-alarm table), Panasonic MINAS A6 communication/user manual (Err alarms)
- `scripts/servo_calc.py` — electronic gear ratio, inertia ratio, and regenerative-resistor estimator (`--selftest` self-check)
