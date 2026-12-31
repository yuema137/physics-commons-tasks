# 一类非约化暗线四能级发射体的条件光量子 Fisher 信息上界

PC-6934 · P7 中文合稿 v1｜2026-12-30｜[署名与内部状态隐去]

## 1　定理、模型和范围

在四维复 Hilbert 空间取基 \(h,k,g,l\)，不要求这组基正交。内积对第二个变量线性。设
\[
 Lh=0,\quad Lk=h,\quad Lg=\beta g,\quad Ll=\beta l+g,\qquad \beta\ne0,
\]
\[
 \|h\|=\|g\|=1,\qquad h\perp g,\quad l\perp h,g,\quad
 k\perp h,\quad \langle g,k\rangle\ne0.
\]
不用 \(k\perp l\)，也不要求 \(\beta\) 实。例如取正交单位基 \(h,g,l,f\)，令
\(\beta=1,\ k=g+f,\ Lf=h-g\)，其余如上。暗线 \(\mathbb Ch\) 不约化，因为 \(k\perp h\) 而 \(Lk=h\)。

**定理。** 固定这样的物理跳算符 \(L\)。两个独立同型发射体由相同的、与待估角无关的局部可积厄米 \(H(t)\) 驱动，初态相同，真空单通道输出全收集，两路没有另加相对相移。每个发射体均可作相同的末态投影，双成功概率 \(p\ge p_0>0\)。对题设实旋转
\[
 G=i\int_0^T(a^\dagger(t)b(t)-b^\dagger(t)a(t))\,dt
\]
下的真实条件光态，有
\[
                         F_Q(0)\le C_L T/p_0 .
\]
常数不依赖 \(T,H\)、初末态或成功阈值。每次实验可随 \(T\) 另选驱动，没有统一限幅。无投影取恒等投影。结论不需平均光子数下界，因而包括题设平均光子数正比于 \(T\) 的情形；不主张按实际光子数的一致最优常数。

**与前作的关系。** 本文沿用 Y. Sultan Abylkairov 的 PCR-8861（下称 P，固定出处见末尾）的真空归约、松弛控制、外平方和分窗能量思路，下文给出所用证明。这里的额外步骤是移动谱截面的加权泄漏估计、带符号对数差，以及真实插入改变谱头时的重置估计。

两个主空间的投影由互素多项式 \(z^2,(z-\beta)^2\) 的 Bézout 等式写成 \(L\) 的多项式。每个不变子空间因而按两链分解；一条二链的非零不变子空间只有头线或全链。正交的两个非零不变子空间不能共享链头，因此分属不同链。由 \(\langle g,k\rangle\ne0\)，它们只能是暗线与亮线 \(\mathbb Cg\) 或暗线与亮面 \(\mathcal B=\operatorname{span}(g,l)\)。两种情形都有一侧读出恒零，故 P 的条件 (N)（两侧数值域有相对虚部非零的值）失败。P 定理 2 只保证低于二次；其定理 3 的四维构造没有这里的正交线面对。秩三、非正规、有正交不变线且维数四，故定理 1、4、5 不给此结论。定理 6 的可逆块正交直和单独零线不含广义零链。

酉变基、共同相位、非零比例都不消除两条缺陷链。非酉相似不保持物理内积和伴随。即使允许 \(cL+dI,\ c\ne0\)，零根若存在仍为缺陷二重根。更重要的是，标量移位虽可补偿约化动力学中的 Hamiltonian，却给输出加相干位移，实旋转的生成元多出线性场项；光学读出并不等价。若 \(d\ne0\)，原暗线读出为 \(d\)，亮面非平凡二链的数值域含开圆盘（在正交链基中调叠加比例和相位即可），反而满足 (N)。

## 2　从条件光态到两项无投影积分

写 \(E(t,s)\) 为单体传播子，\(\rho_t=E(t,0)\rho_0\)，
\[
 \dot\rho=-i[H,\rho]+L\rho L^\dagger-\tfrac12\{L^\dagger L,\rho\}.
\]
下文 \(\|\cdot\|_1,\|\cdot\|_2,\|\cdot\|\) 分别为迹范数、Hilbert–Schmidt 范数、算符范数（向量上为 Hilbert 范数）。\(C\) 可逐行改变，只依赖 \(L\) 和由它固定的窗长。

先保留两个源和独立的初态纯化参考，联合纯态记为 \(\Omega\)。无跳基本解由 \(-iH-L^\dagger L/2\) 生成，范数不增；有序发射时刻上的振幅是这些基本解与 \(L\) 交替的乘积。其平方积分求和给上式的跳展开，因此 \(E\) 完全正保迹，在厄米矩阵上迹范数收缩，伴随保单位。单臂恰有 \(j\) 次发射的概率不超过 \((T\|L\|^2)^j/j!\)。故总数二阶矩有限；\(G\) 在每个总数扇区是单粒子范数一生成元的求和，范数不超过该总数。以下取二阶矩合法。

