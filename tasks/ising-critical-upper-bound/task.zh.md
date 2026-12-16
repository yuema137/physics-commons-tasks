# 度7够不够打破Apollonian Ising曲线？（第三轮修订，本地草稿）

所有键为相同铁磁耦合 $J>0$，零外场。网络为欧氏平面中简单、连通、双周期、每胞有限的嵌入图，面为有界拓扑圆盘；禁止物理自环与物理重边；胞大小、几何、拓扑任意。$\Delta(G)$ 为真实最大度，$\theta(G)=k_BT_c/J$。

## 曲线（arXiv:2605.10017v2 的精确定义）

$t_0=2-\sqrt3$，$A=2/\ln2$，
$g(t)=\dfrac{2t}{1+t+\sqrt{1+6t-7t^2}}$，$h(t)=g^{-1}(t)=\dfrac{t(1+t)}{1-t+2t^2}$；
$\kappa_\triangle=\lim_{n\to\infty}\bigl(1/g^n(t_0)-2n+2\ln n\bigr)$（式76），
$K_\triangle=A\ln6-\kappa_\triangle-2\ln\ln2$（式84）；
$t^*(q)=\lim_{n\to\infty}h^n\bigl([A\ln(2^nq)-2\ln\ln(2^nq)-K_\triangle]^{-1}\bigr)$，$\theta^*(q)=1/\operatorname{artanh}t^*(q)$。

$K_\triangle$ 取精确极限：$\kappa_\triangle=4.8793126894\ldots$，$K_\triangle=1.0236381531650\ldots$，**不用**式(93)的舍入值1.024（它会使 $\theta^*(6)\approx3.640723<4/\ln3$）。精确常数下 $\theta^*(6)=4/\ln3$，$\theta^*(12)$ 等于Laves-Star。核验值：$\theta^*(7)\in[3.932253,3.932299]$，$\theta^*(8)\in[4.190748,4.190832]$。

## 完成目标

$q_{\min}=\min\{\Delta(G):\Delta(G)\ge6,\ \theta(G)>\theta^*(\Delta(G))\}$。已发表范围 $7\le q_{\min}\le8$：q=6由Joseph–Boettcher定理排除；Gowda（2026-12-14）的16点度8三角剖分 $\theta=4.2234613>\theta^*(8)$ 给出上界8（本检查器已独立复算）。**判定 $q_{\min}$ 是7还是8**：

- 是7：给出真实最大度为7且 $\theta>\theta^*(7)$ 的显式网络（已知最好为(7,7,7,3)格子，3.910668）。
- 是8：Lean证明冻结目标 `NoCounterexampleBelow 8`，覆盖所有真实度6、7的网络，无胞大小限制。有限搜索失败或受限类结果（如Newton的统一向上面装饰类）只算部分进展。

## 提交与检查

`claim.json` 为 `{"schema":1,"q0":7}` 或 `{"schema":1,"q0":8}`，另附 `network.json`（q_budget=q0=真实最大度）和 `Solution.lean`。检查器精确核验几何、度、带符号临界多项式及其唯一根，并与精确曲线的严格区间比较；区间重叠永不接受。证明在隔离容器中检查确切定理类型与公理并独立核回放。见证或证明单独通过只记为上下界，`minimum_degree_verified:false`。

文献：Joseph–Boettcher (arXiv:2601.02502)；Joseph–Walsh–Boettcher (arXiv:2605.10017v2)；He (10.5281/zenodo.24699098)；Gowda (10.5281/zenodo.25177556, 25194727)；Newton (10.5281/zenodo.25183412)；Cimasoni–Duminil-Copin (10.1214/EJP.v18-2352)。
