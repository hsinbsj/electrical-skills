---
name: lighting-emergency
description: Lighting and emergency lighting circuit design and troubleshooting: illuminance criteria (offices/workshops/warehouses etc.) and lighting power density (LPD) limits, single-phase 16A and 25-luminaire circuit limits, lighting distribution and switching, fire emergency lighting and exit signs (evacuation illuminance tiers 10/5/3/1lx, battery duration, Type A/B luminaires, 60 luminaires / 6A / 10A / 80% emergency circuit limits), illuminance measurement and acceptance, plus flicker, nuisance tripping, dim lamps, and emergency luminaires failing to switch over. Use when the user asks how many lux a space needs, how many luminaires one circuit can serve, what cable size to use, how long emergency lights must last or how to install them, or why a lamp flickers or trips. Not for lighting design in hazardous areas, daylighting calculations, or a substitute for design-institute drawings and fire acceptance opinions.
---

# Lighting and Emergency Lighting Circuits

> **Disclaimer**: This skill only compiles publicly available standards and field experience for reference. It does not constitute a specific engineering conclusion for design, installation, acceptance, testing, or safety assessment; actual engineering work must be judged by qualified organizations and personnel against current standards, design documents, and on-site measurements.

> **English reference translation**: This file mirrors the Chinese `SKILL.md` for readability only. All criterion values, standard codes, and the installed standard-profile annotation (`region-profile` in `SKILL.md`) follow the Chinese `SKILL.md`; this file is not separately annotated or maintained as an independent source.

## Purpose

Organize frequent field and retrofit questions — "how many lux for this room", "maximum luminaires per circuit", "what cable size", "how to set emergency illuminance and battery duration", "why does the lamp flicker or trip" — into criteria with standard clause numbers and an executable sequence. Lighting is characterized by **design values being in standards while field issues usually lie in circuits and installation details**: 30 × 9W LED downlights on one batch exceed the "25 luminaires per single-phase branch circuit" limit (GB/T 50034-2024 7.2.2); an emergency luminaire with adequate illuminance and duration still fails acceptance if an RCD is installed on the distribution board's output circuit (GB 51309-2018 3.3.2). This skill is organized as "set illuminance and quality → calculate circuits and wiring → separate rule set for emergency lighting → measurement and acceptance → fault diagnosis".

## Core principles

1. **Safety first**: Before replacing lamps, modifying circuits, or opening a distribution board, complete de-energize → lockout/tagout → discharge → voltage verification per `references/safety.md`; **switching off the wall switch is not de-energizing** (indicator/electronic switches, two-way control, and centralized control circuits may remain live). Open the branch-circuit breaker and verify no voltage before changing a lamp. Work at height follows high-altitude work procedures. Emergency lighting and exit signs are fire-fighting facilities: inspection or shutdown requires filing/approval; do not remove, obstruct, or alter circuits without authorization.
2. **Calculate before selecting**: First set the illuminance criterion (GB/T 50034-2024 Chapter 5) and LPD limit (GB 55015-2021 Table 3.3.7; target values in GB/T 50034-2024 Section 6.3), then calculate luminaire count and power, and only then conductor cross-section, breaker, and circuit division — reversing the order leads to "cable large enough but too many luminaires" or "luminaire count compliant but excessive drop making the far end dim".
3. **Circuit limits are hard red lines**: normal lighting single-phase branch current should not exceed 16A and the number of connected light sources or LED luminaires should not exceed 25 (GB/T 50034-2024 7.2.2); any emergency lighting distribution circuit should serve no more than 60 luminaires, total luminaire power no more than 80% of circuit rated power, Type A circuit rated current no more than 6A, Type B no more than 10A (GB 51309-2018 3.3.5, 3.3.6).
4. **Judge emergency lighting on three criteria together: illuminance tier + battery duration + response time**: minimum horizontal floor illuminance by occupancy is 10 / 5 / 3 / 1 lx in four tiers, battery duration by building type 1.5h / 1.0h / 0.5h, response time ≤0.25s in high-hazard areas and ≤5s elsewhere (GB 51309-2018 3.2.5, 3.2.4, 3.2.3). Checking only one misses items.
5. **Standard values carry standard numbers; empirical values are labeled as such**: every numeric criterion here either carries a standard and clause number (GB/T 50034-2024, GB 55015-2021, GB 51309-2018, GB 55016-2021, GB/T 5700-2023, etc.) or is explicitly marked "empirical / subject to design documents"; where mandatory codes issued after 2022 (GB 55016-2021, GB 55037-2022, GB 55036-2022) supersede older provisions, the current code and design documents prevail.
6. **Look it up, do not guess**: for occupancies, industry-specific requirements, or luminaire parameters not covered locally, check the standard text or manufacturer data per "When information is unavailable" and cite the source; if not found, state "unverified".

## When not to use

