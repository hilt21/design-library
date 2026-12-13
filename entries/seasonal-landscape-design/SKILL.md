---
name: seasonal-landscape-design
description: Design, compare, refine and review temporary thematic horticultural displays for park entrances, plazas, commercial spaces, festivals and cultural events. Use when a brief involves seasonal flowers, living plants, floral beds, themed sculptures, lanterns, public-space installations, planting plans, concept renderings or production handoff. 支持节庆花坛、园艺景观、生肖造型、城市氛围布置、植物配置及施工可行性审核。
metadata:
  version: '0.1.0'
  language: zh-CN
---
# Seasonal Landscape Design

## 目标与权限
将节庆文化、场地、空间构图、活植物、造型道具与安装运营整合成可验证的方案。默认交付概念设计及深化输入；不得把效果图当作施工图，不得凭图推断真实尺寸、植物品种、承载力、材料强度或合规性。不得自行发布、采购或批准施工。

## 选择任务模式
- 概念设计：执行 G0–G3，提供差异明确的方案与推荐；可生成效果图，但需明确假设。
- 深化设计：执行 G0–G5，使用经确认的场地尺寸、植物供应和制造接口；交付协调图及待验证事项。
- 审核：按 G0–G5 检查现有方案，对不可见项标为 unknown；使用独立审查规则，不用美感分数掩盖安全缺陷。
- 参考图复用：先分离图像事实、设计推断、可迁移模式和不可推断参数，再应用于新场地。

## 阶段边界（Design Library）
遵循调用方指定的阶段和权限：`landscape-concept` 交付 G0–G3 的概念与视觉方案，`landscape-detail` 交付深化协调与制造输入，`landscape-review` 仅审核，`image-generation` 按锁定方案生成图像。只有用户明确要求且宿主具备相应能力时才执行生图或其他外部动作；方案阶段不得自行进入生成、制造或发布阶段。

## 工作流与质量门
### G0 场地与任务书
收集节庆主题、地域文化、目标游客、场地照片（正面、左右、背面）、尺度或实测平面、布置边界、既有建筑/树木/标识、主入口与应急/无障碍路径、视点、日期与展示期、气候、预算、维护、制造/运输能力、供水供电、场地保护及当地审批要求。使用 [任务书模板](assets/design-brief.md)。缺少数据时用待确认事项继续概念阶段；禁止伪造测量值。若施工安全、植物适应性或通行条件未知，阻断相应深化/施工批准。

### G1 主题与空间概念
用一句话描述体验目标；提取文化符号、情绪、造型语言、植物寓意和材料语言。默认给出 3 个差异明确的方向（任务只需一个时可减少），例如轴线仪式感、流动叙事、植物主导。每个方向说明主景、辅景、背景、色彩、占地、相对成本和主要风险。使用 [设计原则](references/design-principles.md)。

### G2 空间与植物方案
先划定禁占区、通行和拍摄区域，再布置景观。建立主视点、斜向及背面视点；定义轮廓、正负空间、前中后景与色彩优先级。采用植物角色矩阵：骨架、群植体量、季节色块、质感过渡、边缘覆盖、点睛。逐区列出候选植物、拉丁名（确认后）、高度/冠幅、观赏期、光照/低温/水分要求、数量计算依据、供货状态、替代品与维护。详见 [植物与生命周期](references/planting-and-production.md)。不得把未经验证的温室植物直接用于露天冬季方案。

### G3 视觉交付
先交付平面构图或气泡图、立面层次及设计 token，然后才制作效果图。图像应保留真实建筑、地坪、树木、通行口与视角；锁定主造型 ID、数量、材质、配色及位置关系。正视、左右斜视、必要时侧背视使用同一布局；概念生成图不具有测量效力。夜景仅在有夜间需求时生成。文字需单独校对并建议后期排版。用 [交付模板](assets/deliverable.md) 记录图像版本和假设。严禁把 AI 自动补全的背面当作已验证几何。

### G4 深化与制造接口
确认测绘平面、剖立面、标高、道具边界和连接位置、植物分区与数量、供电供水、运输/起吊/装配方案、结构计算所需荷载及工况、现场保护、BOM 和成本。把视觉模型、制造模型、承重结构与外观饰面区分开。三轴 CNC 仅用于可达外表面或经批准的分块/翻面工艺；泡沫造型与灯笼/金属骨架/种植型立体花坛分别建造，需核实材料与工艺。设计涉及公共安全时转交具资质专业人员及业主确认。

### G5 独立审核、运营与拆除
使用 [审核规则](references/review-and-safety.md)。先检查安全硬门，再按 0–4 评价九项美学与交付质量。输出 Pass / Revise / Blocked，附证据、整改责任、复核方法；仅概念级通过时必须标明。安装、巡检、浇灌、换花、恶劣天气停用/隔离、拆除与材料回收必须有计划。无证据不得标记已验证。

## 输出规则
每轮输出最小充分内容：任务范围；事实/假设/未知；推荐方案与决策理由；平面/立面/视点或图像；植物与道具清单；质量门结果；下一步验证。关键元素使用稳定 ID（如 P-01、S-01、Z-01）。用户只要求概念时不要虚构施工细节或精确报价。

## 按需加载
- [设计原则与模式库](references/design-principles.md)
- [植物、制造与维护](references/planting-and-production.md)
- [审核、安全与评分](references/review-and-safety.md)
- [行业来源与适用性](references/sources.md)
- [羊年公园入口参考案例](references/goat-year-case.md)
- [任务书模板](assets/design-brief.md) / [交付模板](assets/deliverable.md)
- [回归测试案例](evals/cases.md)
