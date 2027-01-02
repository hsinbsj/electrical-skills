# 数值判据出处审计

> 生成命令：`python3 scripts/audit_claims.py --out docs/claims-audit.md`；弱出处基线（棘轮）与口径见 README「校验」节。

| 文件 | 条数 | 行内强出处 | 段落强出处 | 弱出处 | 仅文件级 | 无出处 | 已声明未核实/为准 |
|---|---:|---:|---:|---:|---:|---:|---:|
| skills/cable-sizing/SKILL.md | 35 | 13 | 15 | 5 | 0 | 0 | 2 |
| skills/cable-sizing/i18n/SKILL.en.md | 34 | 12 | 15 | 1 | 0 | 0 | 6 |
| skills/cable-sizing/references/cable-sizing.md | 58 | 15 | 34 | 4 | 0 | 0 | 5 |
| skills/cable-sizing/references/safety.md（12 份内容相同，按 1 份计） | 12 | 8 | 0 | 2 | 0 | 0 | 2 |
| skills/contactor-wiring/SKILL.md | 10 | 5 | 0 | 3 | 0 | 0 | 2 |
| skills/contactor-wiring/i18n/SKILL.en.md | 11 | 5 | 0 | 3 | 0 | 0 | 3 |
| skills/contactor-wiring/references/low-voltage-apparatus.md | 15 | 6 | 0 | 7 | 0 | 0 | 2 |
| skills/factory-equipment/SKILL.md | 9 | 8 | 0 | 0 | 0 | 0 | 1 |
| skills/factory-equipment/i18n/SKILL.en.md | 9 | 8 | 0 | 0 | 0 | 0 | 1 |
| skills/factory-equipment/references/factory-equipment.md | 7 | 6 | 0 | 0 | 0 | 0 | 1 |
| skills/lighting-emergency/SKILL.md | 86 | 79 | 4 | 2 | 0 | 0 | 1 |
| skills/lighting-emergency/i18n/SKILL.en.md | 85 | 76 | 4 | 2 | 0 | 0 | 3 |
| skills/lighting-emergency/references/lighting-criteria.md | 233 | 177 | 53 | 2 | 0 | 0 | 1 |
| skills/lightning-grounding/SKILL.md | 66 | 54 | 6 | 6 | 0 | 0 | 0 |
| skills/lightning-grounding/i18n/SKILL.en.md | 65 | 53 | 6 | 6 | 0 | 0 | 0 |
| skills/lightning-grounding/references/grounding-criteria.md | 99 | 51 | 44 | 3 | 0 | 0 | 1 |
| skills/maintenance-plan/SKILL.md | 12 | 3 | 0 | 4 | 0 | 0 | 5 |
| skills/maintenance-plan/i18n/SKILL.en.md | 12 | 3 | 0 | 5 | 0 | 0 | 4 |
| skills/maintenance-plan/references/maintenance-plan.md | 8 | 0 | 0 | 4 | 0 | 0 | 4 |
| skills/motor-control/SKILL.md | 13 | 4 | 0 | 5 | 0 | 0 | 4 |
| skills/motor-control/i18n/SKILL.en.md | 13 | 4 | 0 | 3 | 0 | 0 | 6 |
| skills/motor-control/references/motor-control.md | 13 | 4 | 0 | 6 | 0 | 0 | 3 |
| skills/plc-vfd-troubleshooting/SKILL.md | 9 | 4 | 0 | 5 | 0 | 0 | 0 |
| skills/plc-vfd-troubleshooting/i18n/SKILL.en.md | 10 | 3 | 0 | 3 | 0 | 0 | 4 |
| skills/plc-vfd-troubleshooting/references/plc-vfd.md | 10 | 4 | 0 | 4 | 0 | 0 | 2 |
| skills/power-calculation/SKILL.md | 24 | 16 | 0 | 4 | 0 | 0 | 4 |
| skills/power-calculation/i18n/SKILL.en.md | 24 | 15 | 0 | 4 | 0 | 0 | 5 |
| skills/power-calculation/references/power-distribution.md | 36 | 18 | 12 | 3 | 0 | 0 | 3 |
| skills/production-lines/SKILL.md | 4 | 2 | 0 | 0 | 0 | 0 | 2 |
| skills/production-lines/i18n/SKILL.en.md | 4 | 2 | 0 | 0 | 0 | 0 | 2 |
| skills/production-lines/references/production-lines.md | 4 | 0 | 0 | 1 | 0 | 0 | 3 |
| skills/servo-motion-troubleshooting/SKILL.md | 20 | 2 | 0 | 8 | 0 | 0 | 10 |
| skills/servo-motion-troubleshooting/i18n/SKILL.en.md | 18 | 2 | 0 | 6 | 0 | 0 | 10 |
| skills/servo-motion-troubleshooting/references/servo-alarm-codes.md | 18 | 0 | 0 | 18 | 0 | 0 | 0 |
| skills/vfd-fault-codes/SKILL.md | 15 | 5 | 0 | 8 | 0 | 0 | 2 |
| skills/vfd-fault-codes/i18n/SKILL.en.md | 9 | 2 | 0 | 5 | 0 | 0 | 2 |
| skills/vfd-fault-codes/references/vfd-fault-codes.md | 148 | 4 | 5 | 133 | 0 | 0 | 6 |
| **合计** | **1221** | **673** | **198** | **238** | **0** | **0** | **112** |

口径：强出处（行内 673 + 段落 198）= 871 条（71%）；弱出处 238 条（仅有「手册/规范/标准」等泛称，无标准号/表号/条款；中英 SKILL 平行译本按技能去重，逐文件合计 275 条）；仅文件级 0 条；完全无出处 0 条；已声明未核实/以手册为准/经验值 112 条。

## 弱出处/仅文件级/无出处条目

