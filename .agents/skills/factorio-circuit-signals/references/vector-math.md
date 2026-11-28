# 向量运算、字典和数组

源于 [Combinator tutorial：Multiplier and Dictionaries/Arrays](https://wiki.factorio.com/Tutorial:Combinator_tutorial#Multiplier_and_Dictionaries/Arrays)，按 2.x 的单 Each 操作数约束重述。属于参考方案，未在当前存档搭建验证。

## 按信号名取值

字典 A 保存 `{iron-plate=12, copper-plate=30}`；选择向量 B 仅有 `{copper-plate=1}`。逐通道相乘得到 `{copper-plate=30}`，不被选择的键视为乘零。

算术器不能直接使用两个 Each 做 `Each_R * Each_G`。旧教程用恒等式分别构造 A+B、A-B，再逐通道平方、相减和除以 4：

`A⊙B = ((A+B)^2 - (A-B)^2) / 4`

输入总线保持独立。构造正负两支时，给未经过运算的分支补 `Each+0→Each` 延迟；平方后的两支也需同时到达最终加减节点。可分别用 `Each / 4`、`Each / -4` 再汇合，但必须在值能被 4 整除且未溢出时使用；否则改为先完整相减再除以 4，并重新对齐延迟。

验证：A={iron=12,copper=30}，B={copper=1}；应只输出 copper=30。再选 iron、全零选择器、负数数据和多键选择器，确认语义。

## 数字索引

常量表把各物品信号映射到唯一整数，例如 yellow-belt=1、red-belt=2、blue-belt=3。判断器 `Each = 索引 → Each=1` 产生单键选择向量，再查询字典。不要给多个键相同索引；无匹配时应无输出。

这是按外部指定编号查找，与 Selector 按信号大小排序后取第 k 项不同。2.x 有适用的原生 Selector 功能时优先比较其复杂度，不必为单个标量乘法搭整套向量电路。

## 数值和时间边界

所有中间结果都应落在有符号 32 位范围。平方前若 `|A+B|` 或 `|A-B| > 46340`，即有溢出风险，即使 A×B 最终能表示也不安全。输入在计算期间变化会产生跨 tick 的混合结果；用锁存快照或稳定输入窗口。

改编说明与许可见 [资料索引](catalog.md)。
