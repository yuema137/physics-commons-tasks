import sys
sys.path.insert(0, "/Users/yuema137/openphysics-bench/research/vlasov/oscillation-threshold/rigorous")
from flint import ctx
from steady import SteadyState
for k in sys.argv[1:]:
    ss = SteadyState(k)
    zero = sum(1 for s in ss.steps if s["Ay"].is_zero() or s["Am"].is_zero())
    nonf = sum(1 for s in ss.steps if not (s["Ay"].is_finite() and s["Am"].is_finite()))
    hs = [float(s["h"].mid()) for s in ss.steps]
    # contiguity check of steps
    gaps = max(abs(float((ss.steps[i]["r0"] + ss.steps[i]["h"] - ss.steps[i+1]["r0"]).mid())) for i in range(len(ss.steps)-1))
    print(f"k={k} cap={ctx.cap} steps={len(ss.steps)} zero-remainder steps={zero} nonfinite={nonf} hmin={min(hs):.2e} hmax={max(hs):.2e} max contiguity gap={gaps:.1e} r_end={ss.r_end.str(12)} R={ss.R}")