- Lighting design and explosion-proof luminaire selection for hazardous areas (chemical plants, oil depots, dusty workshops) — per GB 50058 and other special codes, by specialist designers
- Building daylighting design, window-to-floor ratio, curtain-wall reflected-light analysis — per the daylighting chapter of GB 55016-2021 and lighting design drawings
- Luminaire photometric design, DIALux/illuminance software modelling, road lighting calculations — specialist lighting design
- Contactor/relay latching and interlocking, motor control circuits — see contactor-wiring, motor-control (this skill covers lighting distribution boards and lighting circuits only)
- General ampacity, voltage-drop, breaker/contactor coordination calculations — see cable-sizing (this skill gives lighting circuit limits only)
- Fire acceptance conclusions and test-agency reports for emergency lighting — issued by qualified agencies; this skill provides self-check methods and criterion interpretation only

## Common misconceptions

| Common claim | Actual situation | Basis |
|---|---|---|
| "300lx office illuminance is a mandatory minimum; meeting it means compliance" | Illuminance criteria are maintained average illuminance on the reference plane (minimum value); permissible deviation of calculated design illuminance from the criterion is +20% with no negative deviation; uniformity, glare, colour rendering, and LPD limits must also be met | GB/T 50034-2024 4.1.5, 5.1; GB 55015-2021 Table 3.3.7 |
| "Dozens of LEDs on one circuit are fine, current is small" | Single-phase branch current should not exceed 16A, and the number of connected light sources or LED luminaires should not exceed 25 — both the luminaire-count limit and the current limit apply | GB/T 50034-2024 7.2.2 |
| "Emergency lights just need to be on; 1lx is enough everywhere" | Minimum horizontal floor illuminance tiers: ≥10lx in ward-building/surgery refuge rooms, elderly care facilities, stairwells/vestibules/refuge corridors in crowded places, elderly care facilities, ward buildings or surgery departments; ≥5lx in other stairwells, vestibules, refuge corridors, fire-elevator vestibules; ≥3lx in crowded places and large halls; ≥1lx in other evacuation corridors, guest rooms, and manned areas | GB 51309-2018 3.2.5 Table 3.2.5 |
| "Emergency lights on the same circuit as normal lights, or adding an RCD is safer" | Residual current devices **must not** be installed in the input or output circuits of emergency lighting distribution boxes/central power supplies; output circuits are strictly prohibited from feeding switches, sockets, or other loads outside the system | GB 51309-2018 3.3.2 |
| "220V luminaires are fine for emergency lighting" | Luminaires at 8m above the floor or less must be Type A (rated operating voltage of both mains and battery supply ≤DC36V); floor exit signs must be centralized-supply Type A; self-contained Type B is permitted only in residential evacuation corridors/stairwells without a fire control room | GB 51309-2018 3.2.1, 2.0.3 |
| "A few minutes of emergency lighting is enough" | Battery duration: civil buildings taller than 100m ≥1.5h; medical, elderly care, public buildings over 100000m² total floor area, underground/semi-underground buildings over 20000m² ≥1.0h; other buildings ≥0.5h | GB 51309-2018 3.2.4 |
| "Flicker/stroboscopic effect is a lamp quality problem; just replace the lamp" | Flicker index Pst^LM should not exceed 1 (GB 55016-2021 3.3.7); stroboscopic visibility measure SVM should not exceed 1.3 in long-term work areas, with children/youth areas per GB 55016-2021 (GB/T 50034-2024 4.4.2). The 2013 edition's clause on "high-frequency electronic ballasts / tapping different phase sequences" was removed in the 2024 edition | GB 55016-2021 3.3.7; GB/T 50034-2024 4.4.1, 4.4.2 |
| "A slightly dim lamp at the far end does not matter" | Luminaire terminal voltage should not exceed 105% of rated; in general work areas should not fall below 95% (90% allowed in small general work areas far from the substation; emergency lighting and SELV supply should not fall below 90%) | GB/T 50034-2024 7.1.3 |
| "Exit signs on the ceiling only need to look good; spacing is unrestricted" | Directional sign spacing has hard requirements: in enclosed corridors/stairs, ≤20m when the sign face is perpendicular to the evacuation direction and ≤10m when parallel; for larger signs in open spaces ≤30m/≤15m or ≤20m/≤10m; continuous floor directional signs ≤3m and centred in the corridor | GB 51309-2018 3.2.9 |

## Query routing

Locate the right section first, then read it; for anything not in this table follow "When information is unavailable".

| User question | Start with |
|---|---|
| Required illuminance or LPD limit for a space | Scenario 1 |
| How many luminaires one circuit may serve, cable size | Scenario 2 |
| Emergency-lighting illuminance, duration, luminaire type and installation | Scenario 3 |
| How to measure illuminance and self-check acceptance | Scenario 4 |
| Flicker, stroboscopic effect, tripping, dim lamps, emergency lights not transferring | Scenario 5 |
| Common misconceptions and the governing clauses | Common misconceptions |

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

