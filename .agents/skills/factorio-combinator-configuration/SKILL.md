---
name: factorio-combinator-configuration
description: Configure Factorio arithmetic, constant and decider combinators with correct operations, per-wire inputs, output counts, logistics groups and version boundaries. Use for device settings and circuit readback, not whole-factory control design.
---

# 算术、常量和判断组合器配置

面向 2.0/2.1；来源分别为 [Arithmetic](https://wiki.factorio.com/Arithmetic_combinator)、[Constant](https://wiki.factorio.com/Constant_combinator)、[Decider](https://wiki.factorio.com/Decider_combinator)。这是文档整理，未在当前存档逐项实测。先读 [信号基础](../factorio-circuit-signals/SKILL.md)，来源版本见 [索引](../factorio-circuit-signals/references/catalog.md)。

## 配置顺序

1. 确认实体、科技、供电和输入/输出端口；查当前版本支持的控制字段，不能沿用旧版 Lua 参数结构。
2. 记录每个操作数的信号或常量、品质和读取线色，再写运算/条件；最后配置输出信号、数量来源和输出网络。
3. 读回配置与实际端口信号，用已知输入验算，最后才接生产设备。已有组合器只改必要参数，保留线缆、说明和其他控制设置。

## 算术器

算术支持加、减、乘、除、余数、幂、位移和按位逻辑。GUI 的数学乘方与 XOR 的图标可能相似；以实际操作枚举确认，不能把指数和按位异或混用。

除法向零截断：`-21/10=-2`；余数跟随被除数符号：`-13%3=-1`。右移保留符号位。运算为有符号 32 位，检查中间溢出、除零及位移边界；只验证正常正数不足以验收。

至多一个操作数为 Each。Each 输出保留各通道，固定通道输出则汇总逐项结果；红绿输入按操作数选择后再运算。例如乘比例前先乘后除可减少截断，但中间值不得溢出。

## 常量器

用于目标库存、参数表和编码命令；它不断广播设置值、不需供电，GUI 可手动开关。自动开关应在下游加判断门，而不是假定它有输入端。

命名物流组可在多实体共享；修改组是全局语义变更。常量器只输出请求的最小值，不输出最大保留量；新建条目可能将最大值留为无穷。用独立命名组做试验，避免改动生产请求。

## 判断器

条件为信号/常量比较，2.x 支持多条件和多输出。AND 比 OR 优先；先写出逻辑式并划分条件组。输出“固定 1”和“输入数量”含义不同，前者适合布尔信号，后者适合转发数量。

2.1.9 起可设 else 输出；移植 2.0 蓝图时确认不存在该功能依赖，也不能把失败分支默认当成空输出。Each 条件可能让固定输出按通过的通道累计，多项通过时结果不一定是 1。命令选择前先缩小候选或另行归一。

## 验收

最小测试包括单线、双线同名、空输入、负数、多个 Each 匹配、条件边界、失败分支和供电恢复。记录配置快照及一 tick 后的实际输出。MCP 没有相应专用接口时再查当前官方 Runtime API 后执行，禁止通过改库存来伪造电路成功。
