# Factorio 自动化技能索引与资料归属

这组技能由用户提供的官方 Wiki 页面拆分、改写，并补充执行前提、失败边界和验收方法。已读页面见下表；未在当前存档搭建的电路/机器人/铁路不宣称现场验证。实际运行时配方、科技、模组与 API 优先。

## 按意图选择

| 意图 | 技能 |
| --- | --- |
| 接线、信号、通配符、门控和信号开关 | [电路基础](../../factorio-circuit-signals/SKILL.md) |
| 算术/常量/判断器的具体设置 | [组合器配置](../../factorio-combinator-configuration/SKILL.md) |
| 排序、计种类、堆叠、品质和时间 | [Selector](../../factorio-selector-routing/SKILL.md) |
| 保存状态、RS/SR、采样、滞回和翻转 | [记忆与锁存](../../factorio-circuit-memory/SKILL.md) |
| 定时、边沿、单次事件和脉冲计数 | [时序](../../factorio-circuit-timing/SKILL.md) |
| 限产、均衡装箱、混合补给和比例生产 | [库存控制](../../factorio-circuit-inventory/SKILL.md) |
| 混合循环带投料、计数和恢复 | [寿司带](../../factorio-circuit-sushi/SKILL.md) |
| 重轻油裂解和润滑油储备 | [油品控制](../../factorio-circuit-oil/SKILL.md) |
| 备用电、按需核能投料和铀储备 | [电力控制](../../factorio-circuit-power/SKILL.md) |
| 车站限车、库存派车和道口 | [铁路电路](../../factorio-circuit-rail/SKILL.md) |
| 状态灯、RGB、数码与矩阵显示 | [显示](../../factorio-circuit-displays/SKILL.md) |
| 按需求轮换配方和余料回收 | [动态配方](../../factorio-circuit-recipes/SKILL.md) |
| 轨道、区块、行程、中断和 No path | [自动铁路](../../factorio-railway-automation/SKILL.md) |
| 电杆/变电站覆盖、分网与供电余量 | [电网分配](../../factorio-electric-distribution/SKILL.md) |
| 水汽油管路、泵、流体温度与吞吐 | [流体工程](../../factorio-fluid-engineering/SKILL.md) |
| 机器人网络、请求、建材和蓝图施工 | [物流自动化](../../factorio-logistic-automation/SKILL.md) |
| 蒸汽、太阳能、核能和扩展发电链 | [发电生产](../../factorio-power-production/SKILL.md) |
| 模块、产能、电耗、污染与回本 | [模块优化](../../factorio-module-optimization/SKILL.md) |
| 资源总线选材、分组、空间与中远期规划 | [总线规划](../../factorio-main-bus-planning/SKILL.md) |
| 总线取料、分流优先级、半带与教程蓝图 | [总线分流](../../factorio-main-bus-branching/SKILL.md) |
| 假总线、末端缺料、持续吞吐与分期扩建 | [总线吞吐](../../factorio-main-bus-throughput/SKILL.md) |

按任务加载对应专题技能，不要每次操作把整组全文读入。旧有工业化、玩家操作与蓝图提取技能继续负责既有现场流程。

## 共同执行边界

- 施工前先检查运行时、查高 Favorites 适用蓝图、保存；正常制作与库存扣料，不免费生成材料/科技。
- 文档检查、离线逻辑测试和实际游戏验证分开记录。用户暂停主线时，整理文件不恢复建造；用户恢复后仍先读取现场状态。
- 优先持续的物料/能源闭环；新状态机只有确有需要时才加，不用复杂电路替代缺原料、断带、错误泵向或不足电力。
- 对图中才有的信息，技能保留原图入口和复刻条件，不凭缺失文字捏造线缆或声称完全等价。

## 主来源与版本快照

来源为 Factorio Wiki contributors，修订号来自实际读取页面。链接使用永久修订页，便于复核；部署时另查当前版本是否变化。

