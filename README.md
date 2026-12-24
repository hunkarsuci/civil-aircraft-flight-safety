# Civil Aircraft Flight Safety

**Flight dynamics / feedback control / simulation-based verification**

![Planned engineering workflow](docs/figures/architecture.svg)

> **Status:** Initial executable educational example. Remaining roadmap phases are planned.

## Project overview

An educational GNC project studying civil aircraft dynamics, control theory and simulation-based flight-safety analysis. The initial focus is a transparent, low-order mathematical model rather than a full aircraft-qualified controller.

This project is part of an independent three-repository GNC engineering portfolio running alongside graduate studies at the Technical University of Munich. The development process emphasizes mathematical understanding, independent implementation, reproducible experiments and honest verification.

## Engineering objectives

- Develop mathematical models from first principles and document coordinate conventions, units and assumptions.
- Compare numerical integration methods and assess simulation accuracy.
- Study classical, modern and robust feedback control on educational models.
- Evaluate behavior using repeatable simulation scenarios, explicit limitations and quantitative metrics.

## Development roadmap

The first numerical example is implemented; the broader milestones below remain planned.

| Phase | Learning and implementation scope |
| --- | --- |
| 01 - Foundations | ODEs, Euler/RK4, state-space representation, numerical convergence |
| 02 - Flight dynamics | Civil longitudinal and lateral-directional dynamics, trim and linearization concepts |
| 03 - Feedback control | PID, state feedback, LQR and observer fundamentals |
| 04 - Robust control | Sensitivity functions, stability margins, uncertainty studies; H-infinity as a stretch topic |
| 05 - Safety analysis | Conceptual flight-envelope monitoring and analysis of simulated unusual-attitude scenarios; no operational recovery system |
| 06 - Verification | Regression tests, assumptions, plots, reproducible experiments and technical report |

**Minimum viable portfolio deliverable:** A documented low-order model with reproducible open-loop and closed-loop experiments, a controller comparison and numerical verification.

Advanced topics are conditional on progress and available time; they are not prerequisites for a successful initial release.

## Intended toolchain

| Tool | Purpose |
| --- | --- |
| MATLAB / Simulink | Mathematical models and control design |
| Python | Numerical experiments, plots and verification |
| C++ | Optional later desktop implementation |
| JSBSim | Optional independent civil simulation reference |

Dependencies, compiler versions and reproducibility instructions will be recorded when the first working implementation is added.

## Repository layout

| Path | Purpose |
| --- | --- |
| python/models/ | Mathematical models |
| python/analysis/ | Numerical analysis and figures |
| matlab/models/ | MATLAB modeling |
| matlab/analysis/ | Control and response analysis |
| simulink/ | Models created during development |
| docs/ | Theory, architecture, assumptions and validation notes |
| requirements/ | System and software requirements; traceability |
| tests/ | Unit and integration verification |
| results/ | Reproducible plots and metrics |
| .github/workflows/ | Future automated checks |
| ROADMAP.md | Detailed milestones (to be developed) |
| LEARNING_LOG.md | Daily learning and engineering progress |

The source and test files are intentionally empty at this stage. Simulink and board-specific project files will be created using the appropriate development tools.

## Verification and validation plan

- Numerical convergence against analytical or independent reference solutions.
- Tracking error, overshoot, settling time and control effort on educational test models.
- Sensitivity to model uncertainty and explicit reporting of model validity limits.

Each future experiment should identify its model assumptions, configuration, expected behavior, test procedure, actual result and limitations. Requirement-to-test traceability and version-controlled evidence will be introduced progressively.

## Running the project

No executable workflow is available yet. Clone the repository to inspect its scaffold:

```bash
git clone https://github.com/hunkarsuci/civil-aircraft-flight-safety.git
cd civil-aircraft-flight-safety
```

Setup and execution commands will be documented after dependencies and implementations are established.

## Scope and limitations

Simulation studies only. No real aircraft interface, certified flight-control laws, operational autopilot or claim of accident prevention.

The repository may draw on general engineering assurance principles, but makes no claim of compliance with DO-178C, ARP4754 or other certification standards.

## Related projects

- [Resilient Navigation & Sensor Fusion](https://github.com/hunkarsuci/resilient-navigation-sensor-fusion)
- [Embedded Robust & Fault-Tolerant Control](https://github.com/hunkarsuci/embedded-robust-fault-tolerant-control)

## License

See [LICENSE](LICENSE).

## First executable example

Educational normalized decay model dy/dt = -y, y(0)=1, analytic solution exp(-t). Euler and RK4 are compared over two seconds at four step sizes. This verifies numerical integration independently of the B747 control study. It is not an aircraft model or safety assessment.

```bash
python python/main.py
python -m unittest discover -s tests/python
```
