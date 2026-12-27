# Civil Aircraft Flight Safety

**From flight-dynamics fundamentals to simulation-based analysis and verification.**

![Conceptual project architecture](docs/figures/architecture.svg)

[![Status: early development](https://img.shields.io/badge/status-early%20development-F59E0B)](#project-status)
[![Focus: Civil flight dynamics](https://img.shields.io/badge/focus-Civil%20flight%20dynamics-2563EB)](#overview)
[![Planned: MATLAB / Simulink](https://img.shields.io/badge/planned-MATLAB%20%2F%20Simulink-E76F00)](#planned-toolchain)
[![Planned: Python](https://img.shields.io/badge/planned-Python-3776AB)](#planned-toolchain)
[![License: MIT](https://img.shields.io/badge/license-MIT-2EA44F)](LICENSE)

[Overview](#overview) · [Roadmap](#development-roadmap) · [Verification](#verification--validation) · [Repository](#repository-structure) · [Getting started](#getting-started)

## Overview

This educational engineering project explores a practical question: **How can educational flight-dynamics models be used to understand feedback control and evaluate simulated behavior against documented assumptions?**

The initial focus is a transparent, low-order mathematical model of civil aircraft dynamics rather than a full aircraft-qualified controller. The project connects mathematical modeling, numerical simulation, control theory and simulation-based flight-safety analysis.

It is part of an independent three-repository Guidance, Navigation & Control (GNC) engineering portfolio developed alongside graduate studies at the Technical University of Munich (TUM). The emphasis is on mathematical understanding, independent implementation, reproducibility and transparent reporting of limitations.

### Engineering focus

| Area | Intended learning and engineering outcome |
| --- | --- |
| Mathematical modeling | First-principles models, coordinate conventions, units and assumptions |
| Numerical methods | ODE integration, numerical accuracy and convergence |
| Flight dynamics | Educational civil aircraft dynamics and model validity |
| Control theory | Study of classical, modern and robust feedback on educational models |
| Verification | Repeatable simulation scenarios, quantitative evidence and documented limitations |

## Project status

> **v0.0 — Initial scaffold.** The repository structure, conceptual architecture diagram and MIT license are in place. Implementation has not yet started in the committed source files.

- [x] Establish the repository structure and conceptual workflow.
- [ ] Develop an initial low-order model and document assumptions.
- [ ] Evaluate numerical simulation accuracy.
- [ ] Compare baseline feedback approaches on educational models.
- [ ] Study robustness and sensitivity in simulation.
- [ ] Document verification evidence and model limitations.

The diagram above is a **planned engineering workflow**, not a depiction of an operational system. No executable build, passing tests, validated algorithms or measured performance results are currently available.

## Development roadmap

All implementation milestones below are planned.

| Phase | Scope | Target evidence |
| --- | --- | --- |
| 01 · Foundations | ODEs, Euler/RK4 and state-space concepts | Numerical convergence study |
| 02 · Flight dynamics | Civil longitudinal and lateral-directional dynamics, trim and linearization concepts | Documented educational model |
| 03 · Feedback control | PID, state feedback, LQR and observer fundamentals | Baseline simulation comparison |
| 04 · Robust control | Sensitivity, stability margins and uncertainty studies; H-infinity as a stretch topic | Documented comparative analysis |
| 05 · Safety analysis | Conceptual flight-envelope monitoring and simulated unusual-attitude analysis | Simulation-only observations and limitations |
| 06 · Verification | Regression tests, assumptions and repeatable experiments | Verification records and technical report |

**Minimum viable portfolio deliverable:** A documented low-order model with reproducible open-loop and closed-loop experiments, a controller comparison and numerical verification.

Advanced topics depend on progress and available time; they are not prerequisites for the initial deliverable.

Future detailed milestones and engineering reflections will be maintained in [ROADMAP.md](ROADMAP.md) and [LEARNING_LOG.md](LEARNING_LOG.md), which are currently placeholders.

## Planned toolchain

| Tool / technology | Intended role |
| --- | --- |
| MATLAB / Simulink | Mathematical modeling, simulation and control studies |
| Python | Numerical experiments, visualization and verification |
| C++ | Optional later desktop implementation |
| JSBSim | Optional independent civil simulation reference |

Dependencies, compiler versions and reproducibility instructions will be recorded when the first working implementation is added.

## Verification & validation

The planned verification approach separates mathematical checks, numerical simulation and model-based evaluation. Results will be tied to the assumptions and validity limits of the educational model.

| Evaluation area | Planned observations |
| --- | --- |
| Numerical accuracy | Convergence against analytical or independent reference solutions |
| Model behavior | Repeatable open-loop and closed-loop simulation comparisons |
| Control performance | Tracking error, overshoot, settling time and control effort on educational test models |
| Robustness | Sensitivity to model uncertainty within the stated simulation scope |
| Reproducibility | Recorded assumptions, configuration, procedure and limitations |

Future evidence will be linked to relevant requirements and test cases. Experiment records will include expected behavior, actual results and limitations. The repository does not yet contain populated requirements, verification records or performance metrics.

Planned evidence locations: [requirements/](requirements/), [tests/](tests/), [docs/validation.md](docs/validation.md) and [results/](results/).

## Repository structure

```text
civil-aircraft-flight-safety/
├── python/                 # Numerical modeling and analysis
│   ├── models/             # Mathematical models
│   └── analysis/           # Numerical experiments and plots
├── matlab/                 # MATLAB modeling and analysis
│   ├── models/             # Mathematical models
│   └── analysis/           # Response analysis
├── simulink/               # Simulation models
├── c/                      # Portable C source and headers
├── cpp/                    # Portable C++ source and headers
├── config/                 # Experiment configurations
├── data/                   # Simulation data
├── examples/               # Example workflows
├── scripts/                # Supporting automation scripts
├── requirements/           # Requirements and traceability
├── tests/                  # Unit and integration tests
├── results/                # Figures and metrics
├── docs/                   # Theory, architecture and validation notes
├── .github/workflows/      # Future automated checks
├── ROADMAP.md              # Detailed development plan
├── LEARNING_LOG.md         # Engineering and learning journal
└── LICENSE
```

Directories and source, configuration, build and test files are currently scaffolding for the intended content. The architecture diagram is already available in [docs/figures/](docs/figures/).

## Getting started

The repository can be cloned for inspection:

```bash
git clone https://github.com/hunkarsuci/civil-aircraft-flight-safety.git
cd civil-aircraft-flight-safety
```

There is no runnable implementation yet. Build, dependency installation and test commands will be documented once a working baseline is committed.

## Scope & limitations

- Educational simulation studies only; no real aircraft interface, certified flight-control laws or operational autopilot.
- The project is not an operational recovery system and makes no claim of accident prevention.
- The results will be limited by mathematical assumptions and simulation-model validity.
- No claim of compliance with DO-178C, ARP4754 or other certification standards.

## Related projects

The other repositories in the independent GNC engineering portfolio:

- [Resilient Navigation & Sensor Fusion](https://github.com/hunkarsuci/resilient-navigation-sensor-fusion) — Civilian ground-vehicle estimation and uncertainty analysis.
- [Embedded Robust & Fault-Tolerant Control](https://github.com/hunkarsuci/embedded-robust-fault-tolerant-control) — Embedded control and laboratory software verification.

## Author & license

Maintained by [Hunkar Suci](https://github.com/hunkarsuci).

Released under the [MIT License](LICENSE).