| 页面 | 修订号 | 主要落点 |
| --- | --- | --- |
| [Circuit network cookbook](https://wiki.factorio.com/index.php?title=Tutorial:Circuit_network_cookbook&oldid=220086) | 220086 | 库存、寿司、油、电、铁路、显示、配方与锁存 |
| [Combinator tutorial](https://wiki.factorio.com/index.php?title=Tutorial:Combinator_tutorial&oldid=219856) | 219856 | 通配符、隔离、记忆、时钟、计数、向量字典 |
| [Arithmetic combinator](https://wiki.factorio.com/index.php?title=Arithmetic_combinator&oldid=216782) | 216782 | 算术运算、截断、Each 和线色 |
| [Constant combinator](https://wiki.factorio.com/index.php?title=Constant_combinator&oldid=217187) | 217187 | 常量、开关与共享物流组 |
| [Decider combinator](https://wiki.factorio.com/index.php?title=Decider_combinator&oldid=221464) | 221464 | 多条件、多输出、else 与延迟 |
| [Selector combinator](https://wiki.factorio.com/index.php?title=Selector_combinator&oldid=221463) | 221463 | 模式、索引、品质和时间 |
| [Railway](https://wiki.factorio.com/index.php?title=Railway&oldid=220526) | 220526 | 轨道、站点、区块、调度、中断和高架边界 |
| [Electric system](https://wiki.factorio.com/index.php?title=Electric_system&oldid=214630) | 214630 | 电网、储能、功率、优先级与排障 |
| [Fluid system](https://wiki.factorio.com/index.php?title=Fluid_system&oldid=220629) | 220629 | 管段、流体运输、温度与接口限制 |
| [Substation](https://wiki.factorio.com/index.php?title=Substation&oldid=212932) | 212932 | 覆盖、跨度和品质 |
| [Logistic network](https://wiki.factorio.com/index.php?title=Logistic_network&oldid=217013) | 217013 | 机器人、箱子、请求组、优先级和建设 |
| [Power production](https://wiki.factorio.com/index.php?title=Power_production&oldid=221481) | 221481 | 发电链、比例、昼夜储备和扩展能源 |
| [Module](https://wiki.factorio.com/index.php?title=Module&oldid=220926) | 220926 | 模块效果、搭配、品质、污染与净收益 |
| [教程：资源总线](https://wiki.factorio.com/index.php?title=Tutorial:Main_bus/zh&oldid=213807) | 213807 | 总线规划、选材、空间、分流、七段原始蓝图与吞吐诊断 |

补充核对：[Circuit network](https://wiki.factorio.com/Circuit_network)、[Lamp](https://wiki.factorio.com/Lamp)、[Assembling machine 2](https://wiki.factorio.com/Assembling_machine_2)、[Uranium fuel cell](https://wiki.factorio.com/Uranium_fuel_cell)、[Fusion reactor](https://wiki.factorio.com/Fusion_reactor)。

## 覆盖与纠偏说明

- Cookbook 的 Lamps 与 Displays 合并到显示技能；Misc 的库存求和/常量归基础，计数归记忆/时序。
- Inserters 四类应用归库存；Sushi 两类归寿司；Power 与 Latches 的电源应用和通用状态逻辑分开。
- Railway routing/player safety 归铁路电路；完整 Railway 的基础/中断另成铁路技能。
- Setting Recipes 与 Signal Switch 归动态配方及基础路由，保留优先级/锁存共享依赖。
- Main bus 拆为规划、分流与吞吐三个技能；七段原始代码和解码数据归分流技能。蓝图为 0.15/0.16 格式，已离线检查，未在当前存档导入或验证吞吐；优先分流图及整厂示例图未提供配套代码，保留原图入口，不捏造蓝图。
- Combinator tutorial 的全部逻辑主题归基础、记忆、时序及向量参考；旧图的特殊存储器和带锁存保留适用限制，不当作已验证布尔器件。
- 纠正/注明：30 tick=0.5 游戏秒；核反应堆用铀燃料棒而非核燃料；偏置锁存严格不等号边界；Hold 和 Pulse；RGB 示例端点近似；流体旧压力叙述与新合并段规则的区别；电源文章聚变启动功率单位笔误；模块标题仍写“三类”但含扩展品质模块，按启用内容判断。

## 归属与许可

原 Wiki 文字由各页面历史中的贡献者提供，页面声明 [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/)。本组由这些资料重新组织、中文改写并加入验证条件；包含改编资料的文件按同一许可分发，保留作者归属、原始链接和改编说明。这里没有复制 Wiki 图片或整篇原文；总线分流技能原样保留页面的七段蓝图代码及无损解码数据，作者和来源见其清单；缓存仅用于来源复核。独立编写的离线检查脚本验证文件或本文规格，不声称是官方游戏仿真器。
