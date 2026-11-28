"""Independent numerical route: conservation in shock coordinates, then vectors.

No production theta-beta function, normal-shock formula or SciPy root finder is
used for the reference. See NACA 1135, equations 115-123 and docs/REFERENCES.md.
"""
from math import asin, atan2, cos, degrees, hypot, pi, sin, sqrt
import pytest
from wedgeverify.shock import solve_weak_shock, max_deflection_deg, NoAttachedShock


def conserved_state(mach, beta, gamma=1.4):
    # Choose rho1=p1=R=T1=1. Tangential velocity is unchanged.
    speed = mach * sqrt(gamma)
    normal1, tangent = speed*sin(beta), speed*cos(beta)
    cp = gamma/(gamma-1)
    # Substitute rho2=normal1/normal2 and p2=1+normal1**2-normal1*normal2
    # into the energy equation. Of its two roots, take the compressed state.
    a, b, c = .5-cp, cp*(1+normal1**2)/normal1, -cp-.5*normal1**2
    discriminant = max(0.0, b*b-4*a*c)
    normal2 = min((-b+sqrt(discriminant))/(2*a), (-b-sqrt(discriminant))/(2*a))
    rho = normal1/normal2
    pressure = 1+normal1**2-normal1*normal2
    ux = tangent*cos(beta)+normal2*sin(beta)
    uy = tangent*sin(beta)-normal2*cos(beta)
    temperature = pressure/rho
    return atan2(uy, ux), pressure, rho, hypot(ux, uy)/sqrt(gamma*temperature), normal1, normal2, tangent


def independent_peak(mach):
    # Golden-section search on the turning angle rebuilt from velocity vectors.
    left, right = asin(1/mach), pi/2
    ratio = (sqrt(5)-1)/2
    for _ in range(100):
        x = right-ratio*(right-left)
        y = left+ratio*(right-left)
        if conserved_state(mach,x)[0] < conserved_state(mach,y)[0]:
            left=x
        else:
            right=y
    beta=(left+right)/2
    return beta, conserved_state(mach,beta)[0]


@pytest.mark.parametrize('mach', [1.2,1.4,1.6,2,3,4,6,8])
@pytest.mark.parametrize('fraction', [.05,.2,.4,.6,.8,.95,.99,.9999])
def test_conservation_reference_across_attached_range(mach, fraction):
    peak_beta, peak_theta = independent_peak(mach)
    theta = fraction*peak_theta
    left, right = asin(1/mach), peak_beta
    # Bisection on the weak branch, independently of the production solver.
    for _ in range(90):
        beta=(left+right)/2
        if conserved_state(mach,beta)[0] < theta:
            left=beta
        else:
            right=beta
    beta=(left+right)/2
    turn,p,rho,m2,n1,n2,tangent = conserved_state(mach,beta)
    result=solve_weak_shock(mach,degrees(theta))
    assert degrees(turn) == pytest.approx(degrees(theta), abs=2e-10)
    assert result.shock_angle_deg == pytest.approx(degrees(beta), abs=2e-8)
    assert result.p2_p1 == pytest.approx(p, rel=2e-10)
    assert result.rho2_rho1 == pytest.approx(rho, rel=2e-10)
    assert result.mach_2 == pytest.approx(m2, rel=2e-10)
    assert result.t2_t1 == pytest.approx(p/rho, rel=2e-10)
    assert n1 == pytest.approx(rho*n2, rel=1e-12)
    assert 1+n1*n1 == pytest.approx(p+rho*n2*n2, rel=1e-12)
    assert n1*tangent == pytest.approx(rho*n2*tangent, rel=1e-12)
    assert 3.5+.5*(n1*n1+tangent*tangent) == pytest.approx(
        3.5*p/rho+.5*(n2*n2+tangent*tangent), rel=1e-12)
    assert p > 1 and rho > 1
    assert max_deflection_deg(mach) == pytest.approx(degrees(peak_theta), abs=2e-10)
    with pytest.raises(NoAttachedShock):
        solve_weak_shock(mach,degrees(peak_theta)+.01)
