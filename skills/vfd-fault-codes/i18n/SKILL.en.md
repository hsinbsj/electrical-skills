---
name: vfd-fault-codes
description: VFD fault-code lookup for 15 brands: code tables, diagnostics, reset methods. Use when a brand/model VFD fault code is reported (Err01, F0002, OCF). Not for servo alarms or generic troubleshooting.
---

# VFD Brand Fault-Code Quick Reference

> **Disclaimer**: This skill only compiles publicly available standards and field experience for reference. It does not constitute a specific engineering conclusion for design, installation, acceptance, testing, or safety assessment; actual engineering work must be judged by qualified organizations and personnel against current standards, design documents, and on-site measurements.

> **English reference translation**: This file mirrors the Chinese `SKILL.md` for readability only. All criterion values, standard codes, and the installed standard-profile annotation (`region-profile` in `SKILL.md`) follow the Chinese `SKILL.md`; this file is not separately annotated or maintained as an independent source.

## Purpose

VFD fault codes **vary by brand and model**; generic codes give direction only. This skill compiles high-frequency fault codes from mainstream manufacturers' public manuals into tables: identify brand and series first, then look up the code meaning, diagnostic priority, and reset method. Only publicly documented manufacturer material is listed; no code meanings are fabricated.

## Core principles

1. **Identify the brand before the code**: the same alphanumeric code can mean different things in different brands (for example `OC1` is acceleration overcurrent on Fuji, `OC-A` is acceleration overcurrent on TECO; `OC` means overcurrent on Delta; Fuji `EF` is earth fault, not external fault); always confirm brand and series (panel/nameplate model).
2. **List only public sources**: the tables below are compiled from publicly available manufacturer manuals/official FAQs and do not guarantee coverage of all models; for a code not found locally, follow "When information is unavailable" to check the official manual and still not found, state "unverified" and ask the user for brand and model.
3. **Outside-in**: prioritize checking input power → motor/cable → load → parameters → VFD body; most alarms originate in the periphery.
4. **Safety first**: stopping for wiring inspection can be done de-energized; work involving the DC bus/IGBT requires discharge (DC bus <50V; some models require <42V DC, subject to the accompanying manual) before touching anything — never open the unit live.
5. **Look it up, never guess**: for models, codes, parameters, or criteria not covered locally, check the official manual or national standard first per "When information is unavailable" and cite the source; if not found, state "unverified".

## When not to use

- Servo drive alarms — see servo-motion-troubleshooting
- Brand-agnostic generic troubleshooting flows — see plc-vfd-troubleshooting
- VFD selection and load calculations — see power-calculation

## Query routing

Locate the right section first, then read it; for anything not in this table follow "When information is unavailable".

| User question | Start with |
|---|---|
| A concrete brand and fault code is reported | Brand fault-code overview → `references/vfd-fault-codes.md` |
| Only a generic code such as OC/OV/UV/OH/GF/CE is given | Workflow: grasp the key criteria |
| Brand unknown, need the diagnosis order first | Workflow: four localization steps |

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

- Brand fault codes and reset methods: manufacturer manuals and official FAQs (public manuals/guides for the 15 brands are listed under References); non-public or internal material is not included.

## Workflow

### Locate in four steps

1. **Identify the series**: read panel/nameplate to confirm brand and series (e.g. Inovance MD500 / Siemens G120 / ABB ACS880 / Schneider ATV630 / Mitsubishi FREQROL-E700 / Delta VFD-E).
2. **Look up the code**: use the brand table below to locate the code; the table gives "priority checks".
3. **Check the periphery first**: power → motor/cable → load → parameters; mechanical jams and cable insulation faults account for the majority.
4. **Reset**: most faults can be cleared with `STOP/RESET` or power cycle after the cause is removed; only consider internal failure (driver board/power module/rectifier/sensing) when the fault **recurs after reset**.

### Grasp key criteria

