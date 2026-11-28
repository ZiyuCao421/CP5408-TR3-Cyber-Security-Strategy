# CP5408 A2 · .io 域名风险评分体系重构（V2.0）
**可复现评分标准 + 证据登记册 + 重评结果**
配套报告：*Beyond the .io Domain Crisis*（V1.0，Option 3） · 编制日期：2026-11-29（Singapore） · 评估对象：假设的国际 SaaS 公司（低中断容忍、中等投资意愿）

---

## 0. 一页结论

**专业版**

1. V1.0 的"1–5 级 × 1–5 级"评分存在三类可证伪的缺陷：序数乘法与区间压缩 [2][3]、口头概率词的解释漂移 [4]、以及把"触发事件"和"损失事件"混为一谈（R1）。V2.0 改为：**5 年概率区间 × 占 ARR 百分比的损失区间 → 期望损失 E（% ARR）**，评级由 E 决定，而不是由矩阵格子位置决定。
2. 每个输入都挂证据等级（A–D）。证据越弱，**强制要求的区间越宽**；控制措施的减险效果按证据等级和验证状态**打折入账**，且收益打折、负面效应全额计入（审慎不对称）。
3. 重评后，7 项风险变为 8 项（R1 拆成触发/损失两项）。基线（无控制）下**没有任何一项达到 Critical**；最高的是 R4 注册商/DNS 账号劫持（E 中位数 0.59% ARR）、R2 治理限制（0.43%）、R6 钓鱼与品牌仿冒（0.37%）。V1.0 中 R4、R5 被评为 Critical 的结论**不成立**：R4 降为 High，R5 降为 Moderate。
4. **策略比较的结论与 V1.0 不同**：在本模型下，D（预备域名热待命 + 触发器切换）总期望损失最低（中位数 1.30% ARR，相对 A 低 24%）；C（V1.0 推荐的分阶段双域名）与 A 无显著差异（C 优于 A 的概率仅 41%），B（立即迁移）最差。原因是 B/C 保证会发生迁移，从而确定性地引入迁移中断（R5）与钓鱼窗口（R6）。**这是模型条件下的结果，不是定论**（见第 6、8 节）。
5. 所有数字由附录 A 的脚本在固定随机种子下生成，任何人重跑得到相同输出（附录 B）。**可复现不等于已被实证验证**：罕见事件无法做结果回测，本体系的实证基础主要在方法设计、少数基准事实和一个控制措施效应量上，其余输入是有证据登记的结构化判断（第 4 节）。

**通俗版**

原来的打分像"给每个风险打 1–5 星再把两个星数相乘"，但"3 星可能性"到底是 5% 还是 30%，不同的人理解完全不同。新方法直接问两个可核对的问题：**5 年内发生的概率大约多少？发生一次大约损失公司年收入的百分之几？** 两者相乘得到"5 年平均损失"，再按公司愿意承受的上限分成低/中/高/严重。每个数字都写明来源和可信度；可信度低的就必须给出更宽的范围，不能假装精确。结果显示：真正最该先做的是给域名注册商账号加强认证（便宜、证据最扎实），而不是急着把域名搬走。

---

## 1. V1.0 评分体系诊断

| # | 问题 | 依据 | 对结论的影响 |
|---|---|---|---|
| D1 | 1–5 序数相乘（L×I）后按 1–4/5–9/10–14/15–25 分档 | 风险矩阵对随机风险对的正确区分率可低于 10%，并可能给较小的风险更高评级 [2]；序数尺度上的乘法没有定义，且存在区间压缩与风险反转 [3] | R4/R5 同为 15 分，但它们的真实量级差异无法表达 |
| D2 | 概率用 Rare…Almost Certain，影响用 Insignificant…Critical | 同一个口头概率词可被映射到很宽的数值区间（"very likely"在一项研究中对应 0.43–0.99）[4] | 评分不可复现：换一个评分人，档位会变 |
| D3 | R1"Formal .io retirement"把**触发事件**（ISO 删码 + IANA 通知）和**损失事件**（根区删除、解析中断）合并，并给 Impact=5 | 政策默认通知后 5 年才移除，可延至 10 年 [7][8]；历史上有记录的 4 次由编码变更引发的移除，间隔约 4–13 年 [8][9][10] | 在 5 年规划期内，"解析中断"的概率远低于"被迫启动迁移"，V1.0 把前者的影响乘在后者的概率上 |
| D4 | 只有"控制前"评分，没有残余风险 | V1.0 §4.2 自述评分为定性管理判断 | 无法回答"选 C 之后 R4/R5 是升还是降" |
| D5 | NIST SP 800-30 的频率锚点不覆盖罕见事件 | 800-30 Rev.1 的 Very Low 为"少于每 10 年一次"，Low 为"少于每年一次但多于每 10 年一次"[1]；.io 相关事件几乎全部落在"Very Low"一档内 | 不能直接套用，需向低频端扩展并声明偏离 |
| D6 | 评分与推荐策略自相矛盾 | R4、R5 被评为最高，但策略 C 会增加域名数量和迁移动作，反而放大两者 | 决策矩阵的"风险降低"得分缺乏依据 |

---

## 2. 设计原则

| 原则 | 内容 | 依据 |
|---|---|---|
| P1 | 概率和损失用**比率尺度**（概率、% ARR），档位只是标签 | [2][3] |
| P2 | 档位按**对数间距**划分，以覆盖低频高损事件 | 扩展 NIST 800-30 的低频端 [1] |
| P3 | 评级由**期望损失 E=P×I** 决定，而非矩阵格子；同时报告不确定区间 | [2][5] |
| P4 | **触发事件与损失事件分开**评分 | D3 |
| P5 | 证据分级；证据越弱区间越宽 | [5]（专家估计常过度自信，需要显式不确定性） |
| P6 | 控制措施**打折入账**，收益打折、负面效应全额计入 | 避免"控制后风险"被乐观高估 |
| P7 | 风险准则（阈值）属于**组织风险偏好**，必须显式声明 | ISO 31000:2018 §6.3.4 [6] |
| P8 | 全流程**脚本化、固定种子、版本化** | 可复现性 |

---

## 3. 评分标准（Standard）

### 3.1 范围与单位
- 规划期 **H = 5 年**（与 ICANN 默认 5 年退役窗口一致 [7][8]，也是 V1.0 的规划期）。
- 概率 **P**：H 内该事件**至少发生一次**的概率。
- 损失 **I**：单次事件损失，单位为**占年经常性收入（ARR）的百分比**。使用相对单位使方法不依赖假设公司的具体金额；真实公司只需代入自己的 ARR。
- 期望损失 **E = P × I**（H 内，% ARR）。

