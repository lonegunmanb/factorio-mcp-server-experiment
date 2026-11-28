---
name: factorio-main-bus-planning
description: Plan a Factorio main bus around medium and long term production goals, material choices, belt groups, expansion space and migration to rail or robots. Use before laying out or substantially widening a resource bus.
license: CC-BY-NC-SA-3.0
---

# 资源总线规划、选材与分期建设

将中远期生产规划转换为可扩建的物料走廊。基于用户指定的 [Wiki 教程，修订 213807](https://wiki.factorio.com/index.php?title=Tutorial:Main_bus/zh&oldid=213807)，经中文重组和补充核验边界；不是当前存档已施工方案。来源、许可与旧文纠偏见 [资料说明](references/source-notes.md)。

## 先定需求，再定总线

- 读取当前版本、模组、真实配方与科技、矿冶持续供给、地形、已有产线和防线。复核当前止损、中期无人机补弹维修、远期工业化与火箭的依赖顺序；不能为远期总线搬迁推迟当前防御闭环。
- 按阶段列出物料、来源、消费模块、需求量或区间、带宽、补料位置、扩展接口和触发条件。区分确认需求与远期假设；对比保留现状、旁路、预留走廊和局部改造，不默认重建整厂。
- 大量常用的铁板、铜板、钢、电子电路可作为候选；先进电路、处理器、塑料、电池、石料、硫磺等按实际消费者决定。教程清单是候选，不是开局必须全部铺设的规格。
- 比较“集中生产后上总线”和“消费端就地生产”：例如铜缆通常适合靠近消费者制造，避免将膨胀后的中间品长距离运输。齿轮等是否集中，按真实配方、运输体积、共享需求和占地计算；不能照搬旧文的固定压缩比例。
- 水、硫酸、润滑油等若确有沿线需求，可预留独立管道走廊；不要把流体吞吐当作皮带容量，具体设计用 [流体工程](../factorio-fluid-engineering/SKILL.md)。

## 空间与分期

- 教程以四带为组、组间至少留两格，并建议生产模块间留出可扩展走廊；这是布局起点，地下带跨度、穿越方式、机械臂与电杆位置要按当前原型和现场复核。不能把“4+2”误作所有等级的硬性法则。
- 宽度未定时，可先沿一侧布置生产模块，另一侧预留新增物料和补料入口；核对河湖、矿区、铁路、防线通道和建设机器人可达性。已有双侧产线可比较旁路和局部重排。
- 用规划标记或虚影表达尚未需要的带道，避免提前投入大量皮带及昂贵在途库存。区分预留宽度、已铺设容量与已供满容量。
- 远期大宗吞吐可由铁路供给分区总线，低量多品种可比较机器人；总线、铁路和机器人可共存，不把解锁机器人视为全面拆总线的理由。按需使用 [铁路](../factorio-railway-automation/SKILL.md) 或 [物流自动化](../factorio-logistic-automation/SKILL.md)。

## 交付与核验

输出分阶段物料表、空间/接口方案、瓶颈依据，以及“现在调整 / 预留后调整 / 暂不调整”的结论。具体分流复用 [分流技能及原文蓝图](../factorio-main-bus-branching/SKILL.md)，产能核算用 [吞吐诊断](../factorio-main-bus-throughput/SKILL.md)。

现场施工仍遵守项目暂停、蓝图查询、保存与真实材料规则。验收分别记录：预留是否可施工、真实物料是否持续到达目标消费者、后续扩展是否会切断关键防御供给。尚未实施时只称规划完成。
