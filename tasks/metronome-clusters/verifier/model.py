"""Full Czolczynski et al. (2009) hybrid pendulum/beam equations.

This module supplies the vector field and switches. Its floating-point functions
are diagnostic calculations, not a validated periodic-orbit proof.
"""
from __future__ import annotations

from dataclasses import dataclass
import math

WAIT_POS, PUSH_POS, WAIT_NEG, PUSH_NEG = range(4)
MODE_NAMES = ("wait_positive", "push_positive", "wait_negative", "push_negative")


@dataclass(frozen=True)
class Parameters:
    n: int
    g: float = 9.81
    base_mass: float = 1.0
    base_stiffness: float = 1.0
    base_damping: float = 0.1
    pendulum_mass: float = 1.0
    pendulum_damping: float = 0.01
    torque: float = 0.075

    @property
    def length(self):
        return self.g / (4.0 * math.pi**2)

    @property
    def gamma(self):
        return math.pi / 36.0

    @property
    def dimension(self):
        return 2 + 2 * self.n


def rhs(y, modes, p):
    """y=[base position,base velocity, angle_0,angular_velocity_0,...]."""
    if len(y) != p.dimension or len(modes) != p.n:
        raise ValueError("state or mode dimension mismatch")
    if any(q not in range(4) for q in modes):
        raise ValueError("invalid escapement mode")
    x, v = y[:2]
    m, ell = p.pendulum_mass, p.length
    angles, velocities = y[2::2], y[3::2]
    sin = [math.sin(a) for a in angles]
    cos = [math.cos(a) for a in angles]
    torques = [p.torque if q == PUSH_POS else -p.torque if q == PUSH_NEG else 0.0 for q in modes]
    residual = [t - p.pendulum_damping*w - m*p.g*ell*s for t,w,s in zip(torques,velocities,sin)]
    # M + n*m - m*sum(cos^2) = M + m*sum(sin^2), hence positive.
    denominator = p.base_mass + m * sum(s*s for s in sin)
    numerator = -p.base_damping*v - p.base_stiffness*x
    numerator -= sum(c*b/ell for c,b in zip(cos,residual))
    numerator += sum(m*ell*w*w*s for w,s in zip(velocities,sin))
    acceleration = numerator / denominator
    result = [v, acceleration]
    for w,b,c in zip(velocities,residual,cos):
        result.extend([w, (b - m*ell*acceleration*c)/(m*ell*ell)])
    return result


def energy(y, p):
    x, v = y[:2]
    m, ell = p.pendulum_mass, p.length
    result = 0.5*(p.base_mass+p.n*m)*v*v + 0.5*p.base_stiffness*x*x
    for angle,w in zip(y[2::2],y[3::2]):
        result += 0.5*m*ell*ell*w*w + m*ell*v*w*math.cos(angle)
        result += m*p.g*ell*(1.0-math.cos(angle))
    return result


def energy_rate(y, modes, p):
    v = y[1]
    result = -p.base_damping*v*v
    for w,q in zip(y[3::2],modes):
        torque = p.torque if q == PUSH_POS else -p.torque if q == PUSH_NEG else 0.0
        result += torque*w - p.pendulum_damping*w*w
    return result


def events(modes, p):
    """Events (oscillator,angle level,crossing direction,new mode).

    The return-to-zero exits of push modes matter when a trajectory turns before
    reaching gamma. Escapement memory is retained at such a return.
    """
    result = []
    for i,q in enumerate(modes):
        if q == WAIT_POS:
            result.append((i, 0.0, 1, PUSH_POS))
        elif q == PUSH_POS:
            result.extend([(i,p.gamma,1,WAIT_NEG),(i,0.0,-1,WAIT_POS)])
        elif q == WAIT_NEG:
            result.append((i,0.0,-1,PUSH_NEG))
        elif q == PUSH_NEG:
            result.extend([(i,-p.gamma,-1,WAIT_POS),(i,0.0,1,WAIT_NEG)])
        else:
            raise ValueError("invalid escapement mode")
    return result


def mode_consistent(angle, mode, p, tolerance=1e-12):
    if mode == WAIT_POS:
        return angle <= tolerance
    if mode == WAIT_NEG:
        return angle >= -tolerance
    if mode == PUSH_POS:
        return -tolerance <= angle <= p.gamma+tolerance
    if mode == PUSH_NEG:
        return -p.gamma-tolerance <= angle <= tolerance
    return False


def saltation(y, before, after, oscillator, p):
    """One transversal identity-reset event's exact-formula saltation matrix.

    This float evaluation is not a certified enclosure. Multiple simultaneous
    switches require all possible event orderings or a separately proved smooth
    reduction; multiplying these matrices in an arbitrary order is not sound.
    """
    index = 2 + 2*oscillator
    velocity = y[index+1]
    if velocity == 0:
        raise ValueError("grazing event: no transversal saltation formula")
    f0, f1 = rhs(y,before,p), rhs(y,after,p)
    matrix = [[float(i == j) for j in range(p.dimension)] for i in range(p.dimension)]
    for i in range(p.dimension):
        matrix[i][index] += (f1[i]-f0[i])/velocity
    return matrix


def right_mode_consistent(angle, velocity, mode, p):
    """Initialize after a transverse switch, not on its outgoing old side."""
    if mode == WAIT_POS:
        return angle < 0 or (angle == 0 and velocity < 0)
    if mode == PUSH_POS:
        return (0 < angle < p.gamma or (angle == 0 and velocity > 0)
                or (angle == p.gamma and velocity < 0))
    if mode == WAIT_NEG:
        return angle > 0 or (angle == 0 and velocity > 0)
    if mode == PUSH_NEG:
        return (-p.gamma < angle < 0 or (angle == -p.gamma and velocity > 0)
                or (angle == 0 and velocity < 0))
    return False