### 3.2 可能性档位（对数间距）

| 档 | P（5 年） | 代表值 | 与 NIST 800-30 的关系 |
|---|---|---|---|
| L1 | < 1% | 0.5% | 落在 NIST "Very Low"（<1 次/10 年）内的细分 |
| L2 | 1%–5% | 2.2% | 同上 |
| L3 | 5%–20% | 10% | 同上至 "Low" 下沿（NIST Low ≈ 年概率 ≥10%）|
| L4 | 20%–50% | 31.6% | NIST "Low" |
| L5 | > 50% | 70% | NIST "Low"–"Moderate" |

> 偏离声明：NIST 800-30 的频率锚点以"每年多少次"为单位，最低档为"少于每 10 年一次"[1]，无法区分 0.5% 与 5% 的 5 年概率。本标准把低频端细分为 L1–L3。代表值取档位几何中点（L5 取 70%）。

### 3.3 损失档位

| 档 | 损失（% ARR） | 代表值 | 运营锚点（关键服务不可用） | 信任/合规锚点（取最高维度） |
|---|---|---|---|---|
| I1 | < 0.1 | 0.05 | < 15 分钟 | 无外部可见影响 |
| I2 | 0.1–0.5 | 0.22 | 15 分钟–4 小时 | 个别客户工单 |
| I3 | 0.5–2 | 1.0 | 4–24 小时 | 单个客户可见事件，需主动沟通 |
| I4 | 2–8 | 4.0 | 1–7 天 | 多个企业客户启用合同救济或安全复审 |
| I5 | ≥ 8 | 15 | > 7 天，或失去主命名空间且无可用替代 | 失去认证或监管通报 |

使用规则：
- **最坏维度规则**：财务、运营、信任/合规三个维度各自定档，取最高档。
- **运营→财务的换算公式**：停机损失 ≈ 停机小时 ×（ARR/8760）× 受影响收入占比 + SLA 赔付 + 流失。以全部收入受影响计，24 小时中断约为 0.27% ARR，7 天约为 1.9% ARR；因此 I4–I5 主要由客户流失和合同后果驱动，而不是停机本身。
- 参考：ITIC 2024 调查（>1000 家企业，自评）显示超过 90% 的大中型企业称每小时停机成本超过 30 万美元 [16]。该数据是自报调查，仅用作数量级合理性检查，**不用于定标**。
- 档位边界、运营与信任锚点是**设计选择**（等级 D），不是实证结果。

### 3.4 期望损失与评级

| 评级 | E（H 内，% ARR） | 含义（示例组织风险偏好） |
|---|---|---|
| Low | < 0.05 | 常规监控 |
| Moderate | 0.05–0.25 | 风险负责人跟踪 |
| High | 0.25–1.0 | 须有已批准的处置计划 |
| Critical | ≥ 1.0 | 须由高管委员会决定 |

阈值是组织的**风险准则**，不是经验常数 [6]。示例值依据：Critical 阈值 1% ARR/5 年 ≈ 0.2% ARR/年。真实公司应由风险委员会批准，并在文档中注明。

### 3.5 特殊规则
1. **尾部规则**：任何 I5 风险即使 E 很低，评级下限为 Moderate，并必须有命名的触发指标（KRI）和响应剧本。目的是防止低概率—灾难性事件被期望值"稀释"[2]。
2. **触发/损失拆分规则**：若某事件包含"外部决定"和"自身损失"两个阶段且存在时滞（例如 ISO 删码 → 通知 → 5 年后移除），必须拆成两个风险项。
3. **复合概率分解规则**：若概率由 ≥2 个相对独立的因果步骤构成，须写成条件链 P = P₁×P₂×P₃，每个因子单独引证和分级。
4. **官方得分**：以蒙特卡洛 **E 的中位数**定级，同时报告 P10–P90；若区间跨越相邻阈值，报告"评级区间"。模式值（众数）计分卡只作为研讨会速算。

### 3.6 证据等级与区间宽度规则

| 等级 | 含义 | 最终 P 或 I 的最小 max/min 比 |
|---|---|---|
| A | 标准/同行评审文献/一手官方文件，且直接适用 | 2 |
| B | 一手记录或大样本研究，但存在适用性或样本量限制 | 3 |
| C | 行业调查、单一机构数据、二手报道 | 5 |
| D | 专家判断，无公开基准 | 10 |

区间规则是设计启发式：专家的 90% 置信区间常常过窄 [5]，用等级强制拉宽。区间用三角分布（最小值、众数、最大值）表示。

### 3.7 控制措施入账规则

某控制措施对目标风险的**声称乘数** m（m<1 表示降低，m>1 表示恶化）按如下规则转为**入账乘数** m_c：

- 若 m ≥ 1（负面效应）：m_c = m（全额计入）。
- 若 m < 1（收益）：m_c = max(0.10, 1 − CF × (1 − m))。

其中 CF 由两张表取较低者：

| 效果证据等级 | CF | | 验证状态 | CF |
|---|---|---|---|---|
| A | 1.0 | | 已演练（exercised） | 1.0 |
| B | 0.8 | | 已实施未演练（implemented） | 0.5 |
| C | 0.5 | | 仅计划（planned） | 0.2 |
| D | 0.25 | | | |

0.10 的下限表示**任何控制措施都不得声称超过 90% 的风险降低**：注册商/注册局风险不会因换 TLD 而消失。

### 3.8 评分流程（可复现协议）

1. 固定范围：H、ARR 基准、风险偏好阈值，并记录版本号。
2. 列出风险事件，按 3.5 的规则拆分触发/损失。
3. 建立证据登记（第 4 节）：每条证据写明来源、日期、等级、适用性限制。
4. **两名评分人独立**给出每个输入的（最小，众数，最大），评分前不讨论。
5. 复合概率按 3.5 分解；检查 3.6 的区间宽度规则。
6. 合并：对三个参数取算术平均；若两人的众数相差超过一个档位，则记录分歧理由后复议。
7. 运行附录 A 脚本（固定种子 20261129，N=100,000）。
8. 按 3.5 定级；报告 E 的中位数、P10–P90、评级区间、尾部规则标记。
9. 控制措施按 3.7 入账；各策略共用同一组随机抽样（配对比较），报告"A 优于 B 的概率"，不只报均值。
10. 灵敏度分析：入账因子减半；MFA 效应取 50%；至少各一次。
11. 归档：输入文件、脚本哈希、输出、日期。
12. 再评分触发：条约批准、ISO 维护机构公告、IANA 通知、注册局变更、相关事件、或每 6 个月。