令 \(\Pi=P_f\otimes P_f\otimes I\)（参考亦取恒等）。它与 \(G\) 对易，\(p=\|\Pi\Omega\|^2\) 不随角度变。以未投影均值 \(g_0=\langle G\rangle_\Omega\) 为中心，
\[
 \operatorname{Var}_{\Pi\Omega/\sqrt p}G
 \le p^{-1}\|\Pi(G-g_0)\Omega\|^2\le p^{-1}\operatorname{Var}_\Omega G .
\]
纯态 QFI 为四倍方差，偏迹不增 QFI，因而只须控制未投影联合态。分母取一次双成功概率；若只给单臂成功下界则要先平方。没有把混态光的 QFI 等同于联合方差。

两臂交换使 \(G\) 变号，故均值零。记单臂
\(\bar n=\int_0^T\operatorname{Tr}L^\dagger L\rho_t\,dt\le T\|L\|^2\)。
展开 \(G^2\)，混合两项正规排序各由玻色对易子给 \(\bar n\)，异时项因两臂独立同态，混合两项各给正常关联的模方，另两项各减异常关联的模方。交换时刻把正方形化为两个三角形。因此
\[
 F_{\rm joint}=8\left[\bar n+2\int_{0<s<t<T}K(t,s)\,ds\,dt\right],\quad
 K=|C^g|^2-|C^\chi|^2 .
\]
对 \(s<t\)，早时湮灭在 ket 的有序振幅插入 \(L\)，bra 不插入；对其余共同记录求和，早时之前得 \(\rho_s\)，中间得 \(E(t,s)\)，晚时分别在 bra、ket 插入，晚时以后的迹因保迹消去。故
\[
 C^g=\operatorname{Tr}L^\dagger E(t,s)(L\rho_s),\qquad
 C^\chi=\operatorname{Tr}L E(t,s)(L\rho_s).
\]
这是单边插入，不是跳后人口。令 \(f(X)=\operatorname{Tr}LX\)，取单位相位 \(\zeta_s\) 使 \(\zeta_s f(\rho_s)=\alpha_s=|f(\rho_s)|\)，零时取 1。写
\(\zeta_s L\rho_s=A_s+iB_s\)，两项均厄米，\(\operatorname{Tr}B_s=0\)，\(A_s^0=A_s-\alpha_s\rho_s\) 无迹。此相位只同时乘两关联，不是物理相移。写 \(E=E(t,s)\)，两关联乘相位后分别为 \(\overline{f(EA_s)}+i\overline{f(EB_s)}\) 与 \(f(EA_s)+if(EB_s)\)，故
\[
 K=\kappa(EA_s,EB_s),\quad
 \kappa(X,Y)=4\operatorname{Im}(\overline{f(X)}f(Y)).
\]
这是实反对称双线性型，模不超过 \(4\|L\|^2\|X\|_1\|Y\|_1\)。以 \(X\wedge Y=X\otimes Y-Y\otimes X\) 为约定，线性延拓取值 \(\kappa(X,Y)\)。令
\[
 \Xi_t=\int_0^t\alpha_s E(t,s)B_s\,ds,\qquad
 \Upsilon_t=\int_0^t E(t,s)A_s^0\wedge E(t,s)B_s\,ds .
\]
三角积分即 \(\int_0^T[\kappa(\rho_t,\Xi_t)+\kappa(\Upsilon_t)]\,dt\)。零均值时第一源消失，第二项仍保留。

## 3　共同支撑极限和三个一致估计

### 3.1　紧性

在任意固定区间移去驱动酉 \(U\)，跳为 \(M=U^\dagger LU\)，属于紧轨道 \(\mathcal O\)。相应变换初末状态和效应不改范数与配对。扩大到时间边缘为 \(dt\) 的联合测度 \(dt\,\mu_t(dM)\)，其中 \(\mu_t\) 是轨道上的条件概率；生成元为整个耗散子 \(\mathcal D_M\) 的平均，而不是平均跳的耗散子。紧积空间上的这些测度弱序列紧，边缘在极限保持。传播子在两时间变量上一致有界、等度连续，因为生成元有界。取一致收敛子列，在积分方程中先以一致极限替换传播子，再对固定连续被积函数用弱收敛，截时端点零质量；唯一性识别极限。伴随回传也一致收敛。

松弛演化的无跳漂移为 \(-\int M^\dagger M\,d\mu_t/2\)。跳展开各项完全正，取迹得保迹，无跳项可逆，故正态秩不减。若厄米差迹范数全程不降也不增，其初始正负部的两正像始终正交：差的符号对两像分别达到正负迹极值，故支撑在不同符号空间。它们正是当时的正负部。连续矩阵的秩下半连续，不会在末点单独上跳；秩单调且取有限值，有限条这样的轨迹有共同常秩末段。该段上支撑投影连续，在闭的常秩子段上由谱隙得绝对连续。对核投影 \(P\)，可微点有 \(P\dot\sigma P=0\)（固定核向量的非负期望取极小），故
\(\int PM\sigma M^\dagger P\,d\mu_t=0\)。正性迫使 \(PM\sqrt\sigma=0\) 几乎处处。有限交给共同好时刻、同一个共轭跳保持所有相应支撑。

### 3.2　四维误判下界

