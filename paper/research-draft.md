# Checking SU2 against shock-wave equations

**AI- and computer-assisted numerical verification study — working paper.**

The study's evidence consists of saved solver output, automated checks and comparisons with analytical shock relations. The verification findings are supported by these recorded checks. Independent peer review has not been completed.

## Abstract

This study compares SU2 with an equation-based answer for air flowing over a 10-degree ramp at Mach 2. The model is two dimensional, steady and inviscid, with a perfect gas and specific-heat ratio of 1.4. Three meshes contain 2,400, 9,600 and 38,400 cells. Main-box pressure, density and Mach errors on the fine mesh are 0.001730%, 0.004020% and 0.001677%. In the alternate box they are 0.001609%, 0.030017% and 0.038026%. The pressure-crossing shock angle is 39.307805 degrees with 0.015585% error: **numerically supported**, but its threshold uses the theoretical pressure jump. The gradient detector is **unresolved**: its parabolic refinement gives 39.309283 degrees on the fine mesh, but its error does not decrease at every refinement step. These findings support agreement for selected measurements in this case. They do not establish formal convergence order or physical validation.

## 1. Introduction

Shock waves form when supersonic flow is compressed. Across a shock, pressure and density rise and the flow direction can change. A simple wedge is useful for checking a flow solver because conservation laws give an analytical reference. NACA Report 1135 supplies the shock jump equations, while the SU2 wedge tutorial supplies a related numerical benchmark [S1, S2](../docs/REFERENCES.md).

This project asks how closely saved SU2 results match that reference and how the answer changes with mesh size and measurement method. Its contribution is a reproducible, plain-English audit of one case, with raw files, scripts and openly reported limits. It is not a new shock theory or a general proof of SU2 accuracy.

### Literature review

The SU2 tutorial describes Mach 2 flow over a 10-degree wedge and explains the inlet, wall and outlet treatment. We use that benchmark idea, with our own three meshes and recorded SU2 version [S1](../docs/REFERENCES.md).

NACA Report 1135 gives conservation relations for flow across an oblique shock. Bar-Meir's textbook section explains the split into velocity normal and parallel to the shock. The parallel component remains unchanged. Our independent analytical test uses the conservation equations and rebuilds the downstream velocity vector [S2, S3](../docs/REFERENCES.md). The reading record notes rendering problems in the online textbook; NACA is the equation reference.

Economon and coauthors describe SU2 as an open, extensible package for numerical simulation and design. That explains the choice of software; it does not establish the accuracy of this particular run or of a later release [S4](../docs/REFERENCES.md).

Roache separates verification of a code from verification of a particular calculation, and distinguishes iterative convergence from grid convergence. Roy also separates code checks from estimates of numerical error and explains why nonsmooth solutions and the refinement range matter [S5, S6](../docs/REFERENCES.md). Following those distinctions, we retain residual checks, compare meshes and measurement methods, and make no formal order-of-accuracy claim. We do not perform a complete manufactured-solution verification of SU2.

### Research question

How accurately does SU2 predict idealized supersonic wedge flow when compared with analytical shock relations?