- Illuminance and LPD: National Public Service Platform for Standards Information `openstd.samr.gov.cn` (GB/T 50034, GB/T 5700 and other recommended/publicly available standards; mandatory codes such as GB 55015 and GB 55016 are published on the Ministry of Housing and Urban-Rural Development website).
- Construction and fire codes: MOHURD website and fire-rescue authority pages (GB 51309, GB 55037, GB 55036); local plan-review and fire-acceptance rules on local housing/fire department websites.
- Luminaire parameters: manufacturer product manuals and test reports. Search patterns: `"<standard number> <clause> text"`, `"<occupancy> illuminance criterion GB 50034"`, `"<manufacturer> <model> luminaire specifications pdf"`.

## Workflow

### Scenario 1: Set illuminance, luminaire count, and LPD by occupancy (first step of design/retrofit)

1. **Set the illuminance criterion** (GB/T 50034-2024 Chapter 5; common values in `references/lighting-criteria.md` Section 1): general office 300lx, executive office/design room 500lx, meeting room 300lx (video conference 750lx), general corridor 50lx (upscale 100lx), public garage driveway 50lx / parking space 30lx, general retail hall 300lx, classroom desk 300lx (blackboard 500lx), ward 200lx; industrial rough machining 200lx, general machining 300lx, precision machining 500lx; warehouse bulk 50lx, general goods 100lx, semi-finished 150lx, fine goods 200lx (1.0m horizontal plane) (GB/T 50034-2024 Tables 5.3.2, 5.3.3, 5.3.6, 5.3.8, 5.4.1, 5.5.1). Permissible deviation of calculated design illuminance from the illuminance criterion is +20% with no negative deviation (GB/T 50034-2024 4.1.5).
2. **Check lighting quality at the same time**: illuminance uniformity for continuous prolonged visual tasks ≥0.6 (classroom writing board ≥0.8, operating room ≥0.7); unified glare rating UGR ≤19 for prolonged visual tasks; general colour rendering index Ra ≥80 and R9 ≥0 in rooms with long-term work or occupancy; Ra ≥90 where colour discrimination is critical (GB 55016-2021 3.3.3~3.3.8). Luminaire protection against electric shock: Class 0 luminaires are prohibited in all occupancies; accessible surfaces above 70℃ require isolation protection (GB 55016-2021 3.1.4, 3.1.5).
3. **Calculate luminaire count**: utilization-factor method, maintained average illuminance Eav = N·Φ·U·K / S (N = number of luminaires, Φ = lumens per luminaire, U = utilization factor, K = maintenance factor, S = area), giving N = E·S / (Φ·U·K); take U from the manufacturer's photometric data and K by room pollution level (near 0.8 in clean areas, lower in general industry, **empirical / subject to the design manual**). The watt-per-square-metre method is only a rough proposal-stage estimate without manufacturer photometric data — **empirical practice**.
4. **Check the LPD limit** (current values per GB 55015-2021 Table 3.3.7, target values per GB/T 50034-2024 Section 6.3; common values in `references/lighting-criteria.md` Section 2): LPD = ΣP / S, where ΣP is the sum of input power of light sources plus ballasts/drivers in the room. General office 300lx limit ≤8.0 W/m² (target ≤6.5); executive office/design room 500lx ≤13.5 W/m² (target ≤9.5); meeting room 300lx ≤8.0 W/m²; general corridor 50lx ≤2.0 W/m² (target ≤1.5); rough machining 200lx ≤6.5 W/m², general machining 300lx ≤10.0 W/m², precision machining 500lx ≤15.0 W/m²; bulk warehouse 50lx ≤2.0 W/m², general warehouse 100lx ≤3.5 W/m² (GB 55015-2021 Tables 3.3.7-3, -11, -12; GB/T 50034-2024 Tables 6.3.5, 6.3.14, 6.3.15). If the limit is exceeded, reduce luminaire power or improve efficacy first — do not cut luminaire count at the expense of illuminance.
5. **Select luminaires**: for LED luminaires check driver efficiency and power factor (when power factor does not meet utility requirements, provide reactive compensation per GB 55015-2021 3.3.2; source/driver efficacy per GB/T 50034-2024 6.2.1); for flicker-sensitive areas choose low-flicker drivers and verify against Pst^LM≤1 and SVM limits (GB 55016-2021 3.3.7, GB/T 50034-2024 4.4); select IP rating by environment — IP67 for outdoor and floor exit signs, IP65 for tunnels and damp locations (GB 51309-2018 3.2.1, emergency luminaires only).

### Scenario 2: Lighting distribution circuits and switching (current, wiring, breaker)

