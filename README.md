<div align="center">

# Physics-Informed Neural Networks and Formal Logic

**Research poster: a neural network that learns heat flow in a rod, and a logic check that tests whether a temperature alarm is safe.**

![Type](https://img.shields.io/badge/Type-Research%20Poster-1f6feb?style=for-the-badge)
![LaTeX](https://img.shields.io/badge/Made%20with-LaTeX-008080?style=for-the-badge&logo=latex&logoColor=white)
![PDF](https://img.shields.io/badge/Format-PDF-b30b00?style=for-the-badge&logo=adobeacrobatreader&logoColor=white)
![Topic](https://img.shields.io/badge/Topic-PINN-6f42c1?style=for-the-badge)
![Topic](https://img.shields.io/badge/Topic-Propositional%20Logic%20%26%20SAT-2da44e?style=for-the-badge)

<a href="poster/ICS253_PINNs_and_Formal_Logic_Poster.pdf"><img src="assets/poster-preview.png" alt="Poster preview" width="900"></a>

[Open the poster (PDF)](poster/ICS253_PINNs_and_Formal_Logic_Poster.pdf)

</div>

---

## Course Context

This repository holds the research poster by Adib Alqurashi et al. for **ICS 253: Discrete Structures** (Term 261, Section 1) at King Fahd University of Petroleum and Minerals (KFUPM). The poster is titled *Mathematics Behind AI and Automated Reasoning: Physics-Informed Neural Networks and Formal Logic*. The instructor is Dr. Muhammad Adil Sadiq.

## Team

| Role | Name | Contribution |
| --- | --- | --- |
| Lead author | Adib Alqurashi (202565030) | Step 1: heat equation and physics-informed neural network |
| Co-author | Abdulrahman Alzuraiy | Step 2: propositional logic and SAT check |
| Co-author | Fares Al Hazza | Step 2: propositional logic and SAT check |

## Overview

A controller decides whether equipment may run, and its decision depends on a temperature that a model predicts. If the rule behind the decision is wrong, hot equipment can run. Our poster answers this safety question with discrete mathematics, supported by a neural network.

1. **Supporting part: prediction.** A **physics-informed neural network (PINN)** learns how a rod cools, using the heat equation and the known temperatures at the ends and at the start. Its predictions are compared with the exact solution, which gives the size of the prediction error.
2. **Core part: verification.** The alarm rule is written in **propositional logic** and checked with **Boolean satisfiability (SAT)**. The check finds a case where a small prediction error lets hot equipment run, and it proves that a guarded rule with a margin is safe when the error is bounded.

```mermaid
flowchart LR
    A["Heat equation<br/>u_t = alpha u_xx"] --> B["PINN<br/>learns u(x, t)"]
    B --> C["Compare with<br/>exact solution"]
    B --> D["Predicted temperature<br/>feeds an alarm rule"]
    D --> E["SAT check<br/>C and not S"]
    E --> F["Counterexample found<br/>then add a margin"]
```

## Key Facts

| Item | Value |
| --- | --- |
| Heat equation | $u_t = \alpha u_{xx}$ with $\alpha = 0.15$ |
| Boundary and initial conditions | $u(0,t) = u(1,t) = 0$ and $u(x,0) = \sin(\pi x)$ |
| Exact solution | $u(x,t) = \sin(\pi x)\, e^{-\alpha \pi^2 t}$ |
| Network | 18 hidden units |
| Training points | 484 interior, 49 at the start time, 98 along the two ends (631 in total) |
| Optimizer | L-BFGS, 1,600 iterations |
| Training loss | From about 6 down to 0.00011 |
| Evaluation grid | 22,801 points |
| Relative error on the grid | About 0.18% |
| Largest error on the grid | 0.0031 |
| Hazard threshold | True temperature of at least 0.70 |
| Assumed prediction error bound | 0.05 |
| Original alarm cutoff and guarded cutoff | 0.70 and 0.65 |

## Method

### 1. The PINN for the heat equation

A rod of length one has both ends held at zero on a normalized temperature scale. At the start, the center is hottest, and heat moves toward the colder ends. The network takes a position and a time and returns a temperature $u_\theta(x,t)$, where $\theta$ stands for all adjustable weights.

For each interior training point, the **residual** measures how far the prediction is from satisfying the heat equation:

$$r_\theta(x,t) = \frac{\partial u_\theta}{\partial t} - \alpha \frac{\partial^2 u_\theta}{\partial x^2}$$

The known starting and endpoint temperatures give two more checks. The three checks are combined into one weighted loss, where $L_r$ is the average squared residual, $L_i$ the average squared starting-temperature error, and $L_b$ the average squared endpoint error:

$$\mathcal{L}(\theta) = L_r + 10\,L_i + 10\,L_b$$

<div align="center">
<img src="assets/training-pipeline.png" alt="Training pipeline of the physics-informed network" width="620">
<br><em>Figure 1. Training the physics-informed network.</em>
</div>

### 2. Logic and satisfiability

A proposition is a statement that is either true (1) or false (0). The implication $p \rightarrow q$ is false only when $p$ is true and $q$ is false, so it is equivalent to $\lnot p \lor q$. A formula is satisfiable if some assignment of truth values makes it true: for example, $(p \lor q) \land \lnot p$ is satisfiable with $p = 0$ and $q = 1$, while $p \land \lnot p$ is unsatisfiable.

Let $C$ be the controller rule and $S$ the safety rule. Since $\lnot(C \rightarrow S) \equiv C \land \lnot S$,

$$C \text{ guarantees } S \iff C \land \lnot S \text{ is unsatisfiable.}$$

A satisfying assignment is a counterexample that shows how the failure occurs.

## Results

### Heat equation benchmark

<table>
<tr>
<td align="center" width="50%"><img src="assets/exact-vs-pinn.png" alt="Exact and predicted temperatures at four times"><br><em>Figure 2. Exact and predicted temperatures at four times.</em></td>
<td align="center" width="50%"><img src="assets/training-loss.png" alt="Training loss over 1,600 updates"><br><em>Figure 3. Training loss over 1,600 updates.</em></td>
</tr>
</table>

The solid curves show the exact temperature and the circles show the PINN prediction at selected positions. The middle of the rod stays hottest as it cools, and the two sets of results are close enough to overlap.

<table>
<tr>
<td align="center" width="50%"><img src="assets/rod-cooling-heatmap.png" alt="How the rod cools over time"><br><em>Figure 4. How the rod cools over time.</em></td>
<td align="center" width="50%"><img src="assets/error-map.png" alt="Where predictions differ from the exact answer"><br><em>Figure 5. Where predictions differ from the exact answer.</em></td>
</tr>
</table>

In Figure 5 the legend multiplies the gap by 1,000, so a color value of 3 represents an error of 0.003 in normalized temperature. The relative error on the grid, which compares the size of the prediction errors with the size of the exact temperatures on the same grid, was about 0.18%, and the largest error found was 0.0031.

A grid checks many locations and times, but the error can still be larger between tested points. A safety guarantee needs an error bound that holds throughout the range where the controller will operate.

### Verifying a thermal safety interlock

Let $R$ be a run request, $F$ a sensor fault, $H$ a true temperature of at least 0.70, $A$ an alarm, and $E$ permission to run. The controller and the safety rule are:

$$E = R \land \lnot F \land \lnot A, \qquad S:\; (H \lor F) \rightarrow \lnot E$$

**Finding a failure.** The original alarm turns on at a predicted temperature of 0.70. If the prediction is 0.68 and the true temperature is 0.72, the alarm stays off although the equipment is too hot. With a run request and no sensor fault, operation is allowed.

<div align="center">
<img src="assets/interlock-and-truth-table.png" alt="Boolean interlock and truth table" width="760">
</div>

| $H$ | $A$ | $E$ | Violation |
| :-: | :-: | :-: | :-: |
| 0 | 0 | 1 | 0 |
| 0 | 1 | 0 | 0 |
| **1** | **0** | **1** | **1** |
| 1 | 1 | 0 | 0 |

The highlighted row is the unsafe case: the equipment is too hot, no alarm is raised, and operation is permitted.

**Adding a margin.** Suppose the prediction can be off by at most 0.05. Turning the alarm on at a predicted temperature of 0.65 gives:

$$\hat{u} < 0.65 \;\Longrightarrow\; u \le \hat{u} + 0.05 < 0.70$$

Every true hazard then triggers an alarm, which gives the constraint $H \rightarrow A$. The SAT check is run on the formula $C \land \lnot S \land (H \rightarrow A)$. If $E$ is true, then $F$ and $A$ are false, and $\lnot S$ forces $H$ to be true. The constraint then forces $A$ to be true, which is a contradiction. The formula is unsatisfiable, so no allowed input violates the safety rule under the assumed bound.

The bound of 0.05 is an assumption, not a proven property of the network. The largest error measured on the evaluation grid is 0.0031, so the assumed bound is about 16 times larger and therefore conservative. The grid does not cover every point between samples. For an error bound $\varepsilon$, the guarded cutoff is $0.70 - \varepsilon$. A larger bound makes the alarm sound earlier and blocks more safe operation.

| Error bound $\varepsilon$ | Guarded cutoff |
| :-: | :-: |
| 0.0031 (measured grid maximum, not a guarantee) | 0.6969 |
| 0.01 | 0.69 |
| 0.05 (used in the poster) | 0.65 |
| 0.10 | 0.60 |

<div align="center">
<img src="assets/safety-margin-plot.png" alt="Permitting operation with a bounded prediction error" width="620">
</div>

## Conclusion

The logic check found a case where a small prediction error lets hot equipment run, and it proved that a guarded alarm removes that case when the error is bounded. The PINN supplied an accurate prediction and its measured error. Future work would prove the error bound over the full operating range and test how the controller handles delayed readings and restarts.

## Building the Poster

The poster is 36 by 48 inches in portrait orientation and follows the ICS 253 poster template. It follows the course rules: 26 to 32 pt body text, 36 to 48 pt section headings, and a 70 to 90 pt title. Its source is in `poster/source/` and requires XeLaTeX with the TeX Gyre Termes and Latin Modern Math fonts, both included in TeX Live.

```bash
cd poster/source
xelatex ICS253_PINNs_and_Formal_Logic_Poster.tex
```

The safety-margin plot is generated by a Python script that requires Matplotlib:

```bash
cd poster/source/figures
python3 make_safety_plot.py
```

## Repository Structure

```text
pinn-heat-equation-formal-logic/
├── poster/
│   ├── ICS253_PINNs_and_Formal_Logic_Poster.pdf
│   └── source/
│       ├── ICS253_PINNs_and_Formal_Logic_Poster.tex
│       ├── assets/         Logos and figures used by the poster
│       └── figures/        Script and output of the safety-margin plot
├── assets/                 Figures used in this README
├── LICENSE
└── README.md
```

The poster is written in LaTeX. The training code is not included in this repository.

## References

1. M. Raissi, P. Perdikaris, and G. E. Karniadakis (2019). Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations. *Journal of Computational Physics*, 378, 686-707. doi:10.1016/j.jcp.2018.10.045.
2. G. E. Karniadakis et al. (2021). Physics-informed machine learning. *Nature Reviews Physics*, 3, 422-440. doi:10.1038/s42254-021-00314-5.
3. A. Biere, A. Cimatti, E. M. Clarke, and Y. Zhu (1999). Symbolic Model Checking without BDDs. *TACAS*, 193-207. doi:10.1007/3-540-49059-0_14.

## Author

**Adib Alqurashi** et al.

[![GitHub](https://img.shields.io/badge/GitHub-adib--alqurashi-181717?style=flat-square&logo=github)](https://github.com/adib-alqurashi)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Adib%20Alqurashi-0A66C2?style=flat-square&logo=linkedin)](https://www.linkedin.com/in/adib-alqurashi-347527444/)