- **Overcurrent (OC class)**: identify which phase of operation triggers it — acceleration → check acceleration time/load; constant speed → check motor/mechanics; deceleration → check braking.
- **Overvoltage (OV class)**: check bus voltage; deceleration too fast / missing braking resistor / high supply voltage.
- **Undervoltage (UV/LU class)**: check incoming three phase, fuses, rectifier, starting inrush of a large motor.
- **Overheat (OH/FIN class)**: fan, air path, ambient temperature, carrier frequency.
- **Earth fault (GF class)**: motor/cable insulation — megger it; do not blame the VFD first. **Whether EF belongs to this class depends on the brand: EF is earth fault on Fuji, but external-terminal fault on Delta and external fault on INVT — always go back to the brand table, never group by code name across brands.**
- **Communication (CE/COM class)**: 485 A/B, termination resistors (standard TIA/EIA-485-A: one 120Ω at each end only), station number/baud rate, shield grounding. **CF is not a communication code: CFF/CFI on Schneider are configuration errors and cF1~cF3 on Delta are memory/internal-circuit faults; treat it as communication class only after checking the brand table.**

## Brand fault-code overview

> Detailed troubleshooting tables are in `references/vfd-fault-codes.md` (progressive disclosure: the body keeps only localization pointers; read the detailed table for the relevant brand; each brand section header names the manual and chapter). Lookup order: identify brand/series → determine code family in the table below → read the corresponding brand table in references.

| Brand | Code family | High-frequency code examples |
|---|---|---|
| Inovance MD500 | Err01~Err62 | Err02/03/04 accel/decel/constant-speed overcurrent; Err05/06/07 accel/decel/constant-speed overvoltage; Err14 module overheat; Err23 earth fault (Err01 = inverter-unit protection; subcodes per manual) |
| Siemens G120/MM440 (G120X/XA uses another code family) | F0001~F0051 / F3000x | F0001 overcurrent / F0002 overvoltage / F0020 phase loss / F0021 earth fault / F0022 power-component fault (G120X uses F30001 overcurrent) |
| ABB ACS580/880 (numeric codes) / ACS550/355 (F codes) | Two code systems | ACS880: 2310 overcurrent / 3210 overvoltage / 2340 short circuit / 2330 earth leakage; ACS550/355: F0001 overcurrent / F0004 output short / F0016 earth fault |
| Schneider ATV | Letter codes | OCF overcurrent / USF undervoltage / OHF overheat / SCF short circuit |
| Mitsubishi FREQROL | E.xx | E.OC1 acceleration overcurrent / E.OV3 deceleration overvoltage / E.UVT undervoltage |
| Delta VFD-M / VFD-E | Letter codes | OC overcurrent / oCA·ocd·ocn phase-specific overcurrent / OV overvoltage / LU(Lv) undervoltage / PHL input phase loss / GFF earth fault (OL=150% 60s) |
| Invt GD20 | OUt/OC/OV numeric codes | OC1 acceleration overcurrent / OV2 deceleration overvoltage / OUt1 inverter U-phase protection (not an Err code) |
| TECO N3 | Hyphenated letter codes | OC-A accel / OC-D decel / OC-C constant-speed overcurrent / OV-C overvoltage |
| Hope Senlan SB200 | Er.xx codes | Er.ocA accel overcurrent / Er.oud decel overvoltage / Er.dcL running undervoltage |
| AB PowerFlex 523/525 and 753/755 | F numeric codes (two numbering sets, some same numbers with different meanings) | 525: F5 overvoltage / F7 motor overload / F13 earth fault / F38 U-phase to earth; 755: F9 transistor overtemperature / F55 control-board overtemperature / F38~F40 earth fault / F41~F43 phase-to-phase |
| Danfoss FC51 / FC301·FC302 | Alarm numeric codes (two sets, FC302 has more) | FC51: Alarm 4 phase loss / 13 overcurrent / 14 earth fault; FC302 additionally Alarm 5·6 bus high/low, 34 fieldbus, 50~58 AMA |
| Fuji FRENIC | Letter codes | OC1 accel / OC2 decel / OC3 constant-speed overcurrent; EF earth fault; OH2 external alarm |
| Hitachi WJ200/SJ-P1 | E numeric codes | E01 constant-speed overcurrent / E02 decel overcurrent / E03 accel overcurrent / E07 overvoltage |
| Omron 3G3MX2 | E numeric codes + subcodes | E01 constant-speed overcurrent / E03 accel overcurrent / E07 overvoltage (.□ is a phase subcode) |
| Sanken VM06 | Phase-letter codes | oCA accel overcurrent / oCd decel overcurrent / ouA overvoltage / LuA undervoltage / oH overheat |