---

## 4. 证据登记册（Evidence Register）

| ID | 事实 | 来源 | 等级 | 用于 |
|---|---|---|---|---|
| E1 | NIST 800-30 的频率锚点：Low = 少于每年一次但多于每 10 年一次；Very Low = 少于每 10 年一次 | [1] | A | 3.2 |
| E2 | 风险矩阵区分率低、可能给较小风险更高评级；序数相乘无定义 | [2][3] | A | 第 1–2 节 |
| E3 | 口头概率词在受访者中对应的数值范围很宽（"very likely"：0.43–0.99） | [4] | A | D2 |
| E4 | IO 仍在 ISO 3166-1；主权变更不会自动移除 .io；若 IO 被删，开始 5 年窗口，可延长；总体上限 10 年 | [7][8] | B | R1a、R1b |
| E5 | 自 1998 年以来 ccTLD 被移出根区仅 5 次，除 1 次外均由 ISO 列表变更触发；编码变更到移除的间隔：.zr 约 4 年、.an 约 5 年、.yu 约 7 年、.tp 约 13 年（中位数约 6 年） | [8][9][10] | B | R1b |
| E6 | 条约 2025-05-22 签署，截至 2026 年 11 月未批准；英国落实法案在 2026 年 4 月因会期结束失效；2026-11-04 两国领导人同意年底前拟定共同计划 | [17][18][19] | C | R1a 因子 A |
| E7 | ICANN 表示辖区变更"可能需要调整以确保对新国家的问责" | [7] | B | R2 |
| E8 | .su：已被 ISO 删除三十多年仍在根区 [8]；俄罗斯联邦法第 569-FZ 号（2025-12-29）自 2026-09-01 起要求 .ru/.рф/.su 登记人通过 ESIA 身份认证后才可注册/续费 [14] | [8][14] | B | R2 |
| E9 | DNS 劫持通常始于获取可修改 DNS 记录的账号凭据；Sea Turtle 战役影响至少 40 个组织、13 个国家，且包括注册商与注册局；CISA 发布 ED 19-01 | [12][13] | B | R4 |
| E10 | MFA 使被入侵风险下降 99.22%（泄露凭据情形下 98.56%），样本为 Azure AD 可疑活动账号 | [11] | B（适用性受限） | K1 |
| E11 | Google 报告约 70% 的故障来自对线上系统的变更 | [15] | C（单一机构） | R5 |
| E12 | ITIC 自报调查：>90% 大中型企业称每小时停机成本 >30 万美元 | [16] | C | 3.3 合理性检查 |
| E13 | **证据缺口**：未检索到 .io 声誉冲击或 SaaS 域名迁移成本的公开基准数据 | — | D | R3、R1a/R5 的 I |

---

## 5. 基线重评（无控制措施）

### 5.1 输入与来源（三角分布：最小，众数，最大）

| ID | 风险事件 | P（5 年） | I（% ARR） | 推导与等级 |
|---|---|---|---|---|
| R1a | **触发**：ISO 删除 IO 且 IANA 发出退役通知 | 0.135（见下条件链） | 0.3 / 1.0 / 3.0 | P 由 E6、E4 推导（C/D）；I 为有 ≥5 年提前期的**计划性迁移**成本（D，E13） |
| R1b | **损失**：.io 在 5 年内被移出根区，解析中断 | 0.0005 / 0.003 / 0.01 | 8 / 15 / 40 | 通知尚未发出且默认 5 年后移除，只有政策变更或注册局提前退出才可能（B）；I 为无替代域名的主命名空间丧失（C） |
| R2 | 注册局/注册商治理限制（资格、认证、转移、续费条件等） | 0.04 / 0.15 / 0.40 | 0.2 / 1.5 / 6.0 | E7、E8 提供机制和已发生案例；无 .io 基准（D） |
| R3 | 声誉冲击（出现经核实的公开批评并造成可观测的客户反应） | 0.03 / 0.12 / 0.40 | 0.1 / 0.6 / 3.0 | 证据缺口（E13，D）。用 KRI 代理：媒体提及、客户安全问卷条目、工单、情感监测 |
| R4 | 注册商或 DNS 账号被入侵导致域名劫持 | 0.01 / 0.05 / 0.15 | 2 / 7 / 20 | 威胁机制与规模见 E9；公司级基准无公开数据（D）。控制效果见 E10 |
| R5 | 迁移导致的重大服务中断（以执行迁移为条件） | 0.05 / 0.20 / 0.50（条件概率） | 0.3 / 1.5 / 6.0 | E11 为定性锚点（C），数值为判断（D）。发生概率 = P(迁移被执行) × 条件概率 |
| R6 | 迁移期间的钓鱼与品牌仿冒 | 0.05 / 0.20 / 0.50 | 0.2 / 1.0 / 4.0 | 判断（D） |
| R7 | 注册费/续费价格上涨 | 0.06 / 0.35 / 0.60 | 0.05 / 0.15 / 0.5 | 判断（D） |

**R1a 的条件链**：P(R1a) = A × B × C

| 因子 | 含义 | 区间 | 依据 |
|---|---|---|---|
| A | 5 年内条约生效且主权实际转移 | 0.25 / 0.45 / 0.70 | E6：条约未批准，法案失效，但双方仍在推进（C） |
| B | 转移后 ISO 删除或更改 IO 编码 | 0.25 / 0.50 / 0.75 | E4：ICANN 称"非必然"；无直接先例（D） |
| C | 在规划期内完成 ISO 变更并发出 IANA 通知 | 0.30 / 0.60 / 0.85 | 时间链判断（D） |

三个因子的众数乘积为 0.135，对应 L3。

### 5.2 结果

| ID | 模式值 E（速算） | **E 中位数（官方）** | P10–P90 | **官方评级** | V1.0 评级 | 变化说明 |
|---|---|---|---|---|---|---|
| R1a | 0.135 | **0.173** | 0.081–0.341 | Moderate | R1: High (10) | 拆分后为"被迫启动迁移"，影响为计划性成本 |
| R1b | 0.045 | **0.083** | 0.036–0.169 | Moderate（I5 尾部规则） | R1: High (10) | 概率远低于 V1.0 |
| R2 | 0.225 | **0.430** | 0.162–0.960 | **High** | High (12) | 上沿接近 Critical 阈值；.su 已出现真实案例 |
| R3 | 0.072 | **0.186** | 0.064–0.450 | Moderate | High (12) | 证据最弱，区间最宽 |
| R4 | 0.350 | **0.588** | 0.243–1.245 | **High**（上沿可达 Critical） | **Critical (15)** | 降级；仍是最大单项 |
| R5 | 0.041 | **0.071** | 0.025–0.176 | Moderate | **Critical (15)** | 降级：仅在触发迁移时发生 |
| R6 | 0.200 | **0.372** | 0.145–0.814 | **High** | High (12) | 同级 |
| R7 | 0.053 | **0.070** | 0.031–0.140 | Moderate | Moderate (9) | 同级 |
| **合计** | — | **2.236** | 1.543–3.144 | — | — | 5 年内平均约损失 ARR 的 2.2% |

