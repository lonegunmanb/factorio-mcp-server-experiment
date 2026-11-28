---
name: factorio-circuit-inventory
description: Automate Factorio stock caps, balanced chest loading, mixed-item outpost replenishment and production ratios using circuit-controlled inserters. Use for inventory targets rather than logistic-network topology.
---

# 库存上限、均衡装箱和定额补给

2.0/2.1 参考方案；基础库存保留已在 2.1.25 当前存档验证，其他组合方案仍需实测。[出处与验证边界](../factorio-circuit-signals/references/catalog.md)。准备已供电的机械臂、可读库存的容器以及必要的电路科技；品质信号需一致。

## 已验证：保留引擎建设库存

箱 (3.5,5.5) 的出口机械臂 (3.5,4.5) 曾把引擎全部送往蓝瓶，导致无法制造泵。在角色正常步行到可触及位置后，使用 `e.get_wire_connector(defines.wire_connector_id.circuit_red,true)` 和目标箱的同类连接器，调用 `ec.connect_to(tc)` 建立真实红线（不绕过线长检查）。设置 `cb.circuit_enable_disable=true`，再设置扁平的 `cb.circuit_condition={first_signal={type="item",name="engine-unit"},comparator=">",constant=5}`。不要套旧版的 `condition` 外层。

验收：箱存量达到 5，出口臂状态 61，条件 `fulfilled=false`，连接数 1；真实取走 2 个引擎制造 2 台泵后，自动生产重新补到 5，再停止出口。该条件限制的是**出口保留量**，并非投料库存上限；其他坐标须按现场检查替换。

## 限制单项库存

目标箱读内容，连接投料机械臂，机械臂条件为 `目标物品<N`。例：`advanced-circuit<10`。目标箱本身的槽位上限适合粗粒度容量限制，电路适合按物品定额。

机械臂在判断成立时可能已抓起整把物品，所以完成后库存可能超过 N；多臂与信号延迟会扩大偏差。需要接近精确时减小手臂容量，或根据剩余缺额设堆叠上限并验证；禁止假定停用条件能撤回已抓起的物品。

## 均衡装箱

适合装同类物品的 n 个并列缓冲箱：

1. 全部箱子接红色库存总线，算术器输入此总线，设置 `Each / (-n) → Each`。
2. 算术输出用另一张红色网络连接所有投料机械臂；绝不能并回原始箱子总线。
3. 每个机械臂用单独绿色连接自己的目标箱，不把各箱绿色互连。
4. 每臂看到的是 `本箱数量 - 截断后的平均数量`，启用条件采用原例 `Everything<0`。

零差值通常消失，而 Everything 对空输入为真，所以全部相等时仍可共同继续装货；不能误判为必然死锁。单一物品条件和 Everything 的空集语义不同，改条件时重新测全空、全等和不均等。整数截断、抓取量和延迟使其是近似均衡；多物品箱应检查全部通道条件是否符合需求。

## 混合物品定额补给

常量表发布目标数量 T；库存箱读现存数量 S，算术 `Each*-1→Each`，其输出与目标相加得到 D=T-S。用独立总线把 D 接到补给机械臂，启用 Set filters，并只允许正缺额作为白名单。

可例设 laser-turret=50、piercing-rounds-magazine=200，但实际定额按消耗与补给周期决定。2.x 使用支持过滤的实际机械臂；原文旧称 stack filter inserter 不应直接当作当前原型名。手臂自身读内容不要混到缺额总线。D≤0 时该物品必须停止；需要精准数量时还应限制抓取量。

## 按比例生产

目标比例为太阳能板:蓄电池=p:q，读取两种成品库存 S、A，计算 X=S*q、Y=A*p。板线在 X<Y 时运行，蓄电池线在 X≥Y 时运行，后者负责打破全零或恰好相等的停滞。也可沿用原例 `A*24/20` 并以独立常量给一边打破平衡。

24:20 是教程的示例目标，不是所有星球、模组和负载条件下的最优供电比例。只统计同一生产环节的库存；成品被运出后如果不计在途库存，控制器会改变实际配送比例。

## 验证

分别测试目标下方、相等、上方；混合补给只移走一种物品，确认只有该项被补齐。均衡箱用不同初始库存，观察差值收敛并测量过冲。比例产线从全空启动且两种原料都充足，确认不会在相等状态永久停住。

缺额符号反了会无限补给；读数翻倍查箱子与机器人网络是否重复统计；所有机械臂同步停住查 Each/Everything 的输入范围与空集语义。

## 已实测：远端弹带分段限量

长距离自动供弹需控制在途库存时，参见[独立读头→汇总→入口限量的2.1实测](references/verified-outpost-belt-cap.md)。包括分流器半段计数、保持旧防线网络隔离，以及真实8→10自动回补验收。