A ramp is useful because the flow has an established equation-based answer. This lets us check the numerical method with a small, repeatable problem. The [SU2 wedge tutorial](https://su2code.github.io/tutorials/Inviscid_Wedge/) gives a related Euler-flow example and explains its boundary conditions.

This is verification: checking the numerical solution against the chosen equations. It is not validation against a wind-tunnel experiment. Mach 2 is supersonic. This study does not represent hypersonic heating or real-gas chemistry.

## 2. Theory and assumptions

The incoming Mach number is 2.0. The ramp turns the air by 10 degrees. Upstream pressure is 100,000 Pa and temperature is 300 K. The model uses gamma = 1.4 and gas constant R = 287.058 J/(kg K).

The weak attached-shock angle follows the theta–beta–Mach relation:

```text
tan(theta) = 2 cot(beta) [M1² sin²(beta) - 1]
             / [M1² (gamma + cos(2 beta)) + 2]
```

Here, theta is the ramp angle and beta is the shock angle. The code finds the weak root. The normal Mach number is M1 sin(beta). Normal-shock relations then give the pressure and density ratios and downstream Mach number. The [NASA Glenn explanation](https://www.grc.nasa.gov/www/k-12/airplane/oblique.html) gives these relations and their assumptions.

The equation answer is beta = 39.313932 degrees, p2/p1 = 1.706579, rho2/rho1 = 1.458426 and M2 = 1.640522. A new independent numerical route checks 64 combinations of Mach 1.2–8 and turning angle, up to 99.99% of the independently found maximum. It solves the conservation equations for the compressed state, reconstructs velocity vectors and finds the weak branch by bisection. It does not call the production theta–beta function, normal-shock formulas or SciPy root finder. The rounded reference test remains a second check. These are analytical software checks, not new CFD runs. Synthetic detector-test fields are also not CFD evidence.

## 3. Numerical method

The channel is 1.5 m long and 1 m high. The ramp starts at x = 0.5 m. Its surface is y = max(x - 0.5, 0) tan(10 degrees). The three meshes have 60 × 40, 120 × 80 and 240 × 160 quadrilateral cells.

SU2 8.6.0 solves the steady Euler equations. The inlet specifies supersonic flow. The upper and lower surfaces are slip walls. The outlet follows the tutorial's supersonic-exit approach. There is no viscosity or boundary layer.

The baseline uses HLLC fluxes, second-order MUSCL reconstruction without a slope limiter, weighted least-squares gradients and implicit Euler stepping. CFL is 5. Both density and energy RMS residuals must be below 10^-8. The maximum is 4,000 iterations. Exact configurations are saved with each run.

Earlier attempts are retained. A density-only stopping check ended the original coarse attempt sooner. A later energy target of 10^-9 could not be reached before the iteration limit. These attempts are not labeled as meeting the final two-field rule.

## 4. Measurement methods

The main sample area is x = 0.85–1.15 m and y = 0.16–0.22 m. The code averages the four corner values of each cell, then weights the cell averages by area. Four other areas are also retained. Their coordinates are recorded in the experiment plan.

The original shock detector finds a pressure crossing on vertical mesh columns between x = 0.8 and 1.25 m. The threshold is half the theoretical pressure jump. A line is fitted to the crossing locations with a free intercept. Thresholds from 30% to 70% test sensitivity.

**Pressure-crossing detector: numerically supported.** It is not fully independent because the reference theory sets the pressure level used to locate the shock. This does not force the fitted angle to match, but it limits how strongly we can interpret the agreement.

The second detector finds the strongest negative vertical pressure gradient in each column. It excludes a 0.04 m strip above the ramp and points above y = 0.95 m. It does not use the theoretical pressure jump or shock angle. We retain the edge-midpoint result and a three-point parabolic refinement. Both methods still depend on spatial bounds and grid resolution; independence from the theoretical pressure threshold is not independence from all choices.

**Gradient detector: unresolved.** The midpoint angles are 39.965156, 39.426567 and 39.288109 degrees. Its absolute error decreases over these meshes, but its signed error crosses zero. The refined detector's error is non-monotonic. These results do not yet show a stable, detector-independent shock-angle estimate.

## 5. Baseline results

| Quantity | Equation answer | Coarse | Medium | Fine |
|---|---:|---:|---:|---:|
| Shock angle, degrees: pressure crossing, numerically supported | 39.313932 | 39.297341 | 39.305338 | 39.307805 |
| Pressure ratio | 1.706579 | 1.706628 | 1.706613 | 1.706608 |
| Density ratio | 1.458426 | 1.460266 | 1.459230 | 1.458484 |
| Downstream Mach | 1.640522 | 1.643254 | 1.641710 | 1.640550 |

All final baseline runs met both stopping checks. Residual histories are included in the repository. Small residuals do not prove mesh independence.

Fine-mesh errors from both boxes must be read together:

| Quantity | Main-box value | Main error (%) | Alternate-box value | Alternate error (%) |
|---|---:|---:|---:|---:|
| Pressure ratio | 1.706608 | 0.001730 | 1.706606 | 0.001609 |
| Density ratio | 1.458484 | 0.004020 | 1.458863 | 0.030017 |
| Downstream Mach | 1.640550 | 0.001677 | 1.641146 | 0.038026 |

The main box is x = 0.85–1.15, y = 0.16–0.22 m. The alternate box is x = 0.8–1.2, y = 0.12–0.20 m. Shock angle is fitted across columns, so it has no main/alternate-box value.

| Absolute-error ratio | Coarse / medium | Medium / fine |
|---|---:|---:|
| Shock angle: pressure crossing, numerically supported | 1.931 | 1.403 |
| Main-box pressure ratio | 1.427 | 1.165 |
| Main-box density ratio | 2.288 | 13.723 |
| Main-box downstream Mach | 2.299 | 43.192 |

**These ratios are not an observed order of accuracy.** The very large last-step density and Mach ratios may reflect cancellation in a selected area; they do not demonstrate that SU2 achieves such high accuracy throughout the flow. [Tables and regeneration script](../docs/REVIEW_RESPONSE.md) retain full values.

![Fine-mesh Mach field and main measurement area](../figures/verified_fine_mach.png)

![Normalized residual reduction](../figures/verified_residuals.png)

These figures use the saved baseline data. The field plot compares the theoretical shock line with measured crossing points.

## 6. Sensitivity results

Across all five fine-mesh areas, pressure error ranges from 0.00153% to 0.00177%. Density error ranges from 0.00018% to 0.03002%. Mach error ranges from 0.00092% to 0.03803%. These are observed ranges over five selected areas, not statistical confidence intervals or whole-domain error bounds.

| Shock method: absolute error in degrees | Coarse | Medium | Fine |
|---|---:|---:|---:|
| Half-pressure crossing — numerically supported | 0.016591 | 0.008594 | 0.006127 |
| Gradient, edge midpoint — unresolved | 0.651224 | 0.112635 | 0.025823 |
| Gradient, parabolic refinement — unresolved | 0.007786 | 0.002418 | 0.004649 |

Parabolic refinement reduces the midpoint error for these fields. Its error is larger on the fine mesh than on the medium mesh. We therefore cannot claim that every reasonable detector has steadily decreasing error.

The additional CFL trials and all per-run results are described in [the checklist evidence](../docs/CHECKLIST.md). They test whether a larger numerical step reaches the same measured solution. They do not change the original reference settings.

## 7. Conservation, repeatability and limits

### Additional ParaView inspection

![Pressure and Mach sampled through the shock](../paraview/shock_profiles.png)

ParaView 6.2.1 sampled the saved nodal fields at 801 equally spaced points along x = 1 m, from y = 0.12 m to 0.80 m. Every point was inside the fluid region. The chart shows the neighborhood of the shock. The half-pressure crossing differs from the theoretical height by -2.890, -1.376 and -0.626 mm on the coarse, medium and fine meshes. This local position check is **numerically supported** and uses a theoretical pressure threshold. It is not a new fitted shock angle or a convergence-order estimate.

The transition narrows with mesh refinement, while overshoots remain visible. These peaks and dips are numerical artifacts near the discontinuity. Interpolation adds sample points, not physical resolution. Native images, CSV files, an editable state and reproduction commands are in the [ParaView guide](../docs/PARAVIEW_GUIDE.md). The original baseline measurements are unchanged.

### Scope of the evidence

Boundary mass and energy estimates use trapezoidal integration of exported nodal data. They are not the solver's internal face-flux balances. Float32 export and quadrature affect these estimates. Small values support consistency but are not exact conservation proofs.

Repeated runs on the same computer support repeatability under the recorded environment. A second person has not yet repeated the study on another computer. Software versions, configurations, raw logs and data are available for that task.

Other limits include fixed domain boundaries, only three baseline mesh sizes, unlimited reconstruction near a discontinuity, and selected measurement areas. The study does not establish formal convergence order. It does not cover viscous flow, wall heating, real-gas effects or experimental validation.

## 8. Conclusion

SU2 agreement with the analytical weak-shock answer is **numerically supported** for the selected Mach 2 wedge case. Main-box fine-mesh pressure, density and Mach errors are 0.001730%, 0.004020% and 0.001677%; the alternate-box errors are 0.001609%, 0.030017% and 0.038026%. The pressure-crossing shock-angle result is **numerically supported**, with a theory-dependent threshold. The gradient shock-angle result remains **unresolved**. The error ratios do not support a formal order of accuracy. These findings are specific to the stated measurements and do not provide a general accuracy guarantee for SU2.

The next independent check is a repeat by another person on another computer. A teacher or mentor should review the theory, numerical choices and limits before the paper is submitted or presented as finished research.

## Sources and assistance

Complete authors, dates, titles, DOI/URL links and sections read for sources S1–S7 are in the [reading record](../docs/REFERENCES.md). The introduction and literature review cite only consulted sections.

- SU2 Project, [Inviscid Supersonic Wedge](https://su2code.github.io/tutorials/Inviscid_Wedge/). Consulted for the benchmark setup and boundary behavior; tutorial and executable versions differ.
- NASA Glenn Research Center, [Oblique Shock Waves](https://www.grc.nasa.gov/www/k-12/airplane/oblique.html). Consulted for the shock relations and assumptions.
- [Project repository](https://github.com/aeriswghs-ux/su2-wedge-research), with versioned data, code and execution records.

AI and computer tools assisted with code, execution, analysis and writing. The methods and raw evidence are supplied for inspection and reproduction. The numerical findings apply to the stated model and settings; they are not a universal mathematical proof or evidence of physical validation.