读法：
- 基线下**没有 Critical**。R4 的 P90（1.245）和 R2 的 P90（0.960）接近或越过相邻阈值，因此应标注"评级区间"而不是单点评级。
- 模式值与中位数的差异来自三角分布的偏态；官方得分用中位数（3.5 第 4 条）。
- R6 在"档位中点速算"下为 High、在模式值下为 Moderate、在蒙特卡洛中位数下为 High：说明靠近阈值的风险应以蒙特卡洛结果和区间为准。

---

## 6. 策略比较（残余风险）

### 6.1 模型假设
- 基线之上，所有策略都**统一施加 K1：注册商/DNS/注册局账号强化（MFA、锁）**，它是不依赖策略的"无悔措施"。K1 效果取 E10 的 99.22%，按 B 级入账（CF=0.8），即 m_c ≈ 0.206；注册局锁等无实证效应量的措施**不入账**。
- 四个策略：A 接受并监控；B 立即迁移（12 个月内完成）；C 分阶段双域名（V1.0 推荐）；D 预备域名热待命（注册并配置、定期演练，但不双跑生产，由触发器切换）。
- 迁移被执行的概率：A = P(R1a)；B、C = 1；D = P(R1a ∪ R2)。
- 各策略的声称乘数、CF 和验证状态写在脚本的 STRAT 字典中（附录 A）：依赖降低类控制（R1a/R1b/R2）按"已演练"入账（CF=1.0），受 0.10 下限约束；B 对 R3 的降低和 C 对 R5 的降低因无实证效应量，按 D 级（CF=0.25）入账；负面效应全额计入（B：R5 条件概率 ×1.5、R6 ×1.5；C：R4 ×1.5、R6 ×1.5；D：R4 ×1.2）。
- 关键口径：**E 只衡量风险，不含实施成本与业务收益**，因此它只能替代 V1.0 决策矩阵里的"风险降低"一项。

### 6.2 总期望损失（H 内，% ARR）

| 策略 | 中位数 | P10–P90 | 相对基线降低 | 相对 A 的变化 |
|---|---|---|---|---|
| 基线（无控制） | 2.236 | 1.543–3.144 | — | — |
| A 接受并监控（含 K1） | 1.709 | 1.184–2.419 | 23.6% | — |
| B 立即迁移（含 K1） | 2.011 | 1.252–3.154 | 10.0% | +17.7% |
| C 分阶段双域名（含 K1） | 1.798 | 1.172–2.680 | 19.6% | +5.2% |
| **D 热待命（含 K1）** | **1.301** | 0.891–1.862 | **41.8%** | **−23.9%** |

配对比较（同一组随机抽样下，行策略总损失更低的概率）：

| | vs A | vs B | vs C | vs D |
|---|---|---|---|---|
| A | — | 0.698 | 0.592 | 0.010 |
| B | 0.302 | — | 0.108 | 0.013 |
| C | 0.408 | 0.892 | — | 0.006 |
| **D** | **0.990** | **0.987** | **0.994** | — |

### 6.3 分项（E 中位数，% ARR）

| 风险 | A | B | C | D |
|---|---|---|---|---|
| R1a 触发 | 0.173 | 0.017 | 0.017 | 0.052 |
| R1b 损失 | 0.083 | 0.008 | 0.008 | 0.025 |
| R2 治理限制 | 0.430 | 0.043 | 0.064 | 0.129 |
| R3 声誉 | 0.186 | 0.163 | 0.186 | 0.186 |
| R4 账号劫持（含 K1） | 0.121 | 0.121 | 0.182 | 0.146 |
| R5 迁移中断 | 0.071 | **0.838** | **0.516** | 0.165 |
| R6 钓鱼仿冒 | 0.371 | 0.557 | 0.557 | 0.371 |
| R7 价格上涨 | 0.070 | 0.070 | 0.070 | 0.070 |

### 6.4 灵敏度

| 情形 | A | B | C | D | 备注 |
|---|---|---|---|---|---|
| 入账 CF 减半 | 1.976 | 2.645 | 2.575 | 1.895 | D 优于 A 的概率 0.752；C 优于 A 的概率 0.041 |
| MFA 效应取 50%（K1） | 1.974 | 2.286 | 2.200 | 1.615 | 排序不变：D < A < C < B |

### 6.5 解读与边界
- **最稳健的发现是 K1**：R4 在基线为 0.588，加固后约 0.12（下降约 79%），且该效应量有大样本实证支持（等级 B）。在灵敏度分析中即使 MFA 效应只有 50%，排序也不变。
- **D 在所有测试情形下总损失最低**；但 D 与 A 的差距主要来自"预先准备使触发后的损失降低"，这一部分依赖"已演练"的验证状态。若不实际演练，CF 降为 0.5 或 0.2，差距会收窄。
- **C 并不比 A 更低风险**，原因是它确定性地引入迁移执行（P_mig=1）。这不否定 C 在"业务连续性""长期灵活性"上的价值，但这些价值**不在 E 内**；若继续推荐 C，应在报告中明确写出"C 的理由是连续性与灵活性，而不是更低的期望损失"。
- 结论依赖两个 D 级假设：P_mig 的设定和各策略的负面乘数。它们在 8 节列为主要有效性威胁。

---

## 7. 对 V1.0 报告的修改指引

