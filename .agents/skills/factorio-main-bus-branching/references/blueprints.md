# 原文蓝图目录与导入边界

来源：[教程：资源总线，修订 213807](https://wiki.factorio.com/index.php?title=Tutorial:Main_bus/zh&oldid=213807)，读取于 2026-11-28。原文由 Factorio Wiki contributors 提供，页面许可为 [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/)；代码原样保留，数据仅格式化。个别蓝图的作者按原文及 label 记录，未署名者不推定作者。

[来源与校验清单](../assets/blueprints/manifest.json) 保留版本、哈希、作者、顺序和图示入口。`.txt` 是原始导入字符串；`.json` 是解码数据，不能把 JSON 文件本身当作导入字符串。

## 七份原件

| 用途 | 原始导入代码 | 解码数据 | 编码版本（四段） | 实体数 | 图示 |
| --- | --- | --- | --- | --- | --- |
| 双带右分支 A | [TXT](../assets/blueprints/two-belt-right-a.txt) | [JSON](../assets/blueprints/two-belt-right-a.json) | 0.15.33.1 | 18 | [原图](https://wiki.factorio.com/File:2-split_variant_a.png) |
| 双带右分支 B | [TXT](../assets/blueprints/two-belt-right-b.txt) | [JSON](../assets/blueprints/two-belt-right-b.json) | 0.15.33.1 | 17 | [原图](https://wiki.factorio.com/File:2-split_variant_b.png) |
| 四带左分支 | [TXT](../assets/blueprints/four-belt-left.txt) | [JSON](../assets/blueprints/four-belt-left.json) | 0.16.36.2 | 18 | [原图](https://wiki.factorio.com/File:4-split_l.png) |
| 四带双侧分支 | [TXT](../assets/blueprints/four-belt-both.txt) | [JSON](../assets/blueprints/four-belt-both.json) | 0.15.33.1 | 19 | [原图](https://wiki.factorio.com/File:4-split_lr.png) |
| 四带右分支 | [TXT](../assets/blueprints/four-belt-right.txt) | [JSON](../assets/blueprints/four-belt-right.json) | 0.15.33.1 | 18 | [原图](https://wiki.factorio.com/File:4-split_r.png) |
| 四带半带均分左分支 | [TXT](../assets/blueprints/four-belt-lane-left.txt) | [JSON](../assets/blueprints/four-belt-lane-left.json) | 0.15.33.1 | 24 | [原图](https://wiki.factorio.com/File:4-split_l_lane.png) |
| 四带半带均分右分支 | [TXT](../assets/blueprints/four-belt-lane-right.txt) | [JSON](../assets/blueprints/four-belt-lane-right.json) | 0.15.33.1 | 24 | [原图](https://wiki.factorio.com/File:4-split_r_lane.png) |

## 材料与作者

数量是蓝图实体数，不是制作它们所需的矿石或中间品；地下带按端点计，不按配对计。

| 原件 | 普通传送带 | 地下带端点 | 分流器 | 原文/label 作者 |
| --- | --- | --- | --- | --- |
| two-belt-right-a | 12 | 2 | 4 | /u/unique_2 |
| two-belt-right-b | 11 | 2 | 4 | /u/unique_2 |
| four-belt-left | 7 | 6 | 5 | 未单独署名 |
| four-belt-both | 6 | 8 | 5 | 未单独署名 |
| four-belt-right | 7 | 6 | 5 | 未单独署名 |
| four-belt-lane-left | 9 | 9 | 6 | /u/moomaka |
| four-belt-lane-right | 9 | 9 | 6 | /u/moomaka |

## 使用前先读

- 共 138 个实体，仅出现 `transport-belt`、`underground-belt`、`splitter`。这不是当前存档的材料可用性或模组兼容证明。
- 七份原件没有 `input_priority` 或 `output_priority` 字段，不要将正文的优先分流效果归给这些旧图。
- `l` / `r` 是原始布局的左/右标识；旋转、镜像、改地下带或优先级后属于另一个待验收布局。原始 `direction` 和地下带 `type` 不改写。
- 本次未在现代客户端尝试导入。旧版本拒绝、方向映射或地下配对不兼容时，另存适配件并注明修改，不能仅改版本字段或悄悄覆盖原件。

## 只有图片的示例

- [四带优先分流图](https://wiki.factorio.com/File:4-split-priority.png)（[图片](https://wiki.factorio.com/images/4-split-priority.png)）：所读修订没有配套字符串。需要读图复刻并另行验证，不能声称本目录含其原始蓝图。
- [开篇总线示例](https://wiki.factorio.com/File:Main_bus_example.png)：没有配套整厂字符串。保留来源入口，不从图片猜造“原版”代码。

## 已完成与未完成的验证

已完成：原页面 21 处重复出现的代码去重为 7 份；逐份严格 Base64、zlib 解压与 JSON 解析；版本、实体统计、优先级字段、SHA-256 与保存文件一致。

未完成：游戏导入、版本迁移、材料/科技匹配、地下配对与实际流量。双带/四带/半带名称来自原文组织及标签，不是本次仿真结果。

复核命令见 [技能入口](../SKILL.md)，完整来源和纠偏见 [资料说明](../../factorio-main-bus-planning/references/source-notes.md)。
