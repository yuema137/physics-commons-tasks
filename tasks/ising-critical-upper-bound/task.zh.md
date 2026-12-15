# 每个点最多允许几个邻居，才可能超过旧的Ising温度上限？

在Ising磁体中，每个自旋只能朝上或朝下。相连的两个自旋倾向于朝同一个方向，温度越高，热运动越容易破坏这种共同取向。临界温度就是无限系统失去自发磁有序的分界温度。

我们可以重新安排连接方式，但所有连接强度相同，每个自旋的邻居数有限。Joseph、Walsh和Boettcher提出过一条曲线，猜想它给出这种平面周期网络的最高临界温度。He在2026年给出了最大邻居数为192的反例，所以这条曲线不是普遍上限。现在的问题是：**是否需要这么多邻居才能超过它？第一次能超过它的最小邻居数上限到底是多少？**

## 可以设计什么

沿用零外场、相同铁磁耦合J>0的模型：

    H = -J sum_{edges {i,j}} s_i s_j,    s_i ∈ {-1,+1}。

网络在普通欧氏平面中沿两个独立方向无限重复，每个周期单元含有限个节点和连接。无限网络必须连通，连接只能在公共节点相遇，不能有连接一个节点自身的物理边或重复物理边。每个面是有界拓扑圆盘。周期单元的大小、节点类型和连接图案可以自由选择，不限于规则晶格、三角剖分或某个已知构造族。图中连接的长短不改变其耦合强度。

记Δ(G)为网络G中一个自旋最多有多少个不同邻居，θ(G)=kB Tc(G)/J。Tc是无限网络的自发磁化相变温度，不是有限样本模拟的峰值温度。

记θ*(q)为Joseph、Walsh和Boettcher论文中的精确Apollonian延拓曲线。它由`docs/curve-definition.md`和冻结的`proof/Challenge.lean`定义，不能用三位小数表格替代。

## 要确定的数

请确定最小整数q_min，使得存在一个允许的网络G满足

    Δ(G) = q_min，且 θ(G) > θ*(q_min)。

只考虑q>=6。已发表的6度上界排除了q=6，He的192度反例给出目前文献范围7<=q_min<=192。192不是已证明的最小值。

完整答案包含两部分：

1. 给出一个真实最大度为q0的网络，并严格验证它超过θ*(q0)。
2. 证明每个真实最大度为6、7、…、q0−1的允许网络，都不能超过各自的θ*曲线。

如果只找到一个度数小于192的新反例，就改进了q_min的上界，还没有确定最小值。有限搜索中没有找到反例，不能作为第二部分的证明。仅证明所申报门槛以下、每个真实最大度的所有网络都不能越界，可以给出q_min的下界；没有配对越界网络时同样不算确定最小值。

## 提交和核验

提交目录包含`claim.json`、`network.json`和`Solution.lean`。

`claim.json`只声明整数：

```json
{"schema":1,"q0":7}
```

`network.json`沿用原网络格式：用一个周期单元中的有理数坐标、边和整数平移重建无限网络，可用多段线表示弯曲连接。其`q_budget`必须等于q0，程序还独立检查真实最大度恰为q0。程序自行检查周期嵌入、物理简单性、无限连通性、面和度数，并从网络推导临界多项式、计算严格临界温度区间及曲线区间。

`Solution.lean`导入冻结的`Challenge`和评测器生成的`Instance`，证明

```lean
import Challenge
import Instance

theorem submittedProof :
    IsingUpperBound.NoCounterexampleBelow claimedDegree := by
  -- 对所有更低真实最大度和任意周期单元的证明。
```

这里`claimedDegree`由评测器根据`claim.json`生成。提交者不能替换它。`NoCounterexampleBelow`对每个6<=q<q0、每个允许且真实最大度恰为q的网络，要求其临界多项式在候选临界权重处非负。这是原有临界温度理论给出的等价有限表述。

运行：

```sh
python3 verifier/check.py SUBMISSION_DIRECTORY
```

也可用`python3 verifier/check_proof.py SUBMISSION_DIRECTORY`单独核验排除证明，记录下界进展。只有严格网络见证和相同q0的普遍排除证明都通过，才报告`minimum_degree_verified: true`。只有网络通过时，程序报告经过验证的上界及`minimum_degree_verified: false`。低于曲线的网络、无效网络、错误证明、错误q0绑定和资源不足均不产生已确定最小值的结论。

Lean检查会重新编译源文件、检查目标类型和公理，并用`leanchecker`复放。只允许固定版本库及标准基础公理。图类到无限Ising相变、拓扑表示和临界多项式的联系沿用原任务的已发表理论；这些联系的全部分析学不是本题声称已经在Lean中形式化的内容。

## 与构造题#901有什么区别

#901要求在若干小邻居预算下，造出比现有可达构造更高温的网络。新#902要求确定越过旧θ*(q)曲线的最小邻居数，必须排除门槛以下各个真实最大度的所有网络。超过一个现有构造，不一定超过旧上限曲线。

## 已知结果和来源

- Joseph和Boettcher，*Exact critical-temperature bounds for two-dimensional Ising models*，2026，https://arxiv.org/abs/2601.02502 。6度时三角晶格达到严格上界。
- Joseph、Walsh和Boettcher，*Families of planar lattices with arbitrarily high Tc for the ferromagnetic Ising model*，2026，https://arxiv.org/html/2605.10017v2 。定义本题检验的θ*(q)曲线。
- Zixuan He，*Periodic planar triangulations beyond an Apollonian Ising bound*，2026年11月30日，https://doi.org/10.5281/zenodo.24699098 。给出192度反例并证明最佳温度的平方根增长阶，明确留下最小反例度数和最优渐近常数未定。
- Cimasoni和Duminil-Copin，*The critical temperature for the Ising model on planar doubly periodic graphs*，2013，https://doi.org/10.1214/EJP.v18-2352 。提供有限临界多项式与无限系统相变温度的对应。