| 位置 | 修改 |
|---|---|
| §4.2 方法 | 用 3.1–3.7 的概要替换"1–5 级 × 1–5 级"；引用 [1][2][3][5][6] |
| §4.3 风险登记 | 用 5.2 的表替换；R1 拆为 R1a/R1b；增加 P10–P90 与评级区间 |
| §5.4 决策矩阵 | "Risk reduction"一项改用 6.2 的相对 A 变化（或相对基线降低百分比），并说明成本与连续性是单独的准则 |
| §5 策略 | 增加 Strategy D（热待命），并说明 C 与 D 的取舍 |
| §6.3 | K1 的效应量引用 [11]，并写明适用性限制 |
| §2.1、§1.1 | 更新条约状态：未批准，英国落实法案已于 2026 年 4 月失效 [17][18][19]；仅作为"当前状态"，不要写成事实性预测 |
| §2.2 | 更新 .su：569-FZ 自 2026-09-01 生效 [14]，引用 Coordination Center 一手公告替换商业注册商页面；生效后的实施情况建议再核实 |
| §7.3 触发器 | 把"触发条件"对应到 R1a 的三个因子（条约批准、ISO 公告、IANA 通知），形成可监控的 KRI |
| §8 局限 | 加入本文第 8 节的有效性威胁 |

**可直接粘贴的 §4.2 英文段落：**

> Risk is scored as expected loss over a five-year horizon, E = P × I, where P is the probability that the event occurs at least once and I is the single-event loss as a percentage of annual recurring revenue (ARR). Probabilities and losses are classified on log-spaced bands to avoid the range compression and rank reversal that affect ordinal risk matrices [2], [3], and verbal probability terms are replaced by numeric ranges because such terms are interpreted inconsistently [4]. NIST SP 800-30 Rev. 1 frequency anchors [1] are extended at the low-frequency end, since almost all .io events fall below one occurrence per ten years. Each input is elicited as a triangular distribution whose minimum width depends on an evidence grade (A–D) [5]. Control effects are credited only in proportion to their evidence grade and verification status, and adverse side effects are credited in full. Ratings are taken from the median of 100,000 Monte Carlo draws with a fixed seed, and the 10th–90th percentile range is reported.

---

## 8. 有效性威胁与局限

1. **可复现 ≠ 已验证。** 罕见事件无法用历史结果回测；本体系只能做一致性与灵敏度检查。
2. **主要输入是判断（D 级）。** R2、R3、R5、R6、R7 的概率与全部损失区间无公开基准（E13）；等级规则只能让不确定性可见，不能使其消失。
3. **E10 的适用性。** 该效应量来自 Azure AD 账号，不是域名注册商账号；入账时仅按 B 级打 0.8 折，并做了 50% 情形灵敏度检验。
4. **E6、E8 的部分来源是二手报道。** 条约状态应在提交前对照英国议会条约记录和外交部公告再核对一次。
5. **独立性假设。** 总损失为各风险 E 之和，未建模风险间相关性（例如 R2 与 R1a 同源于条约生效）。相关性通常会加宽总损失的尾部。
6. **模型结构的影响。** 策略排序对"迁移是否被执行"的概率设定敏感；若 B/C 的迁移实际能分批进行且 R5 条件概率更低，C 的排序会上升。
7. **阈值属于风险偏好。** 若公司接受更高的期望损失，评级整体下移，策略排序不受影响。
8. **E 不含成本与收益。** 实施成本、品牌与业务连续性收益须在决策矩阵其它列中处理，避免双重计算。
9. **时效性。** 条约、ISO 与 IANA 状态会变化，建议按 3.8 第 12 步触发复评。

---

## 9. 参考文献（IEEE）

[1] Joint Task Force Transformation Initiative, *Guide for Conducting Risk Assessments*, NIST SP 800-30 Rev. 1, National Institute of Standards and Technology, Sep. 2012, doi: 10.6028/NIST.SP.800-30r1.

[2] L. A. Cox Jr., "What's wrong with risk matrices?," *Risk Analysis*, vol. 28, no. 2, pp. 497–512, Apr. 2008, doi: 10.1111/j.1539-6924.2008.01030.x.

[3] M. Krisper, "Problems with risk matrices using ordinal scales," arXiv:2103.05440, Mar. 2021. [Online]. Available: https://arxiv.org/abs/2103.05440

[4] D. V. Budescu, S. Broomell, and H.-H. Por, "Improving communication of uncertainty in the reports of the Intergovernmental Panel on Climate Change," *Psychological Science*, vol. 20, no. 3, pp. 299–308, 2009.

[5] D. W. Hubbard and R. Seiersen, *How to Measure Anything in Cybersecurity Risk*. Hoboken, NJ, USA: Wiley, 2016.

[6] *Risk management — Guidelines*, ISO 31000:2018, International Organization for Standardization, 2018.

[7] K. Davies, "The Chagos Archipelago and the .io domain," ICANN, Nov. 14, 2024. [Online]. Available: https://www.icann.org/en/blogs/details/the-chagos-archipelago-and-the-io-domain-14-11-2024-en. [Accessed: Nov. 29, 2026].

[8] K. Murphy, "Five times ICANN deleted a ccTLD, and what it means for .io," *Domain Incite*, Oct. 4, 2024. [Online]. Available: https://domainincite.com/tag/biot. [Accessed: Nov. 29, 2026].

[9] Internet Assigned Numbers Authority, "Removal of the .YU domain formerly representing Yugoslavia," Apr. 1, 2010. [Online]. Available: https://www.iana.org/reports/2010/yu-report-01apr2010.html. [Accessed: Nov. 29, 2026].

[10] ICANN ccNSO Retirement PDP Working Group, "Scenario: removal from assigned code elements," working document. [Online]. Available: https://community.icann.org/download/attachments/74581807/Scenario%20removal%20from%20assigned%20v02.pdf. [Accessed: Nov. 29, 2026].

[11] L. A. Meyer, S. Romero, G. Bertoli, T. Burt, A. Weinert, and J. M. Lavista Ferres, "How effective is multifactor authentication at deterring cyberattacks?," arXiv:2305.00945, May 2023. [Online]. Available: https://arxiv.org/abs/2305.00945

[12] Cybersecurity and Infrastructure Security Agency, "Mitigate DNS infrastructure tampering," Emergency Directive 19-01, Jan. 22, 2019. [Online]. Available: https://www.cisa.gov/resources-tools/resources/mitigate-dns-infrastructure-tampering. [Accessed: Nov. 29, 2026].

[13] "Nation-state hacker group hijacking DNS to redirect email, web traffic," *Dark Reading*, 2019 (reporting Cisco Talos on the "Sea Turtle" campaign). [Online]. Available: https://www.darkreading.com/attacks-breaches/nation-state-hacker-group-hijacking-dns-to-redirect-email-web-traffic/d/d-id/1334462. [Accessed: Nov. 29, 2026].

[14] Coordination Center for TLD .RU/.РФ, news on Federal Law No. 569-FZ of Dec. 29, 2025 (mandatory registrant identification via ESIA, effective Sep. 1, 2026). [Online]. Available: https://cctld.ru/en/media/news/kc/40135/. [Accessed: Nov. 29, 2026].