1. **Calculate circuit current**: single-phase 220V circuit I = ΣP / (220V × cosφ); LED power factor is high, often approximated above 0.9; for discharge lamps use the compensated power factor (compensation requirements in GB 55015-2021 3.3.2).
2. **Check circuit limits**: normal lighting single-phase branch current should not exceed 16A and the number of connected light sources or LED luminaires should not exceed 25 (GB/T 50034-2024 7.2.2); sockets should not share a branch circuit with general lighting (GB/T 50034-2024 7.2.2 item 3); three-phase distribution mains should be balanced, maximum phase load not greater than 115% of the three-phase average and minimum phase not less than 85% (GB/T 50034-2024 7.2.2).
3. **Size branch wiring**: lighting branch circuits must use copper insulated conductors with cross-section not less than 1.5mm² (GB/T 50034-2024 7.2.7); common practice uses 2.5mm² for 16A circuits and 1.5mm² for 10A circuits (consistent with the cable–breaker coordination table in cable-sizing); for three-phase circuits mainly supplying discharge lamps, the neutral cross-section must not be less than the phase cross-section, and where 3rd-harmonic current exceeds 33% of fundamental current, size the neutral by neutral current (GB/T 50034-2024 7.2.2 items 8, 9).
4. **Select protective devices**: choose breaker by conductor cross-section and circuit current; Type C curve suits lighting capacity circuits; lamp inrush (LED driver capacitor charging, discharge-lamp starting current) can cause immediate trip on closing — verify against manufacturer data or split into groups (**empirical / subject to manufacturer data**).
5. **Check voltage deviation**: luminaire terminal voltage should not exceed 105% of rated, not fall below 95% in general work areas, may be 90% in small general work areas far from the substation, and should not fall below 90% for emergency lighting and SELV supply (GB/T 50034-2024 7.1.3); for long runs or undersized conductors recalculate drop using cable-sizing.
6. **Switching and control**: lighting in corridors, stairwells, lobbies and other public areas should be controlled in zones/groups by usage and daylight conditions (GB/T 50034-2024 7.3.1); intelligent lighting control systems should provide data acquisition, multiple control modes, and communication protocol adaptation (GB/T 50034-2024 7.3.8); when supplied by safety extra-low voltage (SELV), use a safety isolating transformer with ungrounded secondary (GB/T 50034-2024 7.2.2 item 7); exposed conductive parts of Class I luminaires must be reliably earthed (GB/T 50034-2024 7.2.2 item 6).
7. **Lighting distribution board**: distribute single-phase circuits evenly across three phases; install RCDs according to earthing system and code requirements (damp residential lighting circuits per residential electrical code; engineering subject to design documents); **emergency lighting circuits must never have RCDs or sockets** (see Scenario 3, GB 51309-2018 3.3.2).

### Scenario 3: Fire emergency lighting and exit signs (mainly GB 51309-2018, item by item)

1. **Set system type and luminaire voltage first**: centralized-control systems are required where a fire control room exists (GB 51309-2018 3.1.2); luminaires at 8m above floor or less must be Type A, floor exit signs must be centralized-supply Type A, self-contained Type B is permitted in residential corridors/stairwells without a fire control room (GB 51309-2018 3.2.1); exit signs must be maintained-type, and photoluminescent signs may not replace exit sign luminaires (GB 51309-2018 3.2.1).
2. **Match the evacuation illuminance tier** (GB 51309-2018 3.2.5 Table 3.2.5, minimum horizontal floor illuminance):
   - **≥10.0lx**: refuge rooms in ward buildings or surgery departments; elderly care facilities; stairwells, vestibules/shared vestibules, and refuge corridors in crowded places, elderly care facilities, ward buildings or surgery departments; locations storing escape assistance devices; rooftop helipads;
   - **≥5.0lx**: open/enclosed/smoke-proof stairwells and vestibules and outdoor stairs other than the above; fire-elevator vestibules or shared vestibules; other refuge corridors; dormitories of boarding kindergartens and primary schools, hospital operating rooms and intensive care units, and other areas requiring assistance to evacuate;
   - **≥3.0lx**: refuge floors/rooms other than ward buildings/surgery departments; auditoriums, exhibition halls, cinemas, multi-purpose halls, retail/restaurant/broadcast halls over 200m², office lobbies/meeting rooms over 400m² and other crowded places; production areas in crowded factories; shops along both sides of indoor pedestrian streets; underground or semi-underground public activity spaces over 100m²;
   - **≥1.0lx**: other evacuation corridors/passages; indoor pedestrian streets; both sides and pedestrian passages of urban traffic tunnels; hotel guest rooms; above or above-side of escalators; outside and near safety exits and both ends of links; routes to rooftop helipads; distribution rooms, fire control rooms, fire pump rooms, standby generator rooms and other areas still requiring personnel on duty during a fire.