对任意正交分拆秩 \((3,1),(2,2),(1,3)\)，以各子空间归一投影为输入，在一单位后用任意效应判别，两错判概率之和有一致正下界。否则连同初投影和末效应取上述极限，输出完美区分。两支从始至终正交且秩不降，故有同一跳保持维数和四的正交对，违反第 1 节。紧性给下界与驱动无关。

令 \(Z_t\) 为无迹厄米差的无源前传，\(m_Z=\|Z_t\|_1/2\)。两侧各取正人口降序，不足补零；记两头权的和为 \(p+r\)，两侧第二人口的较大者为 \(q\)。置
\[
 Q(Z)=\|Z\|_1-\lambda_{\max}(Z)+\lambda_{\min}(Z),\quad
 R=Q-q,\quad \delta(t)=\|Z_t\|_1-\|Z_{t+1}\|_1 .
\]
对未来单位末端的正号投影，按当前两侧谱权求和的误判为 \(\delta(t)/2\)。取任一上述分拆的头若干矢量，若有缺位则最小选中权为零，否则加权误判至少为最小权乘归一投影误判下界。第三人口出现时对侧仅一头；两侧均有第二人口时各秩二。因此两侧第三人口及较小第二人口均为 \(O(\delta(t))\)，即
\[
                         R(t)\le C\delta(t).                         \tag{1}
\]
这一步需要未来一单位，不是对当前任意符号的断言。

### 3.3　横向和外平方收缩

存在固定整数 \(m\ge1\)、\(0<\Lambda_0\le1/8\)：对两初态 \(\sigma_i\)，若末自伴收缩回传至窗首为 \(S\)，且
\(\operatorname{Tr}(I-S)\sigma_1+\operatorname{Tr}(I+S)\sigma_2\le2\Lambda_0\)，则对无迹厄米 \(F\) 满足 \(\operatorname{Tr}SF=0\) 有
\(\|E(m,0)F\|_1\le\|F\|_1/16\)。
否则取长度 \(n\)、阈值 \(1/n\)、单位范数 \(F\) 且终范数大于 \(1/16\)。在其中选一整单位范数下降至多 \(1/n\)，平移至固定区间。符号误判及零配对由对偶传播保持，取极限后 \(F\) 无损且非零，两态完美区分。共同好时刻两对支撑各含同一暗线。换号换序令 \(\sigma_2\) 为暗投影 \(e\)，则 \(F=\pm c(\tau-e)\)，\(c>0\)。回传收缩在 \(e\) 上取 \(-1\)，零配对使其在亮态 \(\tau\) 支撑上也取 \(-1\)，而在 \(\sigma_1\) 支撑上取 \(+1\)。两亮支都含同一亮头，矛盾。