[15] B. Beyer, C. Jones, J. Petoff, and N. R. Murphy, Eds., *Site Reliability Engineering: How Google Runs Production Systems*. Sebastopol, CA, USA: O'Reilly Media, 2016.

[16] ITIC, "ITIC 2024 hourly cost of downtime survey results," Information Technology Intelligence Consulting, 2024. [Online]. Available: https://itic-corp.com/itic-2024-hourly-cost-of-downtime-report/. [Accessed: Nov. 29, 2026].

[17] UK Parliament, "2025 treaty on the British Indian Ocean Territory/Chagos Archipelago," House of Commons Library, 2025. [Online]. Available: https://commonslibrary.parliament.uk/research-briefings/cbp-10273/. [Accessed: Nov. 29, 2026].

[18] "Mauritius and UK set year-end Chagos plan," *The Rio Times*, Nov. 2026. [Online]. Available: https://www.riotimesonline.com/mauritius-uk-set-year-end-chagos-plan-2026/. [Accessed: Nov. 29, 2026].

[19] "Standing firm on Chagos," *Mauritius Times*, Nov. 2026. [Online]. Available: https://www.mauritiustimes.com/mt/standing-firm-on-chagos/. [Accessed: Nov. 29, 2026].

> 提交前建议：对 [8]、[10] 改用 IANA/ICANN 的一手页面再核对一遍日期；[13]、[18]、[19] 为新闻来源，仅作为 C 级证据使用。

---

## 附录 A · 评分脚本（`score_model.py`，仅依赖 numpy）

SHA-256：`f49618adde0631ff011268568e80a08d837f0cfbdd029e86fad8d46958a59e92`
运行：`python3 score_model.py`（随机种子 20261129，N = 100,000）。把代码块保存为同名文件即可复现。