## Key criteria

- **Ask three questions first**: what brand/model / when does it occur (power-on, acceleration, constant speed, deceleration) / has it been repeatedly reset? With those three, table lookup accuracy improves markedly.
- **Insulation criterion**: phase-to-phase resistance is a conducting resistance (ohm level), not judged in MΩ; insulation means phase-to-earth — **disconnect motor/cable from the VFD before meggering** (to avoid damaging the drive), 500V megohmmeter; acceptance limit per motor manual (e.g. ABB specifies >100MΩ under stated conditions), field experience flags <5MΩ as risky.
- **Overcurrent three-state localization**: acceleration → acceleration time/torque boost; constant speed → load and motor; deceleration → braking and deceleration time.
- **Voltage criterion (380V system)**: supply voltage deviation per GB/T 12325 is ±7% (353~407V); typical VFD allowable input variation ±10%, subject to nameplate; bus undervoltage/overvoltage trip thresholds vary by brand and voltage class — 400V-class models commonly around 400V-class undervoltage and 800~820V-class overvoltage (e.g. Schneider ATV630 820V), always subject to the accompanying manual.
- **Reset methods**: panel STOP/RESET; power cycle; auto-reset parameter (e.g. Schneider Atr; parameter name varies by brand). **Auto-reset carries auto-restart risk**: if the run command remains, the machine restarts as soon as the fault clears; confirm machine and personnel safety before enabling (Schneider official FA173390 states this risk explicitly). **Fault persists after repeated resets** → stop forcing resets; check the periphery first, then consider repair.

## Output format

- **Brand/series confirmation** in one sentence (e.g. Inovance MD500, Err02 acceleration overcurrent)
- **Troubleshooting steps** (numbered, marked "de-energized OK / instrument required / licensed personnel required")
- **Priority checks** (ranked by field frequency (empirical))
- **Reset method** + safety reminder (de-energize / discharge)

## References

- `references/safety.md` — safety red lines and VFD DC-bus discharge requirements (mandatory reading)
- `references/vfd-fault-codes.md` — detailed brand fault-code tables and diagnostic points
- Public manual sources (for traceability only; content already compiled):
  - Inovance: MD500 User Manual (official PDF), MD500E-HP Quick Manual
  - Siemens: G120 official FAQ / service pages
  - ABB: ACS580/880 fault-code table (official and after-sales material)
  - Schneider: ATV320 alarm-code table / official FAQ (OPF2, SOF, etc.)
  - Mitsubishi: FREQROL official FAQ (E.UVT/E.OC1, etc.), FR-D700/FR-E700 manuals
  - Delta: VFD-E official FAQ, VFD-M fault-code table
  - Invt: Goodrive20 Series User Manual V2.7 (6.2.3 fault-code table)
  - TECO: N3 Instruction Manual (abnormal-display chapter)
  - Hope Senlan (SLANVERT): SB200 User Manual Chapter 7 (Er.xx fault table; manual cover: Hope Senlan Science & Technology Holding Corp., Ltd.)
  - AB: PowerFlex 520 Series User Manual Fault Code chapter; PowerFlex 750 Series Programming Manual 750-PM001N fault table (Rockwell public material)
  - Danfoss: FC51 Operating Guide Chapter 6; FC301/FC302 Design Guide Alarm List (Danfoss public Chinese edition)
  - Fuji: FRENIC-MEGA/VP Instruction Manual (protection-action chapter)
  - Hitachi: WJ200 Instruction Manual (E01~E83 protection display)
  - Omron: 3G3MX2 User Manual Chapter 7 + official FAQ (E codes and .□ subcodes)
  - Sanken: SAMCO vm06 Instruction Manual 8-4 alarm status (oCA/ouA/LuA, etc.)
