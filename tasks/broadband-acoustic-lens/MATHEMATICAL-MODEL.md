# 数学模型 / Mathematical model

## 完整数学模型

以下坐标无量纲化只为简化计算，不改变物理尺度。令R=0.030米、a=0.0025米、d=0.133米、c=345米/秒、epsilon=a/R=1/12。孔板点坐标为Ru，源点坐标为Rs，接收器点坐标为av。开口区域A包含在|u|≤1内，面积为1。

源点范围为

    -3/20 ≤ sx ≤ 3/20,
    -1/60 ≤ sy ≤ 1/60.

令z=2 pi f R²/(c d)，并定义

    Q(u,v;s) = |u|² - s.u + epsilon² |v|²/2 - epsilon u.v,
    S_A(z,s) = integral_A [(1/pi) integral_|v|≤1 exp(i z Q(u,v;s)) dv] du,
    D(z) = integral_0^1 exp(i z epsilon² t/4) dt.

则

    G_A(f,s) = z² |S_A(z,s)|² / (pi² |D(z)|²).

从源点到孔板、再到接收器的两个菲涅耳传播相位都包含在Q中。一个只依赖源点位置的整体相位已经省去，因为它不改变功率。


## 物理积分定义

时间因子取e^{-i omega t}，单位强度单极点源位于源面横向位置x_s，孔板位于两面正中间，孔板轴线为横向原点，x轴沿扫描带长边。k=2 pi f/c，lambda=c/f。旁轴菲涅耳近似下，振幅1/r取1/d，倾斜因子取1：

    p_inc(x) = exp(ikd)/d * exp(ik|x-x_s|²/(2d)),
    p_A(y)   = exp(ikd)/(i lambda d) * integral_A p_inc(x) exp(ik|y-x|²/(2d)) d²x,
    P_A(f,x_s) = (1/(pi a²)) integral_|y|≤a p_A(y) d²y,
    P_ref(f)   = (1/(pi a²)) integral_|y|≤a exp(2ikd)/(2d) exp(ik|y|²/(4d)) d²y
               = exp(2ikd) D(z)/(2d),
    G_A(f,x_s) = |P_A/P_ref|².

积分只在开口A上进行；A以外（包括30毫米圆盘以外的整个平面）不透声。P_ref是无孔板、源点在轴上的输出，对所有源位置相同。代入x=Ru、y=av、x_s=Rs，并利用2R²/(lambda d)=z/pi，即得到上面的无量纲公式：P_A/P_ref = z exp(iz|s|²/2) S_A/(i pi D)。

## Physical integrals

Use time dependence exp(-i omega t), a unit-strength monopole at transverse source position x_s, the aperture midway between the source and receiver planes, the aperture axis as transverse origin and the x axis along the long side of the scan strip. Let k=2 pi f/c and lambda=c/f. In the paraxial Fresnel approximation (amplitude 1/r replaced by 1/d, obliquity factor 1):

    p_inc(x) = exp(ikd)/d * exp(ik|x-x_s|²/(2d)),
    p_A(y)   = exp(ikd)/(i lambda d) * integral_A p_inc(x) exp(ik|y-x|²/(2d)) d²x,
    P_A(f,x_s) = (1/(pi a²)) integral_|y|≤a p_A(y) d²y,
    P_ref(f)   = (1/(pi a²)) integral_|y|≤a exp(2ikd)/(2d) exp(ik|y|²/(4d)) d²y
               = exp(2ikd) D(z)/(2d),
    G_A(f,x_s) = |P_A/P_ref|².

The integral runs over the opening A only; the screen is opaque elsewhere, including everywhere outside the 30 mm support disk. P_ref is the no-screen output for an on-axis source and is the same for every source position. Substituting x=Ru, y=av, x_s=Rs and using 2R²/(lambda d)=z/pi gives P_A/P_ref = z exp(iz|s|²/2) S_A/(i pi D), hence the dimensionless formula below. The sign of the time convention does not affect G_A.

## Exact model

Set R=0.030 m, a=0.0025 m, d=0.133 m, c=345 m/s and epsilon=a/R=1/12. Aperture points are Ru, source points Rs, and receiver points av. The normalized aperture A has area 1 and lies in |u|≤1. The source rectangle is

    s in [-3/20,3/20] × [-1/60,1/60].

For z=2 pi f R²/(c d), define

    Q(u,v;s) = |u|²-s.u+epsilon²|v|²/2-epsilon u.v,
    S_A(z,s) = integral_A [(1/pi) integral_|v|≤1 exp(i z Q(u,v;s)) dv] du,
    D(z) = integral_0^1 exp(i z epsilon² t/4) dt,
    G_A(f,s) = z²|S_A(z,s)|²/(pi²|D(z)|²).

The two propagation legs produce this phase. A source-dependent global phase has been omitted because it does not affect power. Coherent receiver averaging precedes the squared modulus. Sources at different positions are tested separately, not added with arbitrary unknown phases.

