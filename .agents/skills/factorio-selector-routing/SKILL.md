---
name: factorio-selector-routing
description: Use Factorio selector combinators for ranked signal selection, input counting, random routing, item stack sizes, rocket payloads, time and quality-aware filtering. Check available modes against version and mods first.
---

# Selector 选择器与元数据路由

用于从多信号中选一项/一组，或读取物品元数据。来源：[Selector combinator](https://wiki.factorio.com/Selector_combinator)，版本归属见 [索引](../factorio-circuit-signals/references/catalog.md)。文档方案，未在当前存档搭建验证。

## 选模式，不先造复杂电路

| 意图 | 模式与关键边界 |
| --- | --- |
| 最大缺额/最小库存候选 | Select input；先按需要剔除零/负项，按值升降序 |
| 候选种类数 | Count inputs；计通道数量，不是物品数量之和 |
| 随机挑选 | Random input；配置保持的游戏 tick 数，输入消失也需测试 |
| 将件数换算为箱/车需求 | Stack size；输出物品叠加上限，不使用输入数量作为乘数 |
| 火箭满载件数 | Rocket capacity；不接受的流体/虚拟信号不会变成有效物品 |
| 品质筛选/转移/选最高最低 | 检查 Quality/Space Age 模式是否启用；不同品质是不同信号 |
| 世界/昼夜时钟 | Time；确认版本，输出信号、所在表面和昼夜长度 |

索引从 0 开始。多个信号时越界一般无输出，但只有一个输入的例外会直接通过，不能把越界当作可靠停机。相等值的排序不要当作业务优先级；先设独立优先码或锁存当前选择。

2.1.21 增加索引比较器和 Quality select，2.1.7 增加 Time；Space Age/Quality 可用模式与基础游戏不同。按实时界面/API 核对能力，不把网页模式列表全认为当前已解锁。

## 应用流程

先将缺额 D=T-S 过滤到正值，再 Selector 选最大缺额；需要稳定加工时将选择 [锁存](../factorio-circuit-memory/SKILL.md)，不要每 tick 换配方。叠加上限换算应另设算术器，向上取整 `ceil(items/stack_size)`，不是 Selector 自动给出箱数。

Quality transfer 只改变电路信号的品质标签，不会升级库存实体。指定的输入和目标信号必须实际存在；只改变信号后还需真实生产线实现对应物品。

## 验收

至少测 3 个不同值、相等值、负值、0 通道、单通道及越界索引；Count inputs 例如 5 件铁+100 件铜应输出 2。Stack size 和 Rocket capacity 分别对物品、液体、虚拟信号测试。随机模式测保持时间，不把随机公平当作确定性供给保证。Time 信号跨天、换表面及长时间运行时检查单位和整数溢出。
