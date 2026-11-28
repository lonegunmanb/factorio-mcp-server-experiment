---
name: factorio-electric-distribution
description: Size and troubleshoot Factorio electric networks, pole coverage, substations, storage and generation headroom. Use for brownouts, disconnected consumers, automated steam startup and compact power distribution.
---

# 持续供电、电网覆盖与变电站

基于 [Electric system](https://wiki.factorio.com/Electric_system) 与 [Substation](https://wiki.factorio.com/Substation)，面向 2.x。部分电源示例为文档参考；当前地图已验证的煤电启动布局见 [现场记录](../factorio-industrial-mcp/references/verified-steam-startup.md)。

## 先区分问题

消费者没电：检查覆盖、铜线连接和电网身份。覆盖范围与电线跨度不同；大小电线杆连接取双方跨度限制，变电站存在不等于机器入网。电路红绿线也不能传电。

全网低电：先读该网络满足率、可用发电、储能及消费曲线，再查燃料、水、蒸汽和网络连接。发电曲线低可能只是负载低，不是故障；当前能量缓冲为正也不证明持续满供。

## 算容量和储备

用实时原型/配方计算各机器活动功率、待机耗电、同时运行率及扩建后峰值。`MW` 为功率、`MJ` 为能量；储能持续时间 `seconds=MJ/MW`，还受充放电功率限制。

常见原版蒸汽块为一锅炉配两蒸汽机，但水耗、燃料热值、效率和质量按运行时取值。自动链必须包括煤矿、自身供煤、运输、锅炉添煤、取水、发电和电杆；先用真实煤启动，再让系统自行维持。扩电矿而不扩煤/水可能造成燃料负反馈停电。

太阳能以昼夜平均供能并配合储能校核；不要只比较正午峰值。蒸汽罐/热管也可储能，但转换设备决定能释放多大功率。核堆与蒸汽机的燃料行为不同，按需控制见 [电力电路](../factorio-circuit-power/SKILL.md)。

## 配电和变电站

小杆适合便宜启步，大杆适合长距离主干，变电站适合密集产线；看已解锁科技和建材，不因覆盖大就到处替换。普通品质变电站占 2×2，供电面积 18×18、铜线距离 18；品质/模组可改这些值，先查原型。

先在蓝图里预留杆位、行走/运输通道与输入输出接口，再布机器；不要把杆放进后续必经带段。规则网格按真实供电边界检查角落，不能只按中心距判断覆盖。变电站支持电路信号，但仍需区分铜线与逻辑网。

## 优先级与验收

主网一般先用太阳能，蒸汽/涡轮等按剩余需求调节，蓄电池最后放电；特殊模组和星球电源需另查。不应用开关切断煤电自启动链或控制器自身。

扩建前保存，逐块上电；至少覆盖正常满负载、采矿回补和防御峰值。确认机器同网且满供，燃料库存不单向耗尽，发电保有扩建余量。更换杆子后检查分网、断线和新增遮挡。预估扩建 20 台矿机等负载时，应先计算再施工，不等全网掉电后补救。