在无迹厄米实空间的外平方上取
\(\nu(z)=\inf_{z=\sum X_i\wedge Y_i}\sum\|X_i\|_1\|Y_i\|_1\)。
这是有限维范数（任一固定张量范数被右边常数倍控制，反向用基展开）。单位输入对若任一有损，则末楔积范数严格小于 1。若都无损，取共同常秩末段的好时刻趋于末端，每次选同时保持四支的共轭跳。由酉紧性、有限种排列取子列，支撑投影连续，故末端也共享暗投影 \(e\)，两亮态 \(\tau,\tau'\) 支撑含同一亮头。两末差为 \(\pm(\tau-e)/2,\pm(\tau'-e)/2\)，楔积范数至多 \(\|\tau'-\tau\|_1/2<1\)。对单位输入对和松弛控制紧集最大化，得一致 \(\theta<1\)。按分解取下确界，每整单位外平方收缩因子至多 \(\theta\)，余段至多 1。由于 \(A_s^0,B_s\) 的迹范数一致有界，几何求和给 \(\nu(\Upsilon_t)\le C\)。于是外平方项对总积分贡献 \(O(T)\)。

## 4　无源差的带符号面积估计

本节在实验室系工作。取窗 \([0,t_*]\) 并附未来一单位，要求窗内 \(1/4\le m_Z\le1/2\)。记
\(\lambda=\|Z_0\|_1-\|Z_{t_*+1}\|_1,\ \ell=-2\dot m_Z\ge0,\ B_*=\|L\|^2\)。
由 \(\delta(t)=\int_t^{t+1}\ell(s)ds\)，有 \(\int_0^{t_*}\delta\le\lambda,\ \delta(t_*)\le\lambda\)。本节未标区间的积分均在此窗内。

### 4.1　谱截面

逐时把较大第二人口所在侧记为正，必要时只在该时刻改用 \(-Z\)。该侧头、次矢为 \(x,z\)，权 \(p,q\)；另一侧头 \(y\)，权 \(r\)。\(p,r\ge1/16\)。若 \(q=0\) 则两侧均纯，取任意单位核矢 \(z\)。令 \(W=\operatorname{span}(x,z)\)，\(P_W\) 为正交投影，记
\[
 E_x=\|(1-P_W)Lx\|,\quad F_z=\|(1-P_W)Lz\|,\quad
 u=|\langle z,Lx\rangle|,\quad \alpha=\langle y,Ly\rangle,\quad Y=\|Ly-\alpha y\|.
\]
谱值按序绝对连续（厄米谱值对算符范数 Lipschitz），按重数分层后投影标准基并作 Gram–Schmidt 可测选基。说明在重根处如何使用谱导数：取矩阵和所有排序根的共同可微点。重根簇与其余谱有正间隔，写成该点谱分块，扰动为 \(s\dot Z+o(s)\)；消去补块的有界逆后，交叉项对簇内有效矩阵仅贡献 \(O(s^2)\)。故右斜率是压缩导数的有序本征值，左斜率反序；共同可微迫使压缩导数是标量。绝对连续函数在零水平集上导数几乎处处为零（取水平集密度点），对零根及两次人口之差同理。因而并列可任选侧，零次人口可任选核矢。

对当前选侧的有符号矩阵 \(X=\pm Z\)，前若干正根的和在该点的导数是 \(\operatorname{Tr}P\dot X\)，\(P\) 为所选谱截面。设全谱为 \((\xi_j,v_j)\)，直接展开生成元，交换子因 \(PX=XP\) 消失，余下
\[
 -\sum_{j\ {\rm 内}}\xi_j\|(1-P)Lv_j\|^2
 +\sum_{j\ {\rm 外}}\xi_j\|PLv_j\|^2.
\]
记 \(d_{pq},d_p,d_r\) 为当前选侧头二、头一、对侧头一的局部导数。异号入流不正，故
\[
 d_{pq}\le B_*R-pE_x^2-qF_z^2,\quad
 d_r\le B_*R-rY^2,\quad d_p\le B_*Q-p(E_x^2+u^2).
\]
跨时只微分对称量 \(R'=-\ell-d_{pq}-d_r,\ Q'=-\ell-d_p-d_r\)，不积分跳动标签的导数。于是
\[
 (E_x^2+Y^2)/16+qF_z^2\le R'+\ell+2B_*R,\qquad
 u^2/16\le Q'+\ell+2B_*Q.                                      \tag{2}
\]
用 (1) 控制积分及末端 \(R(t_*)\)，对任意固定 \(\varepsilon>0\) 得
\[
 \int(E_x^2+Y^2+qF_z^2+R)\le C\lambda,\quad
 \int\frac{u^2}{Q+\varepsilon}\le16\left[
 \log\frac{Q(t_*)+\varepsilon}{Q(0)+\varepsilon}
 +\frac{\lambda}{\varepsilon}+2B_*t_*\right].                   \tag{3}
\]
后式由第二式除以 \(Q+\varepsilon\) 及绝对连续链式法则得出。没有除以 \(q\) 或只删零点。

### 4.2　非约化暗线的读出

记 \(s(t)=|\operatorname{Im}(\overline{f(2Z_t^+)}f(2Z_t^-))|\)，换侧不改此数。证明
\[
             s(t)\le C(E_x+Y+uF_z+qF_z+R).                     \tag{4}
\]
取单位向量 \(e\perp h,\mathcal B\)，分解 \(k=k_{\mathcal B}+k_e e\)，\(k_e\ne0\)。写 \(L_{\mathcal B}\) 为亮面限制，则
\(Le=(h-L_{\mathcal B}k_{\mathcal B})/k_e\)。特别是输出的 \(e\) 分量为零，\(h\) 分量为输入的 \(e\) 分量除以 \(k_e\)。

先令 \(E_x+F_z+Y\) 足够小。紧性及第 1 节的正交不变对分类迫使 \(W\) 接近亮面，\(y\) 接近暗线，否则残差趋零子列的极限给另一正交面线对。写
\[
 Lx=a x+c z+\xi,\quad Lz=b x+v z+\eta,\qquad
 |c|=u,\quad\|\xi\|=E_x,\quad\|\eta\|=F_z .
\]
压缩行列式 \(av-bc\) 趋近 \(\beta^2\)，一致离零。先解
\(\left(\begin{smallmatrix}a&c\\ b&v\end{smallmatrix}\right)(x_e,z_e)^{\mathsf t}=-(\xi_e,\eta_e)^{\mathsf t}\)，
再用同一矩阵解 \(h\) 行，右端为
\((x_e/k_e-\xi_h,z_e/k_e-\eta_h)^{\mathsf t}\)。
逆矩阵首行是 \((v,-c)/(av-bc)\)，故
\[
 |x_e|+|x_h|\le C(E_x+uF_z),\qquad |z_e|+|z_h|\le C(E_x+F_z).
\]
由 \(Ly-\alpha y\) 的亮分量，
\[
 y_{\mathcal B}=y_e w(\alpha)+O(Y),\qquad
 w(\alpha)=(L_{\mathcal B}-\alpha I)^{-1}L_{\mathcal B}k_{\mathcal B}/k_e .
\]
因 \(\alpha\) 近零，逆有界，\(w(0)=k_{\mathcal B}/k_e\) 与亮头配对非零。将 \(x\perp y,z\perp y\) 分别取绝对值估计，第二式乘 \(u\) 再相加，得到
\[
 |y_e|\big(|\langle x,w(\alpha)\rangle|+u|\langle z,w(\alpha)\rangle|\big)
 \le C(E_x+Y+uF_z).
\]
括号一致离零：极限若 \(u=0\)，\(x\) 必是亮头；若 \(u>0\)，两矢张成亮面。再由 \(h\) 行和 \(|y_h|\) 的下界得 \(|\alpha|\le C(E_x+Y+uF_z)\)。一侧除 \(y\) 外及另一侧除 \(x,z\) 外的权和就是 \(R\)，故此时 (4) 成立。

不能在 \(F_z\) 大时沿用暗头方向。对任意两个正交单位矢，若两条本征残差之和小，它们必按某个次序接近暗、亮两头。记近暗矢 \(H\)、近亮矢 \(G\)，各 Rayleigh 商为 \(\alpha_H,\alpha_G\)，残差为 \(d_H,d_G\)。由 \(G\) 的 \(e,h\) 行及 \(|\alpha_G|\) 下界得 \(|G_e|+|G_h|\le C d_G\)。对 \(H\) 用上式的 \(w(\alpha_H)\)，由正交及 \(|\langle G,w(\alpha_H)\rangle|\) 下界得 \(|H_e|\le C(d_H+d_G)\)，于是暗商也有此界。若残差和不小，直接用读出有界。因此 \(x,y\) 两头面积始终至多 \(C(E_x+u+Y)\)。固定小阈值，\(F_z\) 超过阈值时 \(u\) 可由 \(C uF_z\) 支付，次矢贡献由 \(CqF_z\) 支付。剩余非小残差情形有 \(E_x+Y\) 离零，直接放大常数。这证明 (4)。

### 4.3　保留端点符号

由 \(Q=q+R\)，
\[
 (uF_z)^2\le {u^2\over Q+\varepsilon}
               [qF_z^2+B_*(R+\varepsilon)] .
\]
由于 \(q,R\le1\)，(4) 的平方不超过
\(C(1+u^2/(Q+\varepsilon))(E_x^2+Y^2+qF_z^2+R+\varepsilon)\)。
积分用 Cauchy–Schwarz 和 (3)，得
\[
 \left(\int s\right)^2\le C(\lambda+t_*\varepsilon)
 \left[t_*+16\log\frac{Q(t_*)+\varepsilon}{Q(0)+\varepsilon}
 +16\lambda/\varepsilon+32B_*t_*\right].                        \tag{5}
\]
方括号至少为 \(t_*\)。这里的对数是**带符号差**。若 \(\lambda=0\)，则 \(R=0,E_x=Y=0,qF_z^2=0\) 几乎处处；\(q>0\) 时 \(F_z=0\)，\(q=0\) 时 \(Q=0\) 且 \(Q'=0\) 几乎处处，(2) 给 \(u=0\)。面积为零。以后只代入正的窗内常数，不需对奇异商取极限。

## 5　真实插入和相邻窗口的换势

### 5.1　定义与两次测试

固定第 3.3 节的窗长 \(m\)，记 \(t_k=km,\ \Xi_k=\Xi_{t_k},\ N_k=\|\Xi_k\|_1\)，必要时以零驱动延长。以下省略当前下标，\(N=N_k,\ M=N_{k+1},\ \Xi'=\Xi_{k+1}\)。若 \(N>0\)，写
\(\Xi_k=N(\sigma_1-\sigma_2)/2\)，两态由正负部分归一得到；否则任选正交两态。令 \(\sigma_i(s)=E(s,t_k)\sigma_i\)。窗末
\[
 A=N\sigma_1(t_{k+1})/2,\quad B=N\sigma_2(t_{k+1})/2,\quad
 J=\int_{t_k}^{t_{k+1}}\alpha_s E(t_{k+1},s)B_s\,ds,\quad
 \Xi'=A-B+J .
\]
由第 2 节，\(\|J\|_1\le K\)，同样适用于任一窗内前缀。\(K\ge1\) 只依赖 \(L,m\)，可统一增大。特别是 \(N_0=0,\ M\le N+K\)；不需要下降速度有界。

令 \(S^k=\operatorname{sgn}\Xi'\)，**零特征值取 \(+1\)**。其从窗末回传到 \(s\) 的矩阵记 \(S^k_s\)，只有末端用 \((S^k)^2=I\)，回传只用 \(-I\le S^k_s\le I\)。再把下一窗末符号 \(S^{k+1}\) 回传到本窗。定义
\[
\begin{aligned}
 l_k&=N-\operatorname{Tr}S^k(A-B),&
 l'_k&=N-\operatorname{Tr}S^{k+1}_{t_k}\Xi_k,\\
 I_k&=\operatorname{Tr}S^k J,& I'_k&=\operatorname{Tr}S^{k+1}_{t_{k+1}}J,\\
 r_k&=N-\|E(t_{k+2},t_k)\Xi_k\|_1,&
 u_k&=l_k+l_{k+1}+|I_k|+|I'_k|.
\end{aligned}
\]
于是 \(0\le l_k\le2N,\ |I_k|,|I'_k|\le K\)，且
\[
 M=N-l_k+I_k,\qquad 0\le r_k\le l'_k=N-M+l_{k+1}+I'_k\le u_k.   \tag{6}
\]
第二式由迹范数对偶和代入 \(\Xi'\) 得到。置
\[
 \phi_k=\min_{a,b\in\mathbb R}\|\rho_{t_k}-a\sigma_1-b\sigma_2\|_1,\quad
 \Gamma_k=\int_{t_k}^{t_{k+1}}|\kappa(\sigma_1(s),\sigma_2(s))|\,ds,
\quad X_k=N l_k,\quad U_k=N u_k,\quad P_k=N\phi_k .
\]
仅在窗首取极小，\(\phi_k\le1\)，两态正交给 \(|a|+|b|\le2\)。向前有
\(\rho_s=a\sigma_1(s)+b\sigma_2(s)+F_s,\ \|F_s\|_1\le\phi_k\)。
同时 \(\Xi_s=N(\sigma_1(s)-\sigma_2(s))/2+O_1(1)\)，下标 1 表迹范数。由反对称性，
\[
 \int_{t_k}^{t_{k+1}}|\kappa(\rho_s,\Xi_s)|\,ds
 \le C(1+N\Gamma_k+P_k).                                      \tag{7}
\]

### 5.2　两个谱头之外的源

设 \(M,N>0\)。取 \(\Xi'\) 的一条正头和一条负头投影 \(P_+,P_-\)，重根任取；此处它们各秩一。令
\[
 H_*=P_+-P_-,\quad D=S^k-H_*,\quad R_*=D^2=I-P_+-P_-,
 \quad W_*=\operatorname{Tr}R_*(A+B),\quad T_0=Q(A-B),\quad Q'=Q(\Xi').
\]
因 \(\operatorname{Tr}D\Xi'=Q'\)，有
\[
\begin{aligned}
 l_k+Q'-\operatorname{Tr}DJ
 &=N-\operatorname{Tr}H_*(A-B)\\
 &=W_*+2\operatorname{Tr}(P_-A+P_+B)\ \ge\ \max(W_*,T_0).
\end{aligned}                                                   \tag{8}
\]
对 \(T_0\) 的不等式用 \(\|A-B\|_1\le N\) 及两个单位向量期望之差不超过谱径。没有把 \(W_*\) 当作新次人口。

对 \(\sigma=\sigma_i(s)\) 取从 \(s\) 到窗末的 Kraus 矩阵 \(V_j\)，\(\sum V_j^\dagger V_j=I\)。在 Hilbert–Schmidt 直和取 \(x_j=V_j\sqrt\sigma,\ y_j=V_jL\sqrt\sigma\)，\(D\) 逐分量左乘。循环取迹给
\[
\begin{aligned}
 \langle Dx,y\rangle&=\operatorname{Tr}D E(t_{k+1},s)(L\sigma),\\
 \|Dx\|_2^2&=\operatorname{Tr}R_*\sigma_i(t_{k+1})\le2W_*/N,\\
 \|y\|_2^2&=\operatorname{Tr}L\sigma L^\dagger\le B_* .
\end{aligned}
\]
相位乘法及取虚部不放大；对 \(F_s\) 项用
\(|\operatorname{Tr}E(t_{k+1},s)^*(D)LF_s|\le\|L\|\phi_k\)。窗内积分得
\[
                  N|\operatorname{Tr}DJ|\le K\sqrt{NW_*}+K P_k . \tag{9}
\]
这里必须利用源中的 \(L\sigma\)，单凭 \(\|J\|_1\le K\) 不给此界。

若 \(N\le2M\)，将 (8) 乘 \(N\)，用 (9) 及 \(K\sqrt{NW_*}\le NW_*/2+K^2/2\) 吸收。若 \(N>2M\)，由 (6) 得 \(N/2\le l_k+K\)，故 \(N^2\le4Nl_k+4K^2\)。于是
\[
                 NT_0\le4(MQ'+K X_k+K P_k+K^2).                \tag{10}
\]
\(\Xi'=0\) 时 \(S^k=I,\ l_k=N,\ I_k=0\)，不造不存在的负头，直接用后一估计；\(N=0\) 左端为零。
定义原尺度势 \(\Phi_k=\log(1+N_k Q(\Xi_k))\)。由 (10) 除以 \(1+MQ'\) 后取对数，对任意 \(\eta>0\) 有
\[
 \log(1+NT_0)-\Phi_{k+1}\le C_\eta+\eta(X_k+P_k).              \tag{11}
\]
只用了 \(\log(1+x)\le C_\eta+\eta x\)（对 \(x\ge0\) 最大化差）。这是对源重置的估计，不假定相邻窗有相同谱头或相同归一化。

### 5.3　从无源差过渡到真实前传态

好窗定义为 \(N>0,\ r_k\le N/2\)。取 \(Z_s=E(s,t_k)\Xi_k/N\)，在本窗及下一窗有 \(1/4\le m_Z\le1/2\)。下一窗包含所需的一单位缓冲，故 (5) 中 \(\lambda\le r_k/N\)。任一时刻按 \(Z_s\) 的正负符号投影测量，两态错判和为 \(1-\|Z_s\|_1\le r_k/N\)。对态 \(\tau\) 和投影 \(P\)，
\[
 \|\tau-P\tau P\|_1\le2\sqrt{\operatorname{Tr}(I-P)\tau},
\]
因为将差拆为 \((I-P)\tau+P\tau(I-P)\) 再对 \(\sqrt\tau\) 用两次 Hilbert–Schmidt 不等式。压缩后减去另一支的错判块即得
\(\|\sigma_i(s)-2Z_s^\pm\|_1\le C\sqrt{r_k/N}\)，零空间可任分。故 \(\Gamma_k\le4\int s(t)dt+C_m\sqrt{r_k/N}\)，其中 \(s(t)\) 为第 4.2 节被积函数。

在 (5) 取 \(t_*=m,\ \varepsilon=(1+U_k)/N^2\)。有
\(\lambda/\varepsilon\le Nr_k/(1+U_k)\le1,\quad N^2(\lambda+m\varepsilon)\le C_m(1+U_k)\)。
由齐次性两端 \(N^2Q(Z)\) 分别为 \(NQ(\Xi_k),NT_0\)。于是
\[
\begin{aligned}
 (N\Gamma_k)^2&\le C(1+U_k)G_k,\\
 G_k&=C_0+\log(1+U_k+NT_0)-\log(1+U_k+NQ(\Xi_k)).
\end{aligned}                                                   \tag{12}
\]
由 (3) 左端非负，对数差至少为 \(-1-2B_*m\)，故可固定 \(C_0\) 使 \(G_k\ge1\) 并容纳压缩误差。两端同加 \(U_k\) 至多使差增大 \(\log(1+U_k)\)，因 \(1+U_k+x\le(1+U_k)(1+x)\) 且分母只增不减。结合 (11) 得
\[
 G_k\le\Phi_{k+1}-\Phi_k+C_\eta+\eta(U_k+X_k+P_k).             \tag{13}
\]
坏窗取 \(G_k=1\)：若 \(N>0\)，则 \(N^2\le2U_k,\ \Phi_k\le\log(1+2U_k)\)，\(\Gamma_k\) 有界；若 \(N=0\)，\(\Phi_k=0\)，不作除法。两种情况下 (12) 第一式及 (13) 仍成立。由于 \(\Phi_0=0,\ \Phi_n\le\log(1+K^2n^2)\)，求和便有
\[
 \sum_{k<n}G_k\le C_\eta n+\eta\sum_{k<n}(U_k+X_k+P_k).        \tag{14}
\]
消去的是相邻窗的原尺度势，窗内正则量不必相同。

## 6　带源能量闭合

### 6.1　两次符号测试的输入

若 \(N>0\)，对 \(S_s=S_s^k\) 或 \(S_s^{k+1}\)，令 \(d=l_k/N\) 或 \(l'_k/N\)。按对偶性
\[
 \operatorname{Tr}(I-S_s)\sigma_1(s)+
 \operatorname{Tr}(I+S_s)\sigma_2(s)=2d .
\]
由 \((I\mp S_s)^2\le2(I\mp S_s)\)，两项各自给
\(\|(S_s\mp I)\sqrt{\sigma_i(s)}\|_2\le2\sqrt d\)。
因此 \(|\operatorname{Tr}(S_s\mp I)L\sigma_i(s)|\le2\|L\|\sqrt d\)。
记 \(f_i=f(\sigma_i(s))\)，沿第 5.1 节的实系数分解有
\[
 f(\rho_s)=af_1+bf_2+O(\phi_k),\qquad
 \operatorname{Tr}S_s L\rho_s=af_1-bf_2+O(\phi_k+\sqrt d).
\]
因为 \(\alpha_s\zeta_s=\overline{f(\rho_s)}\)，
\[
 \alpha_s\operatorname{Tr}S_s B_s
 =\operatorname{Im}\big(\overline{f(\rho_s)}\operatorname{Tr}S_s L\rho_s\big).
\]
主项为 \(2ab\operatorname{Im}(\bar f_2 f_1)\)。积分并用 (6) 得
\[
 N(|I_k|+|I'_k|)\le C(\sqrt{U_k}+P_k+N\Gamma_k).              \tag{15}
\]
对 \(N=0\) 亦成立。这一估计与 (9) 测试的矩阵不同。

### 6.2　到两态实张成空间的距离

置 \(\Lambda_k=l_k/N\)（\(N=0\) 取 1），\(d_k=\min(1,1/N)\)（零时取 1）。证明
\[
 \phi_{k+1}\le\tfrac14\phi_k+C\sqrt{\Lambda_k}+C d_k .         \tag{16}
\]
若 \(\Lambda_k\ge\Lambda_0\) 或 \(N\le1\)，用 \(\phi_{k+1}\le1\)。其余情形 \(M>0\)，否则 \(l_k=N\)。令 \(S_0=S^k_{t_k}\)，\(s_i=\operatorname{Tr}S_0\sigma_i\)，则 \(s_1\ge3/4,\ s_2\le-3/4\)。取窗首余项 \(F=F_{t_k}\)，解
\[
 d_1'+d_2'=\operatorname{Tr}F,\qquad s_1d_1'+s_2d_2'=\operatorname{Tr}S_0F .
\]
每个系数绝对值至多 \(2\phi_k/(s_1-s_2)\le4\phi_k/3\)。修正后
\(F'=F-d'_1\sigma_1-d'_2\sigma_2\) 满足第 3.3 节的两项零配对，范数至多 \(4\phi_k\)。因此窗末到两前传态张成空间的距离至多 \(\phi_k/4\)，所用系数一致有界。

还须把这两个前传态换为新谱支。此处取**完整符号投影**
\(D_\pm=(I\pm S^k)/2\)，不是第 5.2 节的两个头投影。两前传态各自错判至多 \(\Lambda_k\)。由第 5.3 节压缩估计，
\[
 D_+(A-B)D_+=A+O_1(N\sqrt{\Lambda_k}),\qquad
 D_+\Xi'D_+=\tfrac M2\sigma_1^{k+1}.
\]
对负侧用 \(-\Xi'\) 同理。由于 \(\|J\|_1\le K\)，两式相减再取迹，得
\(|M-N|\le C(N\sqrt{\Lambda_k}+1)\)。先将 \(M\sigma_i^{k+1}\) 换为 \(N\sigma_i^{k+1}\)，再除以 \(N\)，得到新旧两态各相差 \(O_1(\sqrt{\Lambda_k}+1/N)\)。这证明 (16)，并未假定绝对增量有常数上界。

迭代 (16)，用 \(N_k\le N_i+K(k-i)\)、\(\Lambda_i\le2\) 及 \(N_i d_i\le1\)，有
\[
 P_k\le C+C\sum_{i<k}4^{-(k-1-i)}(\sqrt{X_i}+1+k-i).
\]
初值项由 \(N_k4^{-k}\le K k4^{-k}\) 控制。求和后，对任意 \(c>0\)，
\[
             P:=\sum_{k<n}P_k\le c\sum_{k<n}X_k+C_c n .          \tag{17}
\]

### 6.3　保留末端，不向后递推

令 \(n\ge1\)，
\[
 X=\sum_{k<n}X_k+2N_n^2,\qquad U=\sum_{k<n}U_k,\qquad
 Y=\sum_{k<n}N_k(|I_k|+|I'_k|+\Gamma_k).
\]
由 (12)、(15) 和 \(G_k\ge1\)，用 Young 不等式先取任意小 \(a_0>0\)：
\[
 Y\le a_0(n+U)+C_{a_0}\sum_{k<n}G_k+C P .
\]
再在 (14) 取 \(\eta\) 使 \(C_{a_0}\eta\) 足够小，最后在 (17) 取 \(c\) 使 \(P\) 带来的 \(X\) 系数足够小。于是对任意 \(\gamma>0\)，
\[
                        Y\le\gamma(U+X)+C_\gamma n .           \tag{18}
\]

由 (6)，若 \(l_k\le N\)，展开平方并用 \((N-l_k)^2\le N^2-Nl_k\)；若 \(l_k>N\)，则 \(M\le K\) 且 \(l_k\le2N\)。合起来
\[
 M^2\le N^2-\tfrac12Nl_k+2N|I_k|+K^2 .
\]
从 \(N_0=0\) 求和正得 \(X\le4Y+2K^2 n\)，不能丢掉 \(2N_n^2\)。
又 \(N=M+l_k-I_k\)，故
\[
 Nl_{k+1}\le X_{k+1}+(l_k+K)l_{k+1}
 \le C(1+X_k+X_{k+1})
\]
因为 \(l_i^2\le2N_i l_i\)。移位求和的最后一项 \(X_n=N_nl_n\le2N_n^2\) 已在 \(X\) 内。按 \(U_k\) 定义，
\[
                         U\le C X+Y+C n .
\]
这里 \(C\) 与 \(\gamma\) 无关。代入 (18)，固定 \(\gamma(4C+5)<1/2\)，得 \(Y=O(n)\)，继而 \(X,U,P=O(n)\)。由 (7) 主项的绝对值积分至 \(nm\) 为 \(O(n)\)。

当 \(T\ge m\) 取 \(n=\lceil T/m\rceil\)，补窗只增大非负积分上界，不用投影 QFI 对时间单调。外平方余项由第 3.3 节控制。当 \(T<m\)，直接用第 2 节的有界核，三角积分为 \(O(T^2)\)，单臂均数为 \(O(T)\)。两种情形均有 \(F_{\rm joint}\le C_L T\)。第 2 节的投影和偏迹不等式给定理。证毕。

## 出处和证明状态

题面：[PC-006934](https://openrsi.foundation/openrsi-physics/commons/p/PC-006934/)。物理约定参见 [arXiv:2504.05111](https://arxiv.org/abs/2504.05111) 式 (3)、(5)–(8)、(10)、(12)，相关驱动收缩条件参见 [arXiv:2602.16067](https://arxiv.org/abs/2602.16067)。P：[PCR-8861](https://openrsi.foundation/openrsi-physics/commons/r/PCR-8861/)，Y. Sultan Abylkairov，[固定证明](https://github.com/sultan11th/physics-commons-research/blob/b2efb504c09fd3a5c2dc1cd4ef0b2716fb252276/pc-6934/proof.md) §§0、5、6。本稿重证所用的控制、支撑和求和步骤，不以平台状态替代证明。

本稿只合并r123、r124、r125。两位前期核对者分别核对的是三份输入稿；本合稿尚待同版独核。原 Lean 文件仅核局部代数和条件积分不等式，不覆盖连续场、紧性、谱微分与全部接口。这里是固定族的数学证明稿，不是原题全解、官方检查器通过或平台评级。
