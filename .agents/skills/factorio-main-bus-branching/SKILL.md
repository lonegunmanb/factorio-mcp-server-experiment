---
name: factorio-main-bus-branching
description: Choose Factorio main-bus takeoffs, splitter priorities and lane-aware branches. Includes seven exact Wiki blueprint import strings with decoded data, provenance and offline validation.
license: CC-BY-NC-SA-3.0
---

# 总线分流、优先级与原文蓝图

用于从双带/四带总线取料，并明确缺料时谁优先。基于 [Wiki 修订 213807 的分流章节](https://wiki.factorio.com/index.php?title=Tutorial:Main_bus/zh&oldid=213807#分流)，保留原代码；[来源和许可](../factorio-main-bus-planning/references/source-notes.md)。未经当前存档导入及运行验证。

## 选择方案

- 先确定主干方向、取料侧、物料种类、整带或半带、实际输入量、分支需求和下游保底需求。缺料时防御供给的优先级需在整体规划中明确，不能让沿线先到的非关键消费者耗尽全部来料。
- 优先输出分流器可把可用输入向指定出口集中；默认均分是在可输出时分配，不会保证供给不足时仍有两条满带。分别确认输入优先、输出优先与过滤，不能混为同一设置。
- 不带优先级的取料方案可用于分散供给，但不自动保证整条总线上每个消费者公平。多级分流及背压会改变分配结果，按目标验证。
- 整带平衡不等于左右半带平衡；侧载会改变半带分布。下游机械臂只取一侧、单侧输入、部分输出堵塞时，需单独检查闲置半带和有效吞吐。增加均分器前先证实问题在分配而非源头缺产。

## 蓝图选择与保存

按需读取 [七份蓝图目录](references/blueprints.md)：每份含原始导入 `.txt`、无损解码 `.json`，共用清单记录长度、SHA-256、版本、材料数量、图示入口与作者归属。双带右分支两种、四带左/双侧/右三种、半带均分左/右两种；这些是来源分组，不是本次吞吐保证。

七份原件均无分流器优先级字段；不要把它们当成正文“优先满带”方案。[优先分流原图](https://wiki.factorio.com/File:4-split-priority.png) 没有配套代码，若需复刻，应先读图并核验当前规则，再另存适配方案；不能声称原文附有第八段代码。

本地离线检查：

```powershell
python .agents/skills/factorio-main-bus-branching/scripts/verify_blueprints.py
```

可加 `--source-html .cache/main-bus-research/page.html` 对照抓取原页中的全部唯一字符串。默认不联网、不接游戏、不写文件。脚本检查文件完整性，不能证明导入兼容或分流正确。

## 部署与验收

核对实际版本、原型、解锁、材料、地下带跨度和配对；旧方向枚举不能直接当作当前建造 API 参数。客户端拒绝旧版时不要只改 version 数值冒充迁移；原件不覆盖，适配件附差异和验证结果。

正常扣料施工后，有界观察充足输入、单半带输入、下游堵塞和多支路同时需求等相关工况；记录主干/支路实际流量、下游保底、半带利用、供给稳定性和混料情况。部分工况未测则明确保留项。缺产诊断转 [吞吐技能](../factorio-main-bus-throughput/SKILL.md)。