- `skills/cable-sizing/SKILL.md:16` [weak] 1. **三原则必须同时满足**：载流量 ≥ 计算电流（含打折系数）→ 电压降 ≤5%（常用控制值，照明/长距离按规范收紧）→ 机械强度足够。
- `skills/cable-sizing/SKILL.md:60` [weak] （完整 13 档见表 `references/cable-sizing.md`，本表与其 Y2 系列 4 极样本值一致；估算口诀：380V 电机 1kW≈2A 仅为粗估）
- `skills/cable-sizing/SKILL.md:105` [weak] - 电缆用量 = 路径长度 × 1.1 + 两端预留 1-2m；报装容量取计算值 1.15-1.25 倍（均为方案阶段经验估算，非规范或定额规定）。
- `skills/cable-sizing/SKILL.md:109` [weak] - 三原则：载流量（打折后）≥ 计算电流；ΔU ≤5%（照明/长距离按设计规范收紧）；机械强度。
- `skills/cable-sizing/SKILL.md:124` [weak] - `references/cable-sizing.md` — 13 档载流量表、电机配比表、施工规范、预算模板详细版
- `skills/cable-sizing/i18n/SKILL.en.md:62` [weak] (Full 13-step table in `references/cable-sizing.md`, consistent with the Y2-series 4-pole catalog values; rough rule of thumb: 380V motor 1kW≈2A is only a coarse estimate)
- `skills/cable-sizing/references/cable-sizing.md:7` [weak] 选型须同时满足：**载流量（含修正系数）≥ 计算电流**、**电压降 ≤5%**（常用设计控制值；照明等电压敏感回路及长距离线路按设计规范收紧）、**机械强度足够**。
- `skills/cable-sizing/references/cable-sizing.md:95` [weak] - 强弱电桥架分开，间距 ≥300mm；与热力管道保持距离；
- `skills/cable-sizing/references/cable-sizing.md:96` [weak] - 穿线管热镀锌，壁厚满足工程要求；管内导线总截面不超过管内截面 40%；
- `skills/cable-sizing/references/cable-sizing.md:138` [weak] - 报装容量略大于计算容量（约 1.15-1.25 倍，经验），避免后期增容。
- `skills/cable-sizing/references/safety.md:19` [weak] 2. **放电**：涉及电容器、长电缆（有电容储能）、变频器直流母线——停电后按**厂商规定的等待时间**放电（各品牌/机型差异大，如丹佛斯 FC51 M1~M3 为 4 分钟、M4/M5 为 15 分钟），再结合面板放电指示灯，最后用万用表实测直流母线电压降至厂商规定的安全值（常见 <50V DC：安川 GA700 手册以母线 <50V DC 为充电指示灯熄灭判据，施耐德 Altivar FAQ 以 50V DC 作安全阈值；施耐德部分机型要求 <42V DC，以随机手册为准）才动手；只数分钟不实测不可靠。
- `skills/cable-sizing/references/safety.md:35` [weak] - 测 IGBT 模块、整流桥前必须确认母线已放电（母线端子电压 <50V DC，安川 GA700 手册判据；部分厂商要求 <42V DC，以随机手册为准）。
- `skills/contactor-wiring/SKILL.md:65` [weak] - **速度继电器（反接制动）**：正转触点/反转触点；转速降到复位转速（JY1 样本约 100r/min，动作约 120~150r/min）时触点断开自动切除反接。触点不闭合或不断开都危险，立即检修。
- `skills/contactor-wiring/SKILL.md:69` [weak] - 主触点容量按**使用类别**选：AC-3（鼠笼电机运行中分断）额定电流 ≥ 电机额定电流（看样本的 AC-3 值，不是 AC-1/Ith 值）；频繁点动/正反转属 AC-4，按 AC-3 额定 ×0.4~0.6 降容。
- `skills/contactor-wiring/SKILL.md:71` [weak] - 电气寿命随使用类别差很多：AC-3 通常几十万至上百万次（小容量更高），AC-4（点动/正反转/反接制动）只有 AC-3 的 1/5~1/10，常仅几万次；频繁启停设备按实际动作次数查样本寿命曲线核算，或每 3-5 年预防性更换。
- `skills/contactor-wiring/i18n/SKILL.en.md:71` [weak] - Select main contact capacity by **utilization category**: AC-3 (squirrel-cage motor breaking while running) rated current ≥ motor rated current (use the AC-3 value from the catalog, not AC-1/Ith); frequent jogging/reversing is AC-4, derate to AC-3 rating ×0.4~0.6.
- `skills/contactor-wiring/i18n/SKILL.en.md:72` [weak] - Measure main contact voltage drop every quarter: **>50mV class (industry experience value, varies with capacity; subject to the manufacturer's maintenance manual) requires cleaning or replacement**.
- `skills/contactor-wiring/i18n/SKILL.en.md:73` [weak] - Electrical life varies greatly by utilization category: AC-3 typically several hundred thousand to over one million operations (higher for small capacities), AC-4 (jogging/reversing/plugging) only 1/5~1/10 of AC-3 and often just tens of thousands; for frequent start/stop equipment check the catalog life curve against actual operations, or replace preventively every 3-5 years.
- `skills/contactor-wiring/references/low-voltage-apparatus.md:31` [weak] - 电气寿命：AC-3 通常几十万至百万次以上（小容量更高），AC-4 仅约 AC-3 的 1/5~1/10（几万次量级）；频繁启停设备按动作次数查样本寿命曲线核算，或每 3-5 年预防性更换。
- `skills/contactor-wiring/references/low-voltage-apparatus.md:32` [weak] - 可定期测量主触点压降：显著升高（如 >50mV 级别，随容量而异）时清洁或更换，具体阈值参考厂商手册。
- `skills/contactor-wiring/references/low-voltage-apparatus.md:48` [weak] - 接线：主回路串于接触器出线侧（T1/T2/T3 → 热继电器 → 电机），常闭触点 95-96 串入控制回路；95-96 常闭、97-98 常开是 IEC/GB 体系与主流厂商样本（施耐德 LRD、西门子 3RU、正泰 NR2）的通用编号。
- `skills/contactor-wiring/references/low-voltage-apparatus.md:50` [weak] - **星三角启动**：热继装在三角形回路（与绕组串联）整定 0.58×In（In/√3）；装在电源进线侧整定 1.0×In（西门子 3UA/3RU FAQ、施耐德供配电手册）。
- `skills/contactor-wiring/references/low-voltage-apparatus.md:64` [weak] - 应用：反接制动中，转速降至复位转速时触点断开，自动切除反向电源，防止电机反向启动。常用 JY1 型样本与教材值：转速约 120~150 r/min 动作、100 r/min 以下复位（以随机样本与整定为准）。
- `skills/contactor-wiring/references/low-voltage-apparatus.md:78` [weak] 3. 控制线常用 0.75-1.5mm² 多股软线，铜端子压接。
- `skills/contactor-wiring/references/low-voltage-apparatus.md:79` [weak] 4. 强弱电分开走线，间距保持足够（工程常规 ≥300mm），避免变频器输出线与控制线长距离平行。
- `skills/lighting-emergency/SKILL.md:64` [weak] 3. **算灯数**：利用系数法，维持平均照度 Eav = N·Φ·U·K / S（N 灯具数量、Φ 单灯光通量、U 利用系数、K 维护系数、S 面积），反算 N = E·S / (Φ·U·K)；U 取灯具厂家配光资料中的利用系数，K 按房间污染程度取（洁净场所可近 0.8、一般工业场所更低，**经验值 / 以设计手册为准**）。没有厂家配光资料时可用单位容量法粗估，但只能用于方案阶段，**经验做法**。
- `skills/lighting-emergency/SKILL.md:161` [weak] | 照明线路绝缘（通用经验） | 一般照明线路 ≥0.5MΩ（以当地验收标准和设计文件为准） | 经验 / 验收规范通用判据（以当地要求为准） |
- `skills/lighting-emergency/i18n/SKILL.en.md:28` [weak] - Building daylighting design, window-to-floor ratio, curtain-wall reflected-light analysis — per the daylighting chapter of GB 55016-2021 and lighting design drawings
- `skills/lighting-emergency/i18n/SKILL.en.md:66` [weak] 3. **Calculate luminaire count**: utilization-factor method, maintained average illuminance Eav = N·Φ·U·K / S (N = number of luminaires, Φ = lumens per luminaire, U = utilization factor, K = maintenance factor, S = area), giving N = E·S / (Φ·U·K); take U from the manufacturer's photometric data and K by room pollution level (near 0.8 in clean areas, lower in general industry, **empirical / subject to the design manual**). The watt-per-square-metre method is only a rough proposal-stage estimate without manufacturer photometric data — **empirical practice**.
- `skills/lighting-emergency/references/lighting-criteria.md:109` [weak] - 照度标准值按 0.5、1、2、3、5、10、15、20、30、50、75、100、150、200、300、500、750、1000、1500、2000、3000、5000 lx 分级（4.1.1）。
- `skills/lighting-emergency/references/lighting-criteria.md:112` [weak] - **设计照度偏差**：设计照度计算值与照度标准值的允许偏差应为 **+20%**，不应有负偏差；标准照度值为维持照度，属最低值（4.1.5）。
- `skills/lightning-grounding/SKILL.md:12` [weak] 把「接地到底多少欧才算合格、怎么测才不被假读数骗、等电位要连哪些东西、SPD 装上为什么还烧设备」这几类现场高频问题，整理成有标准出处的判据与操作顺序。接地问题的特点是**判据简单、坑在测量和连接细节**：同一个接地网，雨后测 3Ω、干旱天测 9Ω；同一排 SPD，接线长了 1m 就可能完全失效。本技能按「先测准 → 再判合格 → 不合格怎么降 → 等电位与 SPD 的隐蔽坑」组织。
- `skills/lightning-grounding/SKILL.md:65` [weak] - 测试线缠绕、与高压线平行 → 换向、放直（地方检测规范 4.3.2）；
- `skills/lightning-grounding/SKILL.md:108` [weak] 7. **劣化测量**（拆下模块离线测）：限压型 SPD 泄漏电流实测值不应超过厂家标称最大值，厂家未标定时一般不应大于 20µA；压敏电压 U1mA 与 Uc 的比值判据各检测规范写法不一（常见 1.5~1.86，视交流/直流、厂标与检测规范而定，以厂家规定和当地检测规范为准）。
- `skills/lightning-grounding/SKILL.md:130` [weak] - 变频器/伺服按手册做 PE 与屏蔽层 360° 搭接（屏蔽夹），不是拉一根「猪尾巴」线；
- `skills/lightning-grounding/SKILL.md:141` [weak] | 交流工作接地 / 保护接地 | 常见要求 ≤4Ω（以设计文件与当地要求为准） | 地方防雷检测规范 |
- `skills/lightning-grounding/SKILL.md:155` [weak] | SPD 劣化 | 指示窗动作即更换；泄漏电流 ≤ 厂标最大值（无标注一般 ≤20µA） | 地方检测规范（以厂家规定为准） |
- `skills/lightning-grounding/i18n/SKILL.en.md:14` [weak] Organize frequent field questions — "how many ohms is acceptable for grounding", "how to measure without being fooled by false readings", "what must be bonded for equipotential", "why does equipment still burn out with an SPD installed" — into criteria with standard sources and an operating sequence. Grounding problems feature **simple criteria but traps in measurement and connection details**: the same earth grid reads 3Ω after rain and 9Ω in a dry spell; the same SPD row can fail completely if its lead is 1m too long. This skill is organized as "measure accurately → judge compliance → how to reduce resistance if it fails → hidden traps in equipotential bonding and SPDs".
- `skills/lightning-grounding/i18n/SKILL.en.md:67` [weak] - Test leads coiled or running parallel to high-voltage lines → change direction and lay straight (local inspection code 4.3.2);
- `skills/lightning-grounding/i18n/SKILL.en.md:110` [weak] 7. **Degradation measurement** (remove module for offline test): measured leakage current of voltage-limiting SPD must not exceed manufacturer's declared maximum; where the manufacturer gives no value, generally ≤20µA; the ratio of varistor voltage U1mA to Uc is written differently across inspection codes (commonly 1.5~1.86, depending on AC/DC, manufacturer standard, and inspection code; subject to manufacturer specification and local inspection code).
- `skills/lightning-grounding/i18n/SKILL.en.md:132` [weak] - For VFD/servo, follow the manual for 360° shield bonding to PE (shield clamp), not a "pigtail" lead;
- `skills/lightning-grounding/i18n/SKILL.en.md:143` [weak] | AC functional / protective earthing | Common requirement ≤4Ω (subject to design documents and local requirements) | Local lightning-protection inspection codes |
- `skills/lightning-grounding/i18n/SKILL.en.md:157` [weak] | SPD degradation | Replace when indicator operates; leakage current ≤ manufacturer's declared maximum (generally ≤20µA if undeclared) | Local inspection codes (subject to manufacturer specification) |
- `skills/lightning-grounding/references/grounding-criteria.md:74` [weak] | 交流工作接地 / 交流保护接地 | ≤4Ω | 地方防雷检测规范 6.3.3 |
- `skills/lightning-grounding/references/grounding-criteria.md:76` [weak] | 变压器中性点接地 | 高压保护接地与中性点接地分开设置时 ≤4Ω；无法分开时 ≤1Ω | 变配电所设计规范体系（以设计文件为准） |
- `skills/lightning-grounding/references/grounding-criteria.md:111` [weak] | 同一接地网相邻设备连接线的直流过渡电阻 | 不应大于 0.2Ω | 行业检测规范 6.4.6 |
- `skills/maintenance-plan/SKILL.md:53` [weak] | 变频器 | 清灰（机身/风扇/风道） | 每年至少 1 次；粉尘大时按积尘缩短（ABB ACS880 / Danfoss FC 280 / 西门子 G120 手册） |
- `skills/maintenance-plan/SKILL.md:56` [weak] | 变频器 | 冷却风扇更换、电解电容更换 | 风扇 2~5 年（按厂家）；电解电容正常环境约 10 年，每年测容量、降至额定 80% 以下更换（三菱样本；FR-A800 Pr.258 老化显示 ≤85% 输出 Y90 预警） |
- `skills/maintenance-plan/SKILL.md:60` [weak] | 接触器/继电器 | 频繁启停场合预防性更换 | 无统一标准，经验 3~5 年；按动作次数对照样本电气寿命核算 |
- `skills/maintenance-plan/SKILL.md:125` [weak] - 变频器风扇 2~5 年换（按厂家）；电解电容每年测容量，容量降至额定 80% 以下更换（三菱样本；正常环境约 10 年，高温/粉尘更短；FR-A800 Pr.258 老化显示 ≤85% 输出 Y90 预警）。
- `skills/maintenance-plan/i18n/SKILL.en.md:55` [weak] | VFD | Dust cleaning (body/fan/air path) | At least once a year; shorten by dust buildup (ABB ACS880 / Danfoss FC 280 / Siemens G120 manuals) |
- `skills/maintenance-plan/i18n/SKILL.en.md:58` [weak] | VFD | Cooling-fan replacement, electrolytic-capacitor replacement | Fan 2~5 years (per manufacturer); electrolytic capacitor about 10 years in normal environment, measure capacitance annually and replace below 80% of rated (Mitsubishi catalog; FR-A800 Pr.258 ageing display outputs Y90 warning at ≤85%) |
- `skills/maintenance-plan/i18n/SKILL.en.md:62` [weak] | Contactor / relay | Preventive replacement in frequent start/stop duty | No uniform standard, empirical 3~5 years; verify against catalog electrical life by operation count |
- `skills/maintenance-plan/i18n/SKILL.en.md:126` [weak] - Contactor contact voltage drop >50mV class (industry experience value, varies with capacity; subject to the manufacturer's manual) → clean or replace; RCD test monthly.
- `skills/maintenance-plan/i18n/SKILL.en.md:127` [weak] - VFD fan replacement 2~5 years (per manufacturer); electrolytic capacitance measured annually, replace below 80% of rated (Mitsubishi catalog; about 10 years in normal environment, shorter in heat/dust; FR-A800 Pr.258 ageing display outputs Y90 warning at ≤85%).
- `skills/maintenance-plan/references/maintenance-plan.md:13` [weak] | 变频器 | 清灰（机身、风扇、风道） | 每年至少 1 次；粉尘大时按积尘缩短（ABB ACS880 维护表年度点检；Danfoss FC 280 手册：内部每年清洁、必要时更频繁，以滤网/柜内积尘为判断；西门子 G120 按污染程度定期清理） |
- `skills/maintenance-plan/references/maintenance-plan.md:16` [weak] | 变频器 | 冷却风扇更换、电解电容更换 | 风扇 2~5 年（按厂家）；电解电容每年测容量，降至额定 80% 以下更换（三菱样本更换基准；FR-A800 手册 Pr.258 老化显示 85% 以下输出 Y90 预警），正常环境寿命约 10 年（三菱样本），高温/粉尘环境更短 |
- `skills/maintenance-plan/references/maintenance-plan.md:20` [weak] | 接触器/继电器 | 频繁启停场合预防性更换 | 无统一标准，经验做法 3~5 年；按实际动作次数对照样本电气寿命核算（见 contactor-wiring/references/low-voltage-apparatus.md） |
- `skills/maintenance-plan/references/maintenance-plan.md:67` [weak] **用法**：每半年统计一次，按"现象/原因"归类。按帕累托法则（管理经验规律，非统计标准），少数几类故障通常占大部分停机时间（经验常为 70%~80%），这些就是优先整改点（做预防性更换、备件常备、改造散热或加装保护）。
- `skills/motor-control/SKILL.md:61` [weak] - **热继整定**：装在三角形回路（与绕组串联）按 **0.58×In**（In/√3）；装在电源进线侧按 **1.0×In**（西门子 3UA/3RU FAQ、施耐德供配电手册）。
- `skills/motor-control/SKILL.md:69` [weak] | 反接制动 | 对调两相 + 速度继电器 | 复位转速（JY1 样本约 100r/min）时触点断开，串限流电阻 | 触点不断开会反向启动（危险） |
- `skills/motor-control/SKILL.md:70` [weak] | 变频器制动 | 制动单元+电阻 | 按手册选型，20%-50% 额定功率量级 | 报直流过压——制动单元未投/电阻断路 |
- `skills/motor-control/SKILL.md:83` [weak] - 380V 三相异步电机：**1kW ≈ 2A**（经验估算；Y2 样本 7.5kW 15.6A、37kW 70.4A，以铭牌为准）。
- `skills/motor-control/SKILL.md:84` [weak] - 直接启动电流 4~8× 额定（Y2 样本 5.5~7.5×）；星三角启动电流/转矩降至 1/3。
- `skills/motor-control/i18n/SKILL.en.md:63` [weak] - **Thermal-relay setting**: 0.58×In when installed in the delta circuit (in series with the windings); 1.0×In when installed on the supply side (Siemens 3UA/3RU FAQ, Schneider power-distribution handbook).
- `skills/motor-control/i18n/SKILL.en.md:85` [weak] - 380V three-phase induction motor: **1kW ≈ 2A** (empirical estimate; Y2 catalog 7.5kW 15.6A, 37kW 70.4A; subject to nameplate).
- `skills/motor-control/i18n/SKILL.en.md:86` [weak] - Direct-on-line starting current 4~8 × rated (Y2 catalog 5.5~7.5 ×); star-delta starting current/torque reduced to 1/3.
- `skills/motor-control/references/motor-control.md:7` [weak] - 电流估算：**1kW ≈ 2A**（经验估算；Y2 系列 4 极 380V 样本：7.5kW 15.6A、37kW 70.4A，各厂略有差异，以铭牌为准）。
- `skills/motor-control/references/motor-control.md:8` [weak] - 直接启动（堵转）电流约为额定电流的 4~8 倍（Y2 样本堵转电流倍数 5.5~7.5，随容量与极数变化）；星三角启动电流与启动转矩均约为直接启动的 1/3（电机学结论，电工手册）。
- `skills/motor-control/references/motor-control.md:10` [weak] - 三相电流不平衡 ≤10%、空载电流约为额定值 20%~40%（小型电机可达 30%~50%，极数多、容量小偏高）——现场经验判据，非标准限值，以出厂试验单或同型号样本为准；不平衡超标先查缺相、绕组匝间短路与接线端子。
- `skills/motor-control/references/motor-control.md:67` [weak] - 装在三角形回路内（与绕组串联，位置 1/3）：整定 **0.58×In**（In/√3），星形起动与三角形运行均受保护（位置 3 在星形起动时无电流，相当于解除保护，用于起动困难场合）——依据：西门子 3UA/3RU 过载继电器 FAQ、施耐德电机起动器样本。
- `skills/motor-control/references/motor-control.md:68` [weak] - 装在电源进线侧（三角形回路外，位置 2）：整定 **1.0×In**；星形起动时动作时间被延长，不能提供完全保护（同上：西门子 3UA/3RU FAQ、施耐德样本）。
- `skills/motor-control/references/motor-control.md:92` [weak] - 速度继电器须在复位转速（JY1 样本约 100r/min，动作约 120~150r/min）时可靠断开，否则电机会反向启动。
- `skills/plc-vfd-troubleshooting/SKILL.md:17` [weak] 2. **先断电泄压**：变频器切断总电源后必须充分放电（面板指示灯全灭，实测直流母线 <50V，安川 GA700 手册判据），严禁带电触摸电路板与功率模块。
- `skills/plc-vfd-troubleshooting/SKILL.md:49` [weak] 2. **输入点（X/I）**：万用表测端子与 COM 间电压（漏型 NPN 导通时约 DC24V 或 0V，视机型，以 PLC 手册为准）；指示灯亮但程序无信号 → 查地址定义；灯不亮 → 查按钮/传感器/供电/公共端。
- `skills/plc-vfd-troubleshooting/SKILL.md:50` [weak] 3. **输出点（Y/Q）**：继电器输出测触点通断（电气寿命量级约 10 万次+，按厂家样本，带感性负载骤减，以随机手册为准）；晶体管输出测输出电压（短路极易击穿，**直流感性负载必须并续流二极管**）；输出灯亮设备不动 → 查外部回路（中间继电器、接触器线圈、保险、气路）。
- `skills/plc-vfd-troubleshooting/SKILL.md:59` [weak] 3. **查参数**：加减速时间过短（风机水泵大惯性加速经验上建议 ≥10s，非标准值）、V/F 曲线、额定电流、保护值被改乱；**调试前记录原始参数**。
- `skills/plc-vfd-troubleshooting/SKILL.md:78` [weak] - 变频器保养：清灰每年至少 1 次、粉尘大时按积尘缩短（ABB ACS880 维护表 / Danfoss FC 280 手册 / 西门子 G120）；风扇 2000h 查轴承、**2~5 年更换（按厂家）**（寿命常 1~4 万小时）；电解电容每年测容量，**容量降至额定 80% 以下更换**（三菱样本更换基准；FR-A800 手册 Pr.258 老化显示 85% 以下输出 Y90 预警；正常环境寿命约 10 年）；整机每年一次（断电吹灰后断开电机电缆，测输出对地绝缘，判据以手册为准）。
- `skills/plc-vfd-troubleshooting/i18n/SKILL.en.md:19` [weak] 2. **De-energize and discharge first**: after disconnecting VFD mains supply, allow full discharge (all panel indicators off, measured DC bus <50V, Yaskawa GA700 manual criterion); never touch circuit boards or power modules live.
- `skills/plc-vfd-troubleshooting/i18n/SKILL.en.md:52` [weak] 3. **Output points (Y/Q)**: relay output — check contact continuity (electrical life order of 100,000+ operations per manufacturer catalog, sharply reduced with inductive loads; subject to accompanying manual); transistor output — measure output voltage (short circuit easily breaks it down; **a freewheeling diode must be placed across DC inductive loads**); output lamp on but device does not move → check external circuit (intermediate relay, contactor coil, fuse, air path).
- `skills/plc-vfd-troubleshooting/i18n/SKILL.en.md:80` [weak] - VFD maintenance: dust cleaning at least annually, shorten by dust buildup (ABB ACS880 maintenance table / Danfoss FC 280 manual / Siemens G120); inspect fan bearings at 2000h, **replace every 2~5 years (per manufacturer)** (typical life 10,000~40,000h); measure electrolytic capacitance annually, **replace below 80% of rated** (Mitsubishi catalog replacement criterion; FR-A800 manual Pr.258 ageing display outputs Y90 warning below 85%; typical life about 10 years in normal environment); full-unit check annually (de-energized, blow dust, disconnect motor cable, measure output-to-earth insulation, criterion per manual).
- `skills/plc-vfd-troubleshooting/references/plc-vfd.md:49` [weak] 3. **查参数**：加减速时间是否过短（大惯性负载如风机水泵经验上常需 ≥10s，非标准值，按不报过流与惯量整定）、V/F 曲线、额定电流与保护值。**调试前先记录原始参数。**
- `skills/plc-vfd-troubleshooting/references/plc-vfd.md:66` [weak] - **断电泄压**：切断总电源后充分放电（面板指示全灭、实测直流母线 <50V；安川 GA700 手册以母线降至 50V DC 以下作为充电指示灯熄灭的判据），严禁带电拆机。
- `skills/plc-vfd-troubleshooting/references/plc-vfd.md:75` [weak] | 清灰（机身/风扇/风道/板卡） | 每年至少 1 次；粉尘大时按积尘缩短（ABB ACS880 维护表年度点检；Danfoss FC 280 手册：内部每年清洁、必要时更频繁） | 积尘导致过热、短路 |
- `skills/plc-vfd-troubleshooting/references/plc-vfd.md:78` [weak] | 电解电容 | 每年测容量 | 容量降至额定 80% 以下更换（三菱样本更换基准；FR-A800 手册 Pr.258 老化显示 85% 以下输出 Y90 预警）；正常环境寿命约 10 年（三菱样本），高温/粉尘环境更短 |
- `skills/power-calculation/SKILL.md:65` [weak] 5. **标准容量序列**（kVA）：100、125、160、200、250、315、400、500、630、800、1000、1250、1600、2000、2500。
- `skills/power-calculation/SKILL.md:70` [weak] - **补偿容量**：`Qc = P × (tanφ1 - tanφ2)`；cosφ 0.8→0.95，每 kW 补偿约 **0.42 kvar**（tanφ 0.75→0.33 换算，手册补偿容量表）。
- `skills/power-calculation/SKILL.md:71` [weak] - 例：500kW 从 0.8 提到 0.95 → 需 500×0.42 = 210 kvar（算例，按手册系数代入）。
- `skills/power-calculation/SKILL.md:97` [weak] - cosφ 0.8→0.95：0.42 kvar/kW（tanφ 换算，手册补偿表）。
- `skills/power-calculation/i18n/SKILL.en.md:68` [weak] 5. **Standard capacity series (kVA)**: 100, 125, 160, 200, 250, 315, 400, 500, 630, 800, 1000, 1250, 1600, 2000, 2500.
- `skills/power-calculation/i18n/SKILL.en.md:73` [weak] - **Compensation capacity**: `Qc = P × (tanφ1 - tanφ2)`; raising cosφ 0.8→0.95 requires about **0.42 kvar per kW** (converted from tanφ 0.75→0.33, compensation-capacity table in the handbook).
- `skills/power-calculation/i18n/SKILL.en.md:74` [weak] - Example: raising 500kW from 0.8 to 0.95 → 500×0.42 = 210 kvar (worked example, handbook coefficient substituted).
- `skills/power-calculation/i18n/SKILL.en.md:100` [weak] - cosφ 0.8→0.95: 0.42 kvar/kW (tanφ conversion, compensation table in handbook).
- `skills/power-calculation/references/power-distribution.md:43` [weak] - 金属加工：小型机床部 100~290 W/㎡；中型机床部 300~500 W/㎡；装配部 150~350 W/㎡；工具车间 100~120 W/㎡；铸铁车间 60 W/㎡
- `skills/power-calculation/references/power-distribution.md:55` [weak] 100、125、160、200、250、315、400、500、630、800、1000、1250、1600、2000、2500
- `skills/power-calculation/references/power-distribution.md:69` [weak] - 例：500kW 负荷，cosφ 从 0.8 提到 0.95，需补偿 500 × 0.42 = 210 kvar（算例，按手册系数代入）。
- `skills/production-lines/references/production-lines.md:95` [weak] - 建立**故障台账**：每次停机的现象、报警号、原因、处理、耗时，半年后按帕累托法则（管理经验规律，非统计标准）通常能看出多数停机集中在少数几个点（经验常为 80%），优先整改；
- `skills/servo-motion-troubleshooting/SKILL.md:18` [weak] 3. **不编造报警码**：报警码因品牌型号而异，本技能只收录公开手册高置信条目（三菱 MR-J4/JE、安川 Σ-7、台达 ASDA-B2/B3、松下 MINAS A6）；**汇川 SV660、西门子 V90 只给查码路径**；查不到的码按「查不到时怎么办」先检索官方手册，仍查不到明说未核实。
- `skills/servo-motion-troubleshooting/SKILL.md:103` [weak] - 各品牌编码器分辨率不同（三菱 MR-J4 22 bit/4194304 脉冲每转、台达 ASDA-B3 24 bit/16777216、ASDA-B2 17 bit/131072、安川 Σ-7 24 bit 等），**代入前查手册确认本机型每转脉冲数**。
- `skills/servo-motion-troubleshooting/SKILL.md:108` [weak] - 负载惯量折算到电机轴，与转子惯量之比：**高动态应用 ≤10 倍，一般应用 ≤30 倍**，超限 → 增益上限低、易震荡、易过载。各厂商规格书给出的允许负载惯量比不同（如安川 SGM7J 常规 10 倍、小容量可达 35 倍），以电机规格书为准。
- `skills/servo-motion-troubleshooting/SKILL.md:113` [weak] > 以下按刚体动能公式（机械设计手册通用公式）与工程估算，0.85 为经验折减系数；电阻选型另见驱动器手册与电阻厂家样本。
- `skills/servo-motion-troubleshooting/SKILL.md:115` [weak] - 单次减速再生能量 E ≈ 0.5 × J_total × ω²（J_total 折算到电机轴 kg·m²，ω 为减速前角速度 rad/s）。
- `skills/servo-motion-troubleshooting/SKILL.md:116` [weak] - 平均再生功率 P ≈ E × 每秒减速次数 × 0.85（再生效率系数估算）。
- `skills/servo-motion-troubleshooting/SKILL.md:117` [weak] - 选型：电阻额定功率 ≥ P ÷ 电阻利用系数；**阻值 ≥ 手册最小允许值**；频繁启停场合留 50% 余量。
- `skills/servo-motion-troubleshooting/SKILL.md:147` [weak] - 公开手册溯源：三菱 MR-J4/JE 使用手册（报警代码章节）、安川 Σ-7 使用说明书（警报一览）、台达 ASDA-B2/B3 使用手册（异常警报表）、松下 MINAS A6 通信/使用手册（Err 报警）
- `skills/servo-motion-troubleshooting/i18n/SKILL.en.md:20` [weak] 3. **Do not fabricate alarm codes**: codes vary by brand/model; this skill includes only high-confidence entries from public manuals (Mitsubishi MR-J4/JE, Yaskawa Σ-7, Delta ASDA-B2/B3, Panasonic MINAS A6); **for Inovance SV660 and Siemens V90 only provide the code-lookup path**; for codes not found, check the official manual per "When information is unavailable" and state "unverified" if still unavailable.
- `skills/servo-motion-troubleshooting/i18n/SKILL.en.md:79` [weak] 1. Battery / absolute-position alarm (e.g. Mitsubishi AL.25 absolute position lost) → **do not rush to reset the home**: confirm battery voltage (commonly 3.6V lithium; replace below threshold; battery specification and voltage threshold subject to accompanying manual); the drive must be powered on when replacing the battery (replacing with power off still loses data).
- `skills/servo-motion-troubleshooting/i18n/SKILL.en.md:105` [weak] - Encoder resolution differs by brand (Mitsubishi MR-J4 22-bit/4194304 pulses per revolution, Delta ASDA-B3 24-bit/16777216, ASDA-B2 17-bit/131072, Yaskawa Σ-7 24-bit, etc.) — **check the manual for the actual pulses per revolution of your model before substituting**.
- `skills/servo-motion-troubleshooting/i18n/SKILL.en.md:115` [weak] > Based on the rigid-body kinetic-energy formula (general formula in mechanical design handbooks) and engineering estimation; 0.85 is an empirical reduction factor; resistor selection also subject to the drive manual and resistor manufacturer's catalog.
- `skills/servo-motion-troubleshooting/i18n/SKILL.en.md:117` [weak] - Single-deceleration regenerative energy E ≈ 0.5 × J_total × ω² (J_total reflected to motor shaft in kg·m², ω = angular velocity before deceleration in rad/s).
- `skills/servo-motion-troubleshooting/i18n/SKILL.en.md:119` [weak] - Selection: resistor rated power ≥ P ÷ resistor utilization factor; **resistance ≥ manual minimum allowable value**; leave 50% margin for frequent start/stop.
- `skills/servo-motion-troubleshooting/references/servo-alarm-codes.md:3` [weak] > 使用前必读：本表整理自各厂商**公开手册**（三菱 MR-J4 报警一览、安川 Σ-7 警报一览、台达 ASDA-B3 官方 Alarm list、松下 MINAS A6 保护功能一览）。报警码因品牌型号（甚至固件版本）而异，**具体以该机型随机手册为准**。查不到的码，按 SKILL.md「查不到时怎么办」先检索官方手册并标注出处；仍查不到明说未核实，绝不编造含义。
- `skills/servo-motion-troubleshooting/references/servo-alarm-codes.md:4` [weak] > **覆盖率说明**：三菱 MR-J4/JE、安川 Σ-7、台达 ASDA-B3、松下 MINAS A6 四品牌收录官方一览中的高频码；汇川 SV660、西门子 V90 因子码体系复杂，本表只给查码路径、不列具体含义，防止误导现场判断。
- `skills/servo-motion-troubleshooting/references/servo-alarm-codes.md:10` [weak] 3. **复位纪律**：排除故障后再复位；**过流、主电路、过载类报警禁止连续快速复位试机**（短路类故障硬复位可能二次损坏功率器件）。三菱官方特别要求：AL.30 再生异常、AL.45 主电路元件过热、AL.46 电机过热、AL.50 过载1、AL.51 过载2、AL.37 参数异常，**禁止复位后反复重启**，须排除原因并冷却 30 分钟以上再运行。
- `skills/servo-motion-troubleshooting/references/servo-alarm-codes.md:19` [weak] | AL.16 | 编码器初始通信异常（16.x） | 编码器线缆、插头接触、屏蔽接地；线缆与动力线并走是高发原因 |
- `skills/servo-motion-troubleshooting/references/servo-alarm-codes.md:20` [weak] | AL.20 | 编码器常规通信异常 1（20.x） | 运行中断线：拖链段弯折疲劳、接头松动、屏蔽接地 |
- `skills/servo-motion-troubleshooting/references/servo-alarm-codes.md:21` [weak] | AL.24 | 主电路异常（接地检测 24.1/24.2） | 电机电缆对地/相间短路，摇表分相测；功率模块方向 |
- `skills/servo-motion-troubleshooting/references/servo-alarm-codes.md:22` [weak] | AL.25 | 绝对位置丢失（编码器电池耗尽/断线） | 编码器电池（3.6V），**驱动器上电状态下更换**；**处理后必须重做原点回归** |
- `skills/servo-motion-troubleshooting/references/servo-alarm-codes.md:23` [weak] | AL.30 | 再生异常 | 内置/外接再生电阻、再生晶体管；高惯量高频加减速场景核算再生功率；**勿复位硬试，冷却 30 分钟** |
- `skills/servo-motion-troubleshooting/references/servo-alarm-codes.md:28` [weak] | AL.45 | 主电路元件过热 | 风扇、环境温度、过载运行；**勿复位硬试，冷却 30 分钟** |
- `skills/servo-motion-troubleshooting/references/servo-alarm-codes.md:29` [weak] | AL.46 | 伺服电机过热 | 电机过载、抱闸未松、散热；**勿复位硬试，冷却 30 分钟** |
- `skills/servo-motion-troubleshooting/references/servo-alarm-codes.md:30` [weak] | AL.50 | 过载 1（持续过载） | 负载惯量比、机械卡阻、抱闸未松、齿轮比错误、选型 |
- `skills/servo-motion-troubleshooting/references/servo-alarm-codes.md:31` [weak] | AL.51 | 过载 2（短时过载/冲击） | 驱动器侧过载：选型偏小、持续重载、散热 |
- `skills/servo-motion-troubleshooting/references/servo-alarm-codes.md:32` [weak] | AL.52 | 位置偏差过大（误差过大） | 见 SKILL.md 场景 1：先分指令侧/机械侧，再查齿轮比与增益 |
- `skills/servo-motion-troubleshooting/references/servo-alarm-codes.md:33` [weak] | AL.E6 | 紧急停止 | 控制回路 24V 未上电、CN1 的 EMG-SG 未接通 |
- `skills/servo-motion-troubleshooting/references/servo-alarm-codes.md:54` [weak] | A.7A | 散热器过热 | 风扇、风道、环境温度 |
- `skills/servo-motion-troubleshooting/references/servo-alarm-codes.md:83` [weak] | AL009 | 位置控制误差过大 | 见 SKILL.md 场景 1 |
- `skills/servo-motion-troubleshooting/references/servo-alarm-codes.md:113` [weak] | Err16.0 | 过载保护 1 | 负载过重、抱闸未松、增益振荡、机械卡滞 |
- `skills/servo-motion-troubleshooting/references/servo-alarm-codes.md:122` [weak] | Err27.0 | 指令脉冲输入频率异常保护 | 指令脉冲频率超 Pr5.32 设定×1.2 倍 |
- `skills/vfd-fault-codes/SKILL.md:66` [weak] | ABB ACS580/880（数字码）/ ACS550/355（F 码） | 两套码系 | ACS880：2310 过流 / 3210 过压 / 2340 短路 / 2330 接地漏电；ACS550/355：F0001 过流 / F0004 输出短路 / F0016 接地 |
- `skills/vfd-fault-codes/SKILL.md:69` [weak] | 台达 VFD-M / VFD-E | 字母码 | OC 过流 / oCA·ocd·ocn 分阶段过流 / OV 过压 / LU(Lv) 欠压 / PHL 电源欠相 / GFF 对地短路（OL=150% 60s） |
- `skills/vfd-fault-codes/SKILL.md:73` [weak] | AB PowerFlex 523/525 与 753/755 | F 数字码（两套编号，部分同号不同义） | 525：F5 过压 / F7 电机过载 / F13 接地 / F38 U 相对地；755：F9 晶体管过温 / F55 控制板过温 / F38~F40 对地 / F41~F43 相间 |
- `skills/vfd-fault-codes/SKILL.md:74` [weak] | 丹佛斯 FC51 / FC301·FC302 | Alarm 数字码（两套，FC302 码更多） | FC51：Alarm 4 缺相 / 13 过流 / 14 接地；FC302 另有 Alarm 5·6 母线高/低、34 现场总线、50~58 AMA |
- `skills/vfd-fault-codes/SKILL.md:77` [weak] | 欧姆龙 3G3MX2 | E 数字码+子码 | E01 恒速过流 / E03 加速过流 / E07 过压（.□ 为阶段子码） |
- `skills/vfd-fault-codes/SKILL.md:106` [weak] - 英威腾：Goodrive20 系列用户手册 V2.7（6.2.3 故障代码表）
- `skills/vfd-fault-codes/SKILL.md:109` [weak] - AB：PowerFlex 520 系列用户手册 Fault Code 章节；PowerFlex 750 系列编程手册 750-PM001N 故障表（Rockwell 公开资料）
- `skills/vfd-fault-codes/SKILL.md:114` [weak] - 三垦：SAMCO vm06 使用说明书 8-4 警报状态（oCA/ouA/LuA 等）
- `skills/vfd-fault-codes/i18n/SKILL.en.md:68` [weak] | ABB ACS580/880 (numeric codes) / ACS550/355 (F codes) | Two code systems | ACS880: 2310 overcurrent / 3210 overvoltage / 2340 short circuit / 2330 earth leakage; ACS550/355: F0001 overcurrent / F0004 output short / F0016 earth fault |
- `skills/vfd-fault-codes/i18n/SKILL.en.md:71` [weak] | Delta VFD-M / VFD-E | Letter codes | OC overcurrent / oCA·ocd·ocn phase-specific overcurrent / OV overvoltage / LU(Lv) undervoltage / PHL input phase loss / GFF earth fault (OL=150% 60s) |
- `skills/vfd-fault-codes/i18n/SKILL.en.md:75` [weak] | AB PowerFlex 523/525 and 753/755 | F numeric codes (two numbering sets, some same numbers with different meanings) | 525: F5 overvoltage / F7 motor overload / F13 earth fault / F38 U-phase to earth; 755: F9 transistor overtemperature / F55 control-board overtemperature / F38~F40 earth fault / F41~F43 phase-to-phase |
- `skills/vfd-fault-codes/i18n/SKILL.en.md:76` [weak] | Danfoss FC51 / FC301·FC302 | Alarm numeric codes (two sets, FC302 has more) | FC51: Alarm 4 phase loss / 13 overcurrent / 14 earth fault; FC302 additionally Alarm 5·6 bus high/low, 34 fieldbus, 50~58 AMA |
- `skills/vfd-fault-codes/i18n/SKILL.en.md:79` [weak] | Omron 3G3MX2 | E numeric codes + subcodes | E01 constant-speed overcurrent / E03 accel overcurrent / E07 overvoltage (.□ is a phase subcode) |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:7` [weak] > 第 1 步所列机型为各厂商样本/面板铭牌中的常见订货号示例，仅说明命名差异，具体型号含义以厂商样本为准。
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:9` [weak] 1. **认系列**：面板/铭牌确认品牌与系列（如：汇川 MD500ET22G、西门子 6SL3210 G120、ABB ACS880-01、施耐德 ATV630U22N4、三菱 FR-E740、台达 VFD022E43A）。系列不同故障码表不同，同一品牌跨系列可能混用不同码制。
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:69` [weak] | E45.00 | 电机过温 | 温度传感器接线、电机散热、F9-57 电机过温保护阈值（默认 110℃，0~200℃ 可设） |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:90` [weak] | F0021 | 接地故障 | 电机/电缆对地绝缘损坏（相电流总和超过变频器额定电流 5% 触发） | OFF2 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:111` [weak] | 2310 | 过流 | 负载/加速时间、电机电缆短路或接地、电机参数不匹配（75kW 电机配 139A 电流参数等）、大惯量加速时间偏短 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:145` [weak] | F0014 / F0015 | 外部故障 1 / 2 | 外部联锁信号 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:154` [weak] | F0028 | 串行 1 错误 | 通讯设置 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:158` [weak] | F0045 / F0046 | STO 通道 1 / 2 丢失 | STO 双通道接线 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:160` [weak] > 系列别混：**ACS580/ACS880/ACS530/ACS380 只显示 4 位数字码**（2310 那一类），**ACS355/ACS550/ACS510 等旧系列用 F0001~F0046**。同一故障在两类里的号不同（过流 2310 vs F0001；接地 2330 vs F0016），回答前先确认面板显示格式。
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:164` [weak] - 参数组 26（2605 负载类型：1 线性 / 2 平方）、2202/2203（加减速时间）是过流高频排查点（ACS880 参数编号）。
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:165` [weak] - 参数组 50：编码器配置；3021：AI 信号。
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:166` [weak] - 接地/短路类（2330/2340 或 F0004/F0016）：先断开输出电缆测绝缘，再查电机，最后才怀疑变频器本体。
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:194` [weak] | LFF3 | AI3 4-20mA 丢失 | 模拟输入信号断线 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:200` [weak] | OPF1 | 输出缺 1 相 | 变频器-电机连接 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:201` [weak] | OPF2 | 输出缺 3 相 | 电机未接/功率过低、输出接触器打开、电机电流瞬时不稳定；检查接线，低功率电机可关 OPL 检测 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:235` [weak] | E.OC1 | 加速时过电流断路 | 是否急加速；输出是否短路；主回路 R/S/T 供电。**输出电流达约 200%~230% 额定电流时保护动作（随机型，FR-E700 手册为约 230%）** |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:247` [weak] | E.OHT | 外部热继电器动作 | 电机过热；Pr.180~186 端子功能是否设定"7:OH 信号" |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:250` [weak] | E.OPT / E.OP1~3 | 选件报警 | 选件功能设定、插口异常 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:254` [weak] | E.CPU / E.5 / E.6 / E.7 | CPU 错误 | 接口松脱、外部干扰 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:255` [weak] | E.P24 | 直流 24V 电源输出短路 | PC 端子短路 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:267` [weak] - 过流动作值随机型不同（FR-E700 手册为约 230% 额定），不要对所有 FREQROL 机型一概而论。
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:282` [weak] | OL | 变频器过载：**150% 额定电流可承受 60 秒** | 电机过载、转矩提升（P54）过高、变频器容量偏小 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:285` [weak] | LU / Lv | 直流高压侧电压过低 | 查输入电源、是否单相供电/欠相；VFD-M 手册流程图判据：主回路 DC <200V（115/230V 级）、<400V（460V 级）、<517V（575V 级） |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:291` [weak] | HPF（HPF.1~4） | 控制器硬件保护线路异常 | 送修 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:293` [weak] | cE / CE | 通讯异常 | 查 485 接线、通讯格式与波特率/站号 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:300` [weak] - **通讯类**：先查 485 接线、终端电阻与通讯参数（VFD-E 为 09-00 站号、09-01 波特率、09-02 数据格式），再怀疑板级。
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:327` [weak] | CE | 485 通讯故障 | 波特率/地址设置错、通讯线故障、强干扰 | 查 485 接线与通讯参数 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:336` [weak] | ETH1 / ETH2 | 对地短路故障 1 / 2 | 输出对地短接、电流检测电路故障、电机功率参数与变频器不匹配 | 先查电机接线，再查参数/主控板 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:345` [weak] - **OUt1~3 反复报别只换模块**：更换功率单元必须同步查驱动线、干扰与对地短路，否则新模块可能再次损坏。
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:396` [weak] | Er.ocb (1) | 启动瞬间过流 | 电机内部/接线相间或对地短路、逆变模块损坏、启动电压过高 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:397` [weak] | Er.ocA (2) | 加速运行过流 | 加速时间过短、V/F 曲线不合适、旋转中再启动、电网电压低、变频器功率小 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:398` [weak] | Er.ocd (3) | 减速运行过流 | 减速时间过短、势能负载或惯量大、变频器功率小 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:399` [weak] | Er.ocn (4) | 恒速运行过流 | 负载突变、负载异常、电网电压低、输入电压异常 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:400` [weak] | Er.ouA (5) | 加速运行过压 | 旋转中再启动、减速时间过短 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:401` [weak] | Er.oud (6) | 减速运行过压 | 势能负载或惯量大、输入电压异常 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:402` [weak] | Er.oun (7) | 恒速运行过压 | 加速时间过短、负载惯量大、输入电压异常 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:403` [weak] | Er.ouE (8) | 待机时过压 | 母线电压检测电路故障、输入电压异常 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:404` [weak] | Er.dcL (9) | 运行中欠压 | 重负载冲击、充电接触器损坏、输入缺相 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:405` [weak] | Er.PLI (10) | 输入缺相 | R/S/T 缺相、三相不平衡、输出严重振荡 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:406` [weak] | Er.PLo (11) | 输出缺相 | 输出 U/V/W 缺相 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:407` [weak] | Er.FoP (12) | 功率器件保护 | 输出相间/对地短路、控制板连线松动、长电缆、制动单元过流、干扰 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:408` [weak] | Er.oHI (13) | 变频器过热 | 环境温度高、风道堵塞/风扇坏、负载过大 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:409` [weak] | Er.oLI (14) | 变频器过载 | 负载过重、选型偏小 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:410` [weak] | Er.oLL (15) | 电机过载 | 负载过重、电子热保护整定 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:411` [weak] | Er.EEF (16) | 外部故障 | 外部故障端子信号 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:412` [weak] | Er.ULd (18) | 变频器欠载 | 负载低于欠载预警点 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:413` [weak] | Er.cnF (19) | 主回路接触器故障 | 主接触器不吸合/反馈异常 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:414` [weak] | Er.cno (20) | 供水系统接触器故障 | 供水控制接触器异常 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:415` [weak] | Er.EEP (21) | 参数存储故障 | EEPROM 读写异常 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:416` [weak] | Er.CFE (22) | 通讯异常 | 485 接线、站号、波特率、干扰 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:417` [weak] | Er.ccF (23) | 电流检测故障 | 霍尔/采样电路 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:418` [weak] | Er.LPo (24) | 水位传感器异常 | 液位传感器回路 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:419` [weak] | Er.Aco (25) | 模拟输入断线 | AI 信号断线/超范围 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:420` [weak] | Er.PLL (26) | 清水池缺水 | 水位信号 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:421` [weak] | Er.rHo (27) | 热电阻开路 | 温度传感器回路 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:422` [weak] | Er.Abb (28) | 异常停机故障 | 控制回路异常停机 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:423` [weak] | Er.PnL (31) | 控制面板离线 | 面板连接线 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:459` [weak] | F64 | 变频器过载 | 负载超过过载曲线（如 150% 1 分钟） | 减载或延长加速 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:466` [weak] > 本表按 PowerFlex 520 系列（523/525）官方故障码表；**没有** F10/F11/F14/F16/F17/F18/F19/F45 这些常见误传码——U/V/W 对地是 F38/F39/F40，相间短路是 F41/F42/F43，接地汇总为 F13。PowerFlex 753/755 属 750 系列编号，编号与 520 系列相近但部分同号不同义，见 10.2。
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:470` [weak] > 750 系列与 520 系列编号相近但**部分同号不同义**（例：9 在 525 是控制模块过温，在 755 是晶体管过温；55 在 755 是控制板过温）。下表按 Rockwell 750 系列编程手册（750-PM001N）PowerFlex 755 故障表整理。
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:480` [weak] | F9 | 晶体管过温 | IGBT 模块过温 | 区别于 525 的 F9（控制模块过温） |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:493` [weak] | F41 / F42 / F43 | UV / VW / WU 相间短路 | 电机绕组、电缆相间 | 42=VW、43=WU（525 是 42=UW、43=VW） |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:496` [weak] | F55 | 控制板过温 | 柜内温度、通风 | 525 的同类码是 F9 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:498` [weak] | F71~F76 | 端口 1~6 适配器故障 | 选件卡及端口 | |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:499` [weak] | F81~F86 | 端口 1~6 DPI 丢失 | 通讯线、选件卡 | |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:508` [weak] | F211 | 安全板故障 | 安全板及跳线（210/212~214 为跳线/配置类） | 按安全手册处理 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:510` [weak] > 完整故障表（含端口 7~14、自定义应用等扩展码）见 750 系列编程手册故障表附录。
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:516` [weak] - F12 硬件过流与 F63 软件过流区分（520 系列；755 的软件过流是 F36，另有 F35 IPM 过流）：前者是硬件级瞬时检测（可能真实短路），后者是软件积分，多为加速/负载问题。
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:526` [weak] | Alarm 2 | 模拟输入断线（Live zero error） | 端子 53/54 信号低于设定值 50%、6-10/6-12/6-22 参数 | |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:527` [weak] | Alarm 4 | 主电源缺相 | 输入缺相、电压严重不平衡、熔断器、端子松动 | |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:528` [weak] | Alarm 7 | 直流过压 | 减速太快、再生能量、制动未投 | |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:529` [weak] | Alarm 8 | 直流欠压 | 输入电压偏低、瞬时掉电 | |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:530` [weak] | Alarm 9 | 变频器过载 | 超过 100% 负载时间过长 | |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:531` [weak] | Alarm 10 | 电机 ETR 过温 | 电机过载、ETR 参数 | |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:532` [weak] | Alarm 11 | 电机热敏电阻过温 | 热敏电阻或连接断开 | |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:533` [weak] | Alarm 12 | 转矩极限 | 转矩超过 4-16/4-17 限值 | |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:534` [weak] | Alarm 13 | 过电流 | 输出短路/接地、加速时间、峰值电流 | |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:535` [weak] | Alarm 14 | 接地故障 | 输出相对地放电、电机/电缆绝缘 | 摇表分相测 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:536` [weak] | Alarm 16 | 短路 | 电机或电机端子短路 | |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:537` [weak] | Alarm 17 | 控制字超时 | 通讯中断、没有控制字送达 | 查通讯线与主站 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:538` [weak] | Alarm 25 / 27 | 制动电阻短路 / 制动斩波器短路 | 制动回路 | |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:539` [weak] | Alarm 28 | 制动检查 | 未接制动电阻或制动电阻不工作 | |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:540` [weak] | Alarm 29 | 功率卡温度 | 散热片达到切断温度 | 风扇、风道、环境温度 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:541` [weak] | Alarm 30 / 31 / 32 | 电机 U / V / W 相缺失 | 输出断线、接触器触点、电缆 | |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:542` [weak] | Alarm 38 | 内部故障 | 功率卡/控制卡 | 需送修方向 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:543` [weak] | Alarm 44 | 接地故障 | 输出相对地放电 | |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:544` [weak] | Alarm 47 | 控制电压故障 | 24V 直流可能过载 | |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:545` [weak] | Alarm 51 / 52 | AMA 检查 Unom/Inom / AMA Inom 过低 | 电机电压/电流设置错误 | |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:546` [weak] | Alarm 59 | 电流极限 | 变频器过载 | |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:547` [weak] | Alarm 63 | 机械制动过低 | 抱闸释放电流未达设定 | |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:548` [weak] | Alarm 84 / 86 | 变频器与 LCP 连接丢失 / 复制失败 | 面板连接、参数复制 | |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:550` [weak] > FC51 没有 Alarm 5、Alarm 6、Alarm 34（这些常见于 FC302 等 FC 系列：如 34 为现场总线故障），不要套到 FC51。FC51 接地类故障为 14 与 44。FC301/FC302 的码表见 11.2。
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:554` [weak] > FC302 与 FC51 共用 2、4、7~17、25~32 等多数号码，但 FC302 另有 3、5、6、20~24、33~37、39~76 等。看到 Alarm 5/6/34 先确认机型是 FC301/302 而不是 FC51。
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:558` [weak] | 1 | 10V 电源低 | 10V 端子负载过重/短路 | 仅警告 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:559` [weak] | 2 | 模拟输入断线（Live zero） | 端子 53/54、6-10/6-12/6-22 | |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:562` [weak] | 5 / 6 | 直流母线电压高 / 低 | 输入电压高/低、再生、掉电 | 仅警告 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:563` [weak] | 7 / 8 | 直流过压 / 欠压 | 减速过快/无制动；输入偏低/掉电 | |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:565` [weak] | 10 / 11 | 电机 ETR 过温 / 热敏电阻过温 | 电机过载、ETR 参数；PTC 回路 | |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:571` [weak] | 17 | 控制字超时 | 通讯中断、8-04 控制字超时功能设置 | |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:572` [weak] | 20 / 21 | 温度输入错 / 参数错误 | 温度传感器未接；参数超范围 | 21 会显示参数号 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:573` [weak] | 22 | 起重机械制动 | 抱闸未释放/无制动反馈 | 参数 2-23/2-25 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:574` [weak] | 23 / 24 | 内部风扇 / 外部风扇故障 | 风扇及反馈 | |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:575` [weak] | 25 / 26 / 27 / 28 | 制动电阻短路 / 制动电阻功率极限 / 制动斩波器短路 / 制动检查 | 制动电阻与制动回路 | |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:577` [weak] | 30 / 31 / 32 | 电机缺 U / V / W 相 | 输出断线、接触器触点、电缆 | |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:581` [weak] | 36 | 主电源故障 | 输入电源、熔断器、14-10 主电源故障设置 | |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:585` [weak] | 40 / 41 / 42 | 数字输出端子 27 / 29 / X30/6-7 过载 | 端子负载、外部短路 | |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:586` [weak] | 43 | 扩展供电（选件） | 扩展继电器选件未接外部 24V | |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:587` [weak] | 45 | 接地故障 2 | 对地泄漏、接地线、电缆规格 | |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:588` [weak] | 46 / 47 / 48 | 功率卡电源 / 24V 电源低 / 1.8V 电源低 | 功率卡、24V 负载、控制卡 | |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:589` [weak] | 49 | 速度极限 | 4-11/4-13 速度限值、1-86 跳闸下限 | 警告 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:590` [weak] | 50~58 | AMA 校准失败 / 检查 Unom、Inom / Inom 过低 / 电机过大 / 电机过小 / 参数超范围 / 用户中断 / 内部错误 | 核对 1-2* 电机铭牌数据后重做 AMA | 57/58 为 AMA 内部错误 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:591` [weak] | 59 | 电流极限 | 参数 4-18 电流极限 | 警告 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:592` [weak] | 60 | 外部互锁 | 互锁端子未加 24V | |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:594` [weak] | 62 | 输出频率极限 | 4-19 最大输出频率 | |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:597` [weak] | 65 / 66 | 控制卡温度过高 / 散热片温度低 | 控制卡散热；温度传感器异常 | |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:599` [weak] | 68 / 73 | 安全停车已激活 / 安全停车自动重启 | 安全回路、24V 使能端子 | |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:604` [weak] > FC302 全表见 VLT AutomationDrive FC 301/302 设计指南/操作手册 Alarm List 章；不同固件与选件下个别条目略有差异，以随机手册为准。
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:608` [weak] - Alarm 14 与 Alarm 16 并发 → 优先摇电机与电缆绝缘，别先拆变频器。
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:609` [weak] - Alarm 30/31/32 逐相报 → 检查输出接触器是否单相触点烧蚀（现场高发）。
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:620` [weak] | OC1 | 加速时过电流 | 加速时间过短、输出短路、负载突变 | 1/2/3 = 加速/减速/恒速 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:629` [weak] | OL1 / OL2 / OL3 / OL4 | 电机 1 / 2 / 3 / 4 过载 | 负载过重、电子热参数 | 多电机切换场景按电机编号区分 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:641` [weak] | Er1 / E-1 | 存储器异常 | 参数写入错误 | 不同代面板显示 Er 或 E- |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:642` [weak] | Er2 / E-2 | 面板通信异常 | 面板连接线 | |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:643` [weak] | Er3 / E-3 | CPU 异常 | 干扰、CPU 故障 | |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:644` [weak] | Er4 / E-4 | 选件通信异常 | 选件卡 | |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:645` [weak] | Er5 / E-5 | 选件异常 / 操作保护 | 选件或操作锁 | |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:646` [weak] | Er7 / E-7 | 输出电路自整定异常（调谐失败） | 电机未接/缺相、容量不匹配 | |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:647` [weak] | Er8 / E-8 | RS-485 通信异常 | 485 接线、参数 | **不是 A/D 转换异常** |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:669` [weak] | E07 | 过电压 | 减速时间短、输入电压高、再生能量（200V 级约 DC400V、400V 级约 DC800V 动作） |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:739` [weak] > 子码 `.□`：0 上电初始化、1 停止时、2 减速时、3 恒速时、4 加速时、5 频率为 0 且有运行指令、6 启动时、7 直流限制时、8 过载限制时、9 预备励磁/伺服 ON（官方 FAQ）。MX2 不是 `ocAcc/uv1/ol1` 这类码。
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:770` [weak] - 尾字母 A/n/d = 加速 / 恒速 / 减速（与富士数字 1/2/3 不同），按阶段查加减速时间与制动。
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:784` [weak] | 母线电压（380V/400V 级） | 欠压跳闸常见约 400V 级；过压跳闸常见约 800~820V 级（如施耐德 ATV630 官方 FAQ：820V 报 ObF；ATV212 N4：840V 报警、880V 跳闸）——各手册不同，以手册为准 |
- `skills/vfd-fault-codes/references/vfd-fault-codes.md:785` [weak] | 直流母线放电 | 按厂商规定时间等待（如丹佛斯 FC51 M4/M5 为 15 分钟），面板高压灯灭，实测直流母线 <50V DC 再动手（安川 GA700 手册判据；施耐德部分机型要求 <42V DC，以随机手册为准） |
