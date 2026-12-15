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


## Exact model

Set R=0.030 m, a=0.0025 m, d=0.133 m, c=345 m/s and epsilon=a/R=1/12. Aperture points are Ru, source points Rs, and receiver points av. The normalized aperture A has area 1 and lies in |u|≤1. The source rectangle is

    s in [-3/20,3/20] × [-1/60,1/60].

For z=2 pi f R²/(c d), define

    Q(u,v;s) = |u|²-s.u+epsilon²|v|²/2-epsilon u.v,
    S_A(z,s) = integral_A [(1/pi) integral_|v|≤1 exp(i z Q(u,v;s)) dv] du,
    D(z) = integral_0^1 exp(i z epsilon² t/4) dt,
    G_A(f,s) = z²|S_A(z,s)|²/(pi²|D(z)|²).

The two propagation legs produce this phase. A source-dependent global phase has been omitted because it does not affect power. Coherent receiver averaging precedes the squared modulus. Sources at different positions are tested separately, not added with arbitrary unknown phases.