```python
#!/usr/bin/env python3
"""
CP5408 A2 - .io domain risk scoring model (reproducible).
Run:  python3 score_model.py          (stdlib + numpy only)
Seed fixed -> identical output on every run.
Units: P = probability over horizon H (5 y); I = single-event loss, % of ARR;
       E = P x I = expected loss over H, % of ARR.
"""
import numpy as np

SEED, N = 20261129, 100_000
rng = np.random.default_rng(SEED)

def tri(lo, mode, hi, n=None):
    return rng.triangular(lo, mode, hi, n if n else N)

# ---------- 1. Band tables (Section 3 of the standard) ----------
L_BANDS = [("L1", 0.00, 0.01, 0.005), ("L2", 0.01, 0.05, 0.022), ("L3", 0.05, 0.20, 0.10),
           ("L4", 0.20, 0.50, 0.316), ("L5", 0.50, 1.00, 0.70)]
I_BANDS = [("I1", 0.0, 0.1, 0.05), ("I2", 0.1, 0.5, 0.22), ("I3", 0.5, 2.0, 1.0),
           ("I4", 2.0, 8.0, 4.0), ("I5", 8.0, 100.0, 15.0)]
E_RATING = [(0.05, "Low"), (0.25, "Moderate"), (1.0, "High"), (1e9, "Critical")]

def band(x, table):
    for name, lo, hi, _ in table:
        if x < hi: return name
    return table[-1][0]
def rating(e):
    for thr, name in E_RATING:
        if e < thr: return name

# ---------- 2. Evidence-credit rule (Section 3.7) ----------
CF_EVIDENCE = {"A": 1.0, "B": 0.8, "C": 0.5, "D": 0.25}
CF_VERIFY   = {"exercised": 1.0, "implemented": 0.5, "planned": 0.2}
FLOOR = 0.10   # no control may claim more than a 90 % reduction
def credited(m_claimed, cf):
    """benefits (m<1) are discounted & floored; harms (m>1) applied in full."""
    if m_claimed >= 1.0: return m_claimed
    return max(FLOOR, 1.0 - cf * (1.0 - m_claimed))

# ---------- 3. Baseline inputs: (min, mode, max) ----------
INP = {
 "R1a_A": (0.25, 0.45, 0.70), "R1a_B": (0.25, 0.50, 0.75), "R1a_C": (0.30, 0.60, 0.85),
 "R1a_I": (0.3, 1.0, 3.0),
 "R1b_P": (0.0005, 0.003, 0.01), "R1b_I": (8, 15, 40),
 "R2_P": (0.04, 0.15, 0.40),  "R2_I": (0.2, 1.5, 6.0),
 "R3_P": (0.03, 0.12, 0.40),  "R3_I": (0.1, 0.6, 3.0),
 "R4_P": (0.01, 0.05, 0.15),  "R4_I": (2.0, 7.0, 20.0),
 "R5_Pd": (0.05, 0.20, 0.50), "R5_I": (0.3, 1.5, 6.0),
 "R6_P": (0.05, 0.20, 0.50),  "R6_I": (0.2, 1.0, 4.0),
 "R7_P": (0.06, 0.35, 0.60),  "R7_I": (0.05, 0.15, 0.5),
}
def draw(k): return tri(*INP[k])
def mode(k):  return INP[k][1]

# ---------- 4. Strategy modifiers (claimed multipliers, basis, credit) ----------
# (risk, 'P' or 'I', claimed m, credit factor)
K1_MFA = 1 - 0.9922      # Meyer et al. 2023 (Microsoft): MFA cuts compromise risk by 99.22 %
STRAT = {
 "A": dict(mig="trigger",
           mods={}),
 "B": dict(mig="certain",
           mods={("R1a","I"):(0.05,CF_VERIFY["exercised"]), ("R1b","I"):(0.02,CF_VERIFY["exercised"]),
                 ("R2","I"):(0.05,CF_VERIFY["exercised"]),  ("R3","P"):(0.5,CF_EVIDENCE["D"]),
                 ("R5","Pd"):(1.5,1.0), ("R6","P"):(1.5,1.0)}),
 "C": dict(mig="certain",
           mods={("R1a","I"):(0.10,CF_VERIFY["exercised"]), ("R1b","I"):(0.10,CF_VERIFY["exercised"]),
                 ("R2","I"):(0.15,CF_VERIFY["exercised"]),  ("R5","Pd"):(0.7,CF_EVIDENCE["D"]),
                 ("R4","P"):(1.5,1.0), ("R6","P"):(1.5,1.0)}),
 "D": dict(mig="trigger_or_R2",
           mods={("R1a","I"):(0.30,CF_VERIFY["exercised"]), ("R1b","I"):(0.30,CF_VERIFY["exercised"]),
                 ("R2","I"):(0.30,CF_VERIFY["exercised"]),  ("R4","P"):(1.2,1.0)}),
}
def mult(strat, risk, kind, verify_scale=1.0):
    m = STRAT[strat]["mods"].get((risk, kind))
    if m is None: return 1.0
    claimed, cf = m
    return credited(claimed, cf * verify_scale)

def run(strat=None, hardening=True, credit_scale=1.0, mfa_claim=K1_MFA, n=N):
    """Return dict risk -> E samples (% ARR over H). strat None = inherent baseline.
    The RNG is re-seeded on every call, so all strategies use IDENTICAL random draws
    (common random numbers) and can be compared pairwise."""
    global rng
    rng = np.random.default_rng(SEED)
    s = strat or "A"
    f = (lambda r, k: mult(s, r, k, credit_scale)) if strat else (lambda r, k: 1.0)
    P1a = draw("R1a_A") * draw("R1a_B") * draw("R1a_C")
    P2  = draw("R2_P") * f("R2","P")
    out = {}
    out["R1a"] = P1a * draw("R1a_I") * f("R1a","I")
    out["R1b"] = draw("R1b_P") * draw("R1b_I") * f("R1b","I")
    out["R2"]  = P2 * draw("R2_I") * f("R2","I")
    out["R3"]  = draw("R3_P") * f("R3","P") * draw("R3_I")
    k1 = credited(mfa_claim, CF_EVIDENCE["B"] * credit_scale) if (strat and hardening) else 1.0
    out["R4"]  = draw("R4_P") * f("R4","P") * k1 * draw("R4_I")
    mig = {"trigger": P1a, "certain": np.ones(N),
           "trigger_or_R2": P1a + P2 - P1a * P2}[STRAT[s]["mig"]]
    out["R5"]  = mig * draw("R5_Pd") * f("R5","Pd") * draw("R5_I")
    out["R6"]  = draw("R6_P") * f("R6","P") * draw("R6_I")
    out["R7"]  = draw("R7_P") * draw("R7_I")
    return out

def summarize(d):
    rows = {}
    for r, e in d.items():
        rows[r] = (np.median(e), np.percentile(e, 10), np.percentile(e, 90), np.mean(e))
    return rows

def card():
    """Deterministic scoring card (mode values) for baseline."""
    p1a = INP["R1a_A"][1] * INP["R1a_B"][1] * INP["R1a_C"][1]
    P = {"R1a": p1a, "R1b": mode("R1b_P"), "R2": mode("R2_P"), "R3": mode("R3_P"),
         "R4": mode("R4_P"), "R5": mode("R5_Pd") * p1a, "R6": mode("R6_P"), "R7": mode("R7_P")}
    I = {"R1a": mode("R1a_I"), "R1b": mode("R1b_I"), "R2": mode("R2_I"), "R3": mode("R3_I"),
         "R4": mode("R4_I"), "R5": mode("R5_I"), "R6": mode("R6_I"), "R7": mode("R7_I")}
    return P, I

if __name__ == "__main__":
    P, I = card()
    print("== Baseline scoring card (mode values; inherent, no controls) ==")
    print(f"{'ID':4} {'P(5y)':>7} {'L':>3} {'I(%ARR)':>8} {'I':>3} {'E=PxI':>8}  Rating  (band-midpoint E)")
    for r in P:
        lb, ib = band(P[r], L_BANDS), band(I[r], I_BANDS)
        lm = [x[3] for x in L_BANDS if x[0]==lb][0]; im = [x[3] for x in I_BANDS if x[0]==ib][0]
        e = P[r]*I[r]; eb = lm*im
        tail = " [tail rule->>=Moderate]" if ib=="I5" else ""
        print(f"{r:4} {P[r]:7.4f} {lb:>3} {I[r]:8.2f} {ib:>3} {e:8.4f}  {rating(e):8} (band E={eb:.4f}, {rating(eb)}){tail}")
    print("\n== Monte-Carlo (N=%d, seed=%d): E %%ARR over 5y, median [P10-P90] ==" % (N, SEED))
    base = summarize(run(None))
    for r,(m,lo,hi,mean) in base.items():
        print(f"{r:4} {m:8.4f} [{lo:8.4f}-{hi:8.4f}]  {rating(m)}")
    tot = sum(run(None).values())
    print(f"TOTAL baseline: median {np.median(tot):.3f}  P10-P90 [{np.percentile(tot,10):.3f}-{np.percentile(tot,90):.3f}]  mean {tot.mean():.3f}")
    print("\n== Strategy comparison (K1 hardening applied to all; mean/median total E, %ARR over 5y) ==")
    for scale, label in [(1.0, "credit as specified"), (0.5, "credit halved")]:
        print(f"-- {label}")
        res = {}
        for s in "ABCD":
            t = sum(run(s, credit_scale=scale).values()); res[s] = t
            print(f"  {s}: median {np.median(t):6.3f}  P10-P90 [{np.percentile(t,10):6.3f}-{np.percentile(t,90):6.3f}]  mean {t.mean():6.3f}")
    print("\n-- risk reduction vs inherent baseline (median totals)")
    b = np.median(sum(run(None).values()))
    for s_ in "ABCD":
        print(f"   {s_}: {100*(b-np.median(sum(run(s_).values())))/b:5.1f} %")
    print("\n-- paired comparison (common random numbers): P(row has lower total E than col)")
    T = {s_: sum(run(s_).values()) for s_ in "ABCD"}
    for a in "ABCD":
        print("  ", a, {b: round(float(np.mean(T[a] < T[b])), 3) for b in "ABCD" if b != a})
    T5 = {s_: sum(run(s_, credit_scale=0.5).values()) for s_ in "ABCD"}
    print("   credit halved: P(D<A)=%.3f P(D<C)=%.3f P(C<A)=%.3f P(B<A)=%.3f" % (
        np.mean(T5["D"]<T5["A"]), np.mean(T5["D"]<T5["C"]), np.mean(T5["C"]<T5["A"]), np.mean(T5["B"]<T5["A"])))
    print("\n-- per-risk medians by strategy (credit as specified)")
    for s in "ABCD":
        d = summarize(run(s))
        print(s, {r: round(float(v[0]),3) for r,v in d.items()})
    print("\n-- sensitivity: MFA claim 0.50 instead of 0.9922 (R4 only)")
    for s in "ABCD":
        t = sum(run(s, mfa_claim=0.5).values()); print(f"  {s}: median {np.median(t):.3f} mean {t.mean():.3f}")

    print("\n== Range-width rule check (final P and I, max/min ratio vs grade minimum) ==")
    MINR = {"A": 2, "B": 3, "C": 5, "D": 10}
    chk = {"R1a P": (0.25*0.25*0.30, 0.70*0.75*0.85, "D"), "R1a I": (*INP["R1a_I"][::2], "D"),
           "R1b P": (INP["R1b_P"][0], INP["R1b_P"][2], "B"), "R1b I": (INP["R1b_I"][0], INP["R1b_I"][2], "C"),
           "R2 P": (INP["R2_P"][0], INP["R2_P"][2], "D"), "R3 P": (INP["R3_P"][0], INP["R3_P"][2], "D"),
           "R4 P": (INP["R4_P"][0], INP["R4_P"][2], "D"), "R5 Pd": (INP["R5_Pd"][0], INP["R5_Pd"][2], "D"),
           "R6 P": (INP["R6_P"][0], INP["R6_P"][2], "D"), "R7 P": (INP["R7_P"][0], INP["R7_P"][2], "D")}
    for k, (lo, hi, g) in chk.items():
        print(f"   {k:7} ratio {hi/lo:6.1f}  grade {g} (min {MINR[g]})  {'OK' if hi/lo >= MINR[g] else 'FAIL'}")
```