3. **Match battery duration** (GB 51309-2018 3.2.4): civil buildings taller than 100m ≥1.5h; medical buildings, elderly care facilities, public buildings over 100000m² total area, underground/semi-underground buildings over 20000m² ≥1.0h; other buildings ≥0.5h; Class I/II urban traffic tunnels ≥1.5h (connected station buildings 2.0h), Class III/IV ≥1.0h (station buildings 1.5h).
4. **Match response time** (GB 51309-2018 3.2.3): emergency lighting activation response time in high-hazard areas ≤0.25s; elsewhere ≤5s; where two or more evacuation sign schemes exist, sign light switch-on/off time ≤5s.
5. **Match distribution circuit and equipment limits** (GB 51309-2018 3.3): any distribution circuit serves no more than 60 luminaires (3.3.5); total rated power of connected luminaires ≤80% of circuit rated power, Type A circuit rated current ≤6A, Type B ≤10A (3.3.6); Type A emergency lighting distribution box ≤8 output circuits, Type B ≤12 (3.3.7); for vertical supply via shaft, each output circuit should serve no more than 8 floors in public buildings and 18 floors in residential buildings (3.3.7); central power supply rated output ≤5kW, ≤1kW if installed in a cable shaft, ≤8 output circuits (3.3.8); any single emergency lighting controller directly controls ≤3200 luminaires (3.4.2); no RCD in input or output circuits, and output circuits must not feed switches, sockets, or other loads outside the system (3.3.2). Circuits are divided by fire compartment and floor; refuge corridors, enclosed/smoke-proof stairwells, outdoor evacuation stairs, refuge floors, and manned areas (distribution room, fire control room, fire pump room, standby generator room) have separate circuits (3.3.3, 3.3.4).
6. **Match sign position and spacing** (GB 51309-2018 3.2.8, 3.2.9, 3.2.10): exit signs above safety exits/evacuation doors; in enclosed corridors and stairs, directional signs on walls/columns on both sides below 1m from floor, spacing ≤20m when sign face is perpendicular to evacuation direction and ≤10m when parallel; in open spaces, extra-large/large ≤30m perpendicular and ≤15m parallel, medium/small ≤20m perpendicular and ≤10m parallel; visually continuous floor directional signs centred in the corridor at ≤3m spacing; floor identification sign on every floor of the stairwell.
7. **Match installation and workmanship** (GB 51309-2018 4.3.18, 4.5): system wiring insulation resistance to earth measured with a 500V megohmmeter ≥20MΩ per circuit; when indoor height of an exit sign is ≤3.5m, bottom edge ≤200mm from door frame; above 3.5m, bottom edge preferably 3m~6m above floor; wall-mounted directional sign bottom edge <1m above floor, overhead in corridor with indoor height ≤3.5m bottom edge preferably 2.2m~2.5m; floor identification sign bottom edge preferably 2.2m~2.5m; floor sign surface ≤3mm above floor; sign size by indoor height: >4.5m extra-large or large, 3.5~4.5m large or medium, <3.5m medium or small (GB 51309-2018 3.2.1); where indoor height >3.5m, extra-large/large/medium signs should be suspended (GB 51309-2018 4.5.3).
8. **Standby lighting and safety lighting**: standby lighting is required in fire control rooms, fire pump rooms, standby generator rooms, distribution rooms, smoke-control/exhaust rooms, and other fire equipment rooms that must remain operational during a fire, with minimum illuminance on the working plane not below normal lighting illuminance (GB 51309-2018 3.8.2 / GB 55037-2022 10.1.11); elsewhere standby illuminance, unless otherwise specified, ≥10% of the general lighting criterion for that occupancy; safety lighting ≥10% of the general lighting criterion and ≥15lx; average horizontal safety lighting illuminance in large event venues and spectator areas ≥20lx (GB 55016-2021 3.3.11, 3.3.12).

### Scenario 4: Illuminance and lighting quality measurement (acceptance self-check)

1. **Measurement conditions**: after luminaires stabilize, at night or with daylight blocked; record supply voltage (correct results if voltage deviation is large), ambient temperature, and luminaire cleanliness (GB/T 5700-2023 6.4.2).
2. **Grid points** (GB/T 5700-2023 6.1.1): divide the area into a rectangular grid (preferably square) and measure at grid centres; spacing per Table 1 by area size (≤2.5m → 0.5m, >2.5~6m → 1.0m, >6~15m → 2.0m); general lighting on the 0.75m horizontal plane, corridors/stairs on the floor; daylighting and illuminance measurement items per GB 55016-2021 3.5.3.
3. **Calculation**: average illuminance = arithmetic mean of measurement points; uniformity = Emin/Eav or Emin/Emax (GB/T 5700-2023 6.1.9, 6.1.10); criteria per GB 55016-2021 3.3.3 (≥0.6 for continuous prolonged visual tasks, ≥0.8 classroom writing board, ≥0.7 operating room).
4. **Measured LPD**: LPD = ΣPi / S, where Pi is input power of the i-th luminaire and S is measured area (GB/T 5700-2023 6.7); compare with current values in GB 55015-2021 Table 3.3.7.
5. **Colour temperature, rendering, glare and flicker**: measure CCT and CRI with a spectroradiometer as arithmetic mean (GB/T 5700-2023 6.4.1), monitoring supply voltage and correcting if deviation is large (6.4.2); UGR and flicker index require dedicated instruments or standard calculation methods (GB 55016-2021 3.3.4, 3.3.7); the illuminance meter remains the most common on-site tool.
6. **Emergency lighting acceptance self-check**: press the test button or cut mains supply and check switchover to emergency state within 5s (GB 51309-2018 3.2.3 and fire-facility acceptance check point "emergency lighting switchover time ≤5s"); 30min after cutting mains, measure illuminance against Table 3.2.5 (fire-facility inspection rules: quarterly sampling ≥25% of actual installed count, 100% coverage annually, **local inspection rules, subject to local requirements**); indicator lamp normal (mains green, fault yellow, charging red, fire-facility acceptance check point).

### Scenario 5: Lighting fault diagnosis (flicker, stroboscopic effect, tripping, dim lamps, emergency lights not switching)

Follow "outside-in, circuit before luminaire": supply → distribution board and circuit → switch → wiring and joints → luminaire and driver.

1. **Whole area dark**: check whether that circuit breaker tripped / lost a phase, time switch or occupancy sensor operated, or centralized controller cut the zone (corridor/stairwell sound/light control and time-delay switch failure are common); for three-phase circuits check phase loss.
2. **Single circuit trips immediately on closing** (de-energize before checking):
   - Open the circuit, disconnect all luminaires, and megger the wiring insulation (common empirical criterion for general lighting wiring ≥0.5MΩ, **subject to local acceptance standards and design documents**; emergency lighting system wiring ≥20MΩ per GB 51309-2018 4.3.18);
   - Close / connect section by section to find the faulty segment; focus on loose luminaire terminals, moisture ingress, and driver breakdown;
   - Many LEDs with driver capacitor charging inrush summing to trip on closing: split into groups or verify starting current (**empirical / subject to manufacturer data**);
   - Nuisance RCD trip: check dampness and shared socket connection (GB/T 50034-2024 7.2.2 item 3 says sockets should not share a circuit with lighting); an RCD on an emergency lighting circuit itself violates GB 51309-2018 3.3.2 and must be corrected.
3. **Single lamp dark or intermittent**: aged source, failed LED driver (most common), poor lamp-holder/terminal contact, ballast/starter fault (discharge lamp); de-energize and verify no voltage before replacement; discharge the removed LED driver first (**empirical**).
4. **Flicker / stroboscopic effect**:
   - Glow or flicker after switch-off: small leakage current from a single-live-wire electronic switch or indicator switch repeatedly charging the LED driver capacitor — replace with a plain mechanical switch or neutral-and-live smart switch, and if necessary add a bleed resistor/anti-flicker device across the luminaire (**empirical practice, subject to manufacturer instructions**);
   - Dimming cases: dimmer incompatible with LED driver (phase-cut dimming, 0-10V, DALI mixed) — pair per manufacturer compatibility list;
   - Stroboscopic criteria: flicker index Pst^LM ≤1, SVM ≤1.3 in long-term work areas, children/youth areas per GB 55016-2021 (GB 55016-2021 3.3.7; GB/T 50034-2024 4.4.2) — the 2013 edition's "high-frequency electronic ballast / tapping different phase sequences" clause was removed in the 2024 edition;
   - Low-frequency flicker from poor-quality LED drivers: replace with a high-quality constant-current driver.
5. **Dim lamps at the far end**: first measure terminal voltage at the last luminaire; below 95% of rated (general work areas, GB/T 50034-2024 7.1.3) means excessive drop — check undersized cable, overly long circuit, and oxidized/hot joints; for three-phase circuits check load balance (max phase ≤115% of average, min ≥85%, GB/T 50034-2024 7.2.2); mixing old and new lamps of the same batch also looks dim — replace sources as a whole batch (**empirical**).
6. **Emergency lights not switching / dark / permanently on**:
   - No switchover: check mains input loss and miswiring/open circuit in the fire-alarm interface/forced-on signal line; for centralized-control systems check luminaire addressing and communication lines, controller status and fault log;
   - Dark or insufficient duration in emergency: check battery voltage and capacity (at end of rated service life, remaining capacity must still meet GB 51309-2018 3.2.4 duration); for centralized-supply systems check output and battery bank;
   - Permanently on: forced-on/emergency control line miswired so the luminaire reads an emergency state, or controller left in manual emergency / fire-alarm interlock state not reset;
   - Indicator lamp: mains green, fault yellow, charging red; yellow fault lamp → check battery or light source (fire-facility acceptance check point);
   - System maintenance: keep continuous normal operation, do not interrupt at will; perform daily inspection, monthly/quarterly/annual checks per GB 51309-2018 Chapter 7 and Appendix F (monthly battery-supply emergency duration check on every luminaire; at least quarterly automatic emergency-start check under fire conditions per fire compartment, **subject to Chapter 7 of the standard and local fire requirements**).