## 附录 B · 预期输出（与脚本逐行比对）

```text
== Baseline scoring card (mode values; inherent, no controls) ==
ID     P(5y)   L  I(%ARR)   I    E=PxI  Rating  (band-midpoint E)
R1a   0.1350  L3     1.00  I3   0.1350  Moderate (band E=0.1000, Moderate)
R1b   0.0030  L1    15.00  I5   0.0450  Low      (band E=0.0750, Moderate) [tail rule->>=Moderate]
R2    0.1500  L3     1.50  I3   0.2250  Moderate (band E=0.1000, Moderate)
R3    0.1200  L3     0.60  I3   0.0720  Moderate (band E=0.1000, Moderate)
R4    0.0500  L3     7.00  I4   0.3500  High     (band E=0.4000, High)
R5    0.0270  L2     1.50  I3   0.0405  Low      (band E=0.0220, Low)
R6    0.2000  L4     1.00  I3   0.2000  Moderate (band E=0.3160, High)
R7    0.3500  L4     0.15  I2   0.0525  Moderate (band E=0.0695, Moderate)

== Monte-Carlo (N=100000, seed=20261129): E %ARR over 5y, median [P10-P90] ==
R1a    0.1730 [  0.0805-  0.3413]  Moderate
R1b    0.0832 [  0.0360-  0.1687]  Moderate
R2     0.4299 [  0.1618-  0.9602]  High
R3     0.1859 [  0.0643-  0.4503]  Moderate
R4     0.5882 [  0.2428-  1.2454]  High
R5     0.0710 [  0.0251-  0.1763]  Moderate
R6     0.3715 [  0.1454-  0.8136]  High
R7     0.0702 [  0.0307-  0.1396]  Moderate
TOTAL baseline: median 2.236  P10-P90 [1.543-3.144]  mean 2.301

== Strategy comparison (K1 hardening applied to all; mean/median total E, %ARR over 5y) ==
-- credit as specified
  A: median  1.709  P10-P90 [ 1.184- 2.419]  mean  1.763
  B: median  2.011  P10-P90 [ 1.252- 3.154]  mean  2.124
  C: median  1.798  P10-P90 [ 1.172- 2.680]  mean  1.873
  D: median  1.301  P10-P90 [ 0.891- 1.862]  mean  1.345
-- credit halved
  A: median  1.976  P10-P90 [ 1.381- 2.752]  mean  2.032
  B: median  2.645  P10-P90 [ 1.786- 3.839]  mean  2.744
  C: median  2.575  P10-P90 [ 1.773- 3.613]  mean  2.646
  D: median  1.895  P10-P90 [ 1.317- 2.641]  mean  1.946

-- risk reduction vs inherent baseline (median totals)
   A:  23.6 %
   B:  10.0 %
   C:  19.6 %
   D:  41.8 %

-- paired comparison (common random numbers): P(row has lower total E than col)
   A {'B': 0.698, 'C': 0.592, 'D': 0.01}
   B {'A': 0.302, 'C': 0.108, 'D': 0.013}
   C {'A': 0.408, 'B': 0.892, 'D': 0.006}
   D {'A': 0.99, 'B': 0.987, 'C': 0.994}
   credit halved: P(D<A)=0.752 P(D<C)=1.000 P(C<A)=0.041 P(B<A)=0.075

-- per-risk medians by strategy (credit as specified)
A {'R1a': 0.173, 'R1b': 0.083, 'R2': 0.43, 'R3': 0.186, 'R4': 0.121, 'R5': 0.071, 'R6': 0.371, 'R7': 0.07}
B {'R1a': 0.017, 'R1b': 0.008, 'R2': 0.043, 'R3': 0.163, 'R4': 0.121, 'R5': 0.838, 'R6': 0.557, 'R7': 0.07}
C {'R1a': 0.017, 'R1b': 0.008, 'R2': 0.064, 'R3': 0.186, 'R4': 0.182, 'R5': 0.516, 'R6': 0.557, 'R7': 0.07}
D {'R1a': 0.052, 'R1b': 0.025, 'R2': 0.129, 'R3': 0.186, 'R4': 0.146, 'R5': 0.165, 'R6': 0.371, 'R7': 0.07}

-- sensitivity: MFA claim 0.50 instead of 0.9922 (R4 only)
  A: median 1.974 mean 2.030
  B: median 2.286 mean 2.391
  C: median 2.200 mean 2.274
  D: median 1.615 mean 1.665

== Range-width rule check (final P and I, max/min ratio vs grade minimum) ==
   R1a P   ratio   23.8  grade D (min 10)  OK
   R1a I   ratio   10.0  grade D (min 10)  OK
   R1b P   ratio   20.0  grade B (min 3)  OK
   R1b I   ratio    5.0  grade C (min 5)  OK
   R2 P    ratio   10.0  grade D (min 10)  OK
   R3 P    ratio   13.3  grade D (min 10)  OK
   R4 P    ratio   15.0  grade D (min 10)  OK
   R5 Pd   ratio   10.0  grade D (min 10)  OK
   R6 P    ratio   10.0  grade D (min 10)  OK
   R7 P    ratio   10.0  grade D (min 10)  OK
```

> 说明：脚本在每次 `run()` 开头重设随机种子，所有策略使用相同的随机抽样（common random numbers），因此配对概率是同一组世界状态下的直接比较。