7. **Safety red line**: open the breaker and verify no voltage before changing lamps/drivers or opening emergency luminaires; file/obtain approval before maintaining emergency lighting and exit sign systems; never de-energize, disable, or remove them without authorization; work at height follows high-altitude work procedures.

## Key criteria

| Item | Criterion | Basis |
|---|---|---|
| General / executive office illuminance | 300lx / 500lx (0.75m horizontal plane) | GB/T 50034-2024 Table 5.3.2 |
| General corridor / public garage illuminance | 50lx (floor); garage parking space 30lx | GB/T 50034-2024 Table 5.5.1 |
| Rough / general / precision machining illuminance | 200lx / 300lx / 500lx (0.75m horizontal plane) | GB/T 50034-2024 Table 5.4.1 |
| Warehouse bulk / general / semi-finished / fine goods illuminance | 50lx / 100lx / 150lx / 200lx (1.0m horizontal plane) | GB/T 50034-2024 Table 5.5.1 |
| Design illuminance deviation | +20% allowed, no negative deviation | GB/T 50034-2024 4.1.5 |
| LPD limits | General office 300lx ≤8.0 W/m² (target 6.5); executive office 500lx ≤13.5 W/m² (target 9.5); general corridor 50lx ≤2.0 W/m² (target 1.5); machining 200/300/500lx ≤6.5/10.0/15.0 W/m² (targets 5.0/8.0/11.5) | GB 55015-2021 Tables 3.3.7-3, -11, -12; GB/T 50034-2024 Tables 6.3.5, 6.3.14, 6.3.15 |
| Illuminance uniformity | Prolonged visual tasks ≥0.6; classroom writing board ≥0.8; operating room ≥0.7 | GB 55016-2021 3.3.3 |
| Unified glare rating UGR / colour rendering | UGR ≤19 for prolonged visual tasks; Ra ≥80, R9 ≥0; Ra ≥90 for critical colour discrimination | GB 55016-2021 3.3.4, 3.3.5, 3.3.8 |
| Flicker and stroboscopic effect | Pst^LM ≤1; SVM ≤1.0 for prolonged learning activities of children/youth | GB 55016-2021 3.3.7 |
| Electric shock protection / surface temperature | Class 0 luminaires prohibited; accessible surface >70℃ requires isolation | GB 55016-2021 3.1.4, 3.1.5 |
| Single-phase lighting branch circuit | Current ≤16A; connected light sources or LED luminaires ≤25 | GB/T 50034-2024 7.2.2 |
| Three-phase mains phase-load balance | Max phase ≤115% of average, min phase ≥85% | GB/T 50034-2024 7.2.2 |
| Lighting branch wiring | Copper insulated cable, indoor cross-section ≥1.5mm² (outdoor 2.5mm²) | GB/T 50034-2024 7.2.7 |
| Luminaire terminal voltage | ≤105% rated; ≥95% in general work areas; 90% allowed in small general areas; ≥90% for emergency lighting and SELV | GB/T 50034-2024 7.1.3 |
| Power factor | Reactive compensation where utility requirements are not met (source/driver efficacy per energy-efficiency standard) | GB 55015-2021 3.3.2; GB/T 50034-2024 6.2.1 |
| Stroboscopic limits | Pst^LM ≤1; SVM ≤1.3 in long-term work areas; children/youth areas per GB 55016-2021 | GB 55016-2021 3.3.7; GB/T 50034-2024 4.4.1, 4.4.2 |
| Minimum horizontal floor illuminance for evacuation lighting | Four tiers 10.0 / 5.0 / 3.0 / 1.0lx by occupancy, per Table 3.2.5 | GB 51309-2018 3.2.5 |
| Emergency battery duration | Civil buildings >100m ≥1.5h; medical/elderly/large public/large underground ≥1.0h; others ≥0.5h | GB 51309-2018 3.2.4 |
| Emergency activation response time | High-hazard areas ≤0.25s; other areas ≤5s; multi-scheme signs ≤5s | GB 51309-2018 3.2.3 |
| Emergency luminaire voltage | At or below 8m above floor choose Type A (≤DC36V); floor signs centralized-supply Type A; residential corridors/stairwells without fire control room may use self-contained Type B | GB 51309-2018 3.2.1, 2.0.3 |
| Emergency sign size | Indoor height >4.5m extra-large/large; 3.5~4.5m large/medium; <3.5m medium/small; CCT ≥2700K; IP67 (outdoor/floor), IP65 (tunnel/damp), IP34 (Type B luminaires) | GB 51309-2018 3.2.1 |
| Emergency lighting distribution circuit | Luminaires ≤60; total power ≤80% of circuit rating; Type A ≤6A, Type B ≤10A | GB 51309-2018 3.3.5, 3.3.6 |
| Emergency distribution box / central power supply | Type A box ≤8 outputs, Type B ≤12; shaft supply public buildings ≤8 floors, residential ≤18 floors; central supply ≤5kW (in shaft ≤1kW), ≤8 outputs | GB 51309-2018 3.3.7, 3.3.8 |
| Emergency lighting controller | Any single controller directly controls ≤3200 luminaires | GB 51309-2018 3.4.2 |
| Emergency circuit protection | No RCD in input or output circuits; output circuits strictly prohibited from feeding external switches, sockets, and loads | GB 51309-2018 3.3.2 |
| System wiring insulation | Circuit conductor-to-earth insulation resistance ≥20MΩ measured with 500V megohmmeter | GB 51309-2018 4.3.18 |
| Directional sign spacing | Enclosed corridor/stair: perpendicular ≤20m, parallel ≤10m; open space extra-large/large perpendicular ≤30m, parallel ≤15m, medium/small ≤20m/≤10m; continuous floor ≤3m | GB 51309-2018 3.2.9 |
| Sign mounting height | Exit sign with indoor height ≤3.5m: bottom edge ≤200mm from door frame; >3.5m: 3~6m above floor; directional sign wall bottom <1m, overhead 2.2~2.5m; floor identification 2.2~2.5m; floor sign surface ≤3mm above floor | GB 51309-2018 4.5.10~4.5.12 |
| Standby / safety lighting illuminance | Standby ≥ normal lighting illuminance (fire equipment rooms) or ≥10% of general lighting criterion elsewhere; safety ≥10% of general criterion and ≥15lx; large venue spectator areas ≥20lx | GB 51309-2018 3.8 / GB 55016-2021 3.3.11, 3.3.12 |
| Illuminance measurement method | Rectangular grid centre points, spacing per Table 1 (≤2.5m→0.5m, 2.5~6m→1.0m, 6~15m→2.0m); uniformity Emin/Eav or Emin/Emax | GB/T 5700-2023 6.1.1 Table 1, 6.1.10 |
| Lighting wiring insulation (general empirical) | General lighting wiring ≥0.5MΩ (subject to local acceptance standards and design documents) | Empirical / general acceptance criterion (subject to local requirements) |
| Inspection cycle | Emergency lighting system per GB 51309-2018 Chapter 7 and Appendix F: daily inspection, monthly battery-duration check per luminaire, quarterly automatic emergency-start check per fire compartment, annual check | GB 51309-2018 Chapter 7, Appendix F |

## Output format

- **Problem classification** in one sentence (illuminance/LPD non-compliance / circuit over limit / emergency lighting non-compliance / wrong measurement method / fault diagnosis)
- **Criteria**: passing value and standard/clause number (label empirical values as such)
- **Calculation steps** (when sizing/circuits): formula, substituted numbers, result, and source of each value
- **Operational steps** (numbered, marked "de-energized OK / instrument required / qualified agency required")
- **Prioritized checks** (ranked by field frequency (empirical))
- **Do not do** (common mistakes such as putting an RCD on an emergency lighting circuit or feeding sockets from it (GB 51309-2018 3.3.2), installing a Class 0 luminaire at a touchable location (GB 55016-2021 3.1.5), changing lamps live)
- **Closing safety reminder** (open breaker and verify no voltage, work at height, fire-facility filing, licensed boundaries)

## References

- `references/safety.md` — shared safety red lines + supplementary lighting/emergency lighting rules (switching off ≠ de-energizing, working at height to change lamps, SELV portable-lamp voltage, fire facilities must not be disabled without authorization; mandatory reading)
- `references/lighting-criteria.md` — criteria quick reference: illuminance table, LPD limits, lighting quality requirements, distribution limits, full emergency lighting tables (illuminance/duration/response/luminaires/distribution/installation/maintenance), illuminance measurement and acceptance
- Public standard sources: GB/T 50034-2024《建筑照明设计标准》Chapters 4, 5, 6, 7; GB 55015-2021《建筑节能与可再生能源利用通用规范》Table 3.3.7 (current LPD values); GB 51309-2018《消防应急照明和疏散指示系统技术标准》Chapters 2, 3, 4, 7 and Appendix F; GB 55016-2021《建筑环境通用规范》3.1, 3.3, 3.5; GB 55037-2022《建筑防火通用规范》10.1; GB/T 5700-2023《照明测量方法》6.1, 6.4, 6.7; GB 17945-2024《消防应急照明和疏散指示系统》; GB 26860-2011《电力安全工作规程》
- `scripts/lighting_calc.py` — luminaire count, LPD, and circuit-limit calculator (`--selftest` self-check)
