# Raw Paper Digest: From Hitter to Player — Separating Motor Execution and Strategy in Competitive Humanoid Table Tennis (`arXiv:2610.14067`)

Sanitized full-text digest extracted on `2026-12-10` from `https://arxiv.org/abs/2610.14067`, `https://arxiv.org/html/2610.14067v1`, and the companion project website `https://mufanmufan.github.io/hitter-to-player/`. No implementation code exists publicly (`"Code Soon"` on project page; paper-only release).

---

## 1. Bibliographic Metadata & BibTeX

- **Title**: *From Hitter to Player: Separating Motor Execution and Strategy in Competitive Humanoid Table Tennis*
- **Authors**: Fanrong Dong$^{1,6,\dagger}$, Ziyi Sun$^{2,6,\dagger}$, Ziqi Han$^{3,6}$, Junhan Sun$^{1,6}$, Lei Ye$^{4,6}$, Zetong Jing$^{1,6}$, Hao Zhao$^{5,6,*}$, Shaoxun Liu$^{1,*}$, Rongrong Wang$^1$ ($\dagger$ equal contribution, $*$ corresponding authors)
- **Affiliations**: $^1$Zhejiang University; $^2$Ocean University of China; $^3$Tongji University; $^4$Shanghai Innovation Institute; $^5$Tsinghua University; $^6$RoboParty Lab
- **arXiv Identifier & Version**: `arXiv:2610.14067v1 [cs.RO]` (Submitted `2026-10-07`; `8` pages, `7` figures)
- **DOI**: `https://doi.org/10.48550/arXiv.2610.14067`
- **Venue Attribution Note**: `arXiv:2610.14067v1` does not state an accepted conference venue; `Roboparty/RP1/README.md` cites it under `*ICRA*` (no year).
- **URLs**:
  - Abstract: `https://arxiv.org/abs/2610.14067`
  - Full HTML: `https://arxiv.org/html/2610.14067v1`
  - PDF: `https://arxiv.org/pdf/2610.14067`
  - Project Page: `https://mufanmufan.github.io/hitter-to-player/`
  - Code Status: **Paper-only** (project page lists `"Code Soon"`; no public GitHub repository linked)

```bibtex
@misc{dong2026hitterplayerseparatingmotor,
      title={From Hitter to Player: Separating Motor Execution and Strategy in Competitive Humanoid Table Tennis},
      author={Fanrong Dong and Ziyi Sun and Ziqi Han and Junhan Sun and Lei Ye and Zetong Jing and Hao Zhao and Shaoxun Liu and Rongrong Wang},
      year={2026},
      eprint={2610.14067},
      archivePrefix={arXiv},
      primaryClass={cs.RO},
      url={https://arxiv.org/abs/2610.14067},
}
```

---

## 2. System Overview, Coordinate Frame & Strategic-to-Motor Interface (Section III)

- **Physical & Sensing Setup**: **Unitree G1** humanoid robot (`29` actuated joints), standard table-tennis table, racket, and an external **`100 Hz`** ball tracker. Real-world human–robot deployment adds an external motion-capture system providing the human opponent's planar $(x, y)$ position.
- **Multi-Timescale Rates**:
  - Ball tracker measurements: **`100 Hz`**
  - Learned whole-body motor policy $\pi_L$: **`50 Hz`**
  - Strategic target-selection policy $\pi_H$: **event-driven** (once per stroke event $k$)
- **Canonical Player-Oriented Table Frame**: Both simulated players observe the same near-side abstract task. Player A uses the table frame directly; Player B transforms table-relative positions and velocities by $R = \operatorname{diag}(-1, -1, 1)$ ($180^\circ$ rotation about the table vertical axis), so both policies receive near-side player coordinates and far-half landing targets.
- **Persistent Strategic-to-Motor Interface (Equation 1)**:
  $$z_k \sim \pi_H(\cdot \mid \mathbf{s}_k), \qquad \mathbf{g}_k = \mathbf{c}_{z_k} + \boldsymbol{\epsilon}_k$$
  $$\mathbf{u}_t = \mathcal{P}(\hat{\mathbf{b}}_t, \mathbf{g}_k), \qquad \mathbf{a}_t = \pi_L(\mathbf{x}_t^L, \mathbf{u}_t, \mathbf{g}_k)$$
  $$\mathbf{q}_t^{\mathrm{cmd}} = \operatorname{clip}\!\left(\mathbf{q}^{\mathrm{default}} + \boldsymbol{\alpha}_a \odot \mathbf{a}_t\right)$$
  - $\mathbf{s}_k \in \mathbb{R}^{21}$: stroke-level strategic state; $z_k \in \{0, \ldots, 8\}$: discrete landing region; $\mathbf{c}_{z_k} \in \mathbb{R}^2$: region center in meters; $\boldsymbol{\epsilon}_k$: bounded training jitter (held constant over stroke $k$).
  - $\mathcal{P}$: fixed model-based strike planner taking estimated ball position/velocity $\hat{\mathbf{b}}_t$ and target $\mathbf{g}_k$, outputting $\mathbf{u}_t$ (task-relative impact and base targets, time-to-strike, and plan validity).
  - $\mathbf{x}_t^L$: robot/task proprioception, recent ball-position history, and previous action.
  - $\mathbf{a}_t \in \mathbb{R}^{29}$: dimensionless joint action; $\boldsymbol{\alpha}_a$: joint-wise action scales (rad); $\mathbf{q}^{\mathrm{default}}$: default-pose offsets; elementwise clipping to $[\mathbf{q}^{\mathrm{soft,min}}, \mathbf{q}^{\mathrm{soft,max}}]$, tracked by joint-level PD control.
  - **Isolation Invariant**: Opponent position enters **only** $\pi_H$, preventing direct opponent-conditioned placement by $\pi_L$.

### Table I: Capability Comparison (Section II-C)

| Method | Whole-body | Consec. returns | Learned WBC | Onboard vision | Target-conditioned landing | Learned target strategy |
| --- | :---: | :---: | :---: | :---: | :---: | :---: |
| **HITTER** `[4]` | Yes | Yes | Yes | – | – | – |
| **PACE** `[5]` | Yes | Yes | Yes | – | – | – |
| **SMASH** `[6]` | Yes | Yes | Yes | Yes | – | – |
| **Ours (`From Hitter to Player`)** | Yes | Yes | Yes | – | Yes | Yes |

*(Dashes indicate capabilities not demonstrated in the cited system, rather than incapability.)*

---

## 3. Three-Stage Training Architecture (Sections IV–VI)

### Stage I: Landing-Target-Conditioned Motor Control (Section IV)

1. **Ball State Estimation & Perception Timing (Sec. IV-A)**:
   - Strike planner $\mathcal{P}$ estimates ball velocity via a **least-squares fit to `9` measured positions** from a continuously sampled `100 Hz` buffer (normally spanning **`80 ms`**).
   - Motor ($\pi_L$) and strategic ($\pi_H$) observations consume the **`5` latest available ball positions** (normally spanning **`40 ms`**), independent of the `50 Hz` control loop rate. At episode reset, the initial measurement pads the history until new samples arrive.
   - Note: End-to-end camera/tracker-to-actuator pipeline latency (ms) is not numerically reported beyond the `100 Hz` tracker rate and `80 ms` / `40 ms` observation windows.
2. **Model-Based Strike Planner $\mathcal{P}$ & Ball Aerodynamics (Sec. IV-B, IV-D, VIII-B)**:
   - Propagates $\hat{\mathbf{b}}_t$ under **gravity and quadratic aerodynamic drag**, modeling table bounce when encountered and predicting interception at a **fixed strike plane**. Explicitly **omits spin and Magnus forces** (Sec. VIII-B).
   - Stage I training randomizes **ball mass** and samples continuous landing targets with a mixture of **direct, endline-bounce, and sideline-bounce** incoming balls, supplying the same $\mathbf{g}_k$ to both planner and controller.
   - Searches outgoing flight durations $T$ given $\mathbf{g}_k$ subject to **net-clearance** and **racket-speed** constraints. From incoming velocity $\mathbf{v}_{\mathrm{in}}$ and desired outgoing velocity $\mathbf{v}_{\mathrm{out}}^*$, an impact model computes desired racket position $\mathbf{p}_r^*$ (m), velocity $\mathbf{v}_r^*$ (m/s), unit normal $\mathbf{n}_r^*$, planned strike time $t_s^*$ (s), and a **compatible base target locked for the stroke**. Motor observations use transformed task-relative references and time-to-strike rather than absolute timestamp $t_s^*$.
3. **Learned Whole-Body Controller $\pi_L$ & G1 Grounding (Sec. IV-C)**:
   - **Policy network**: `50 Hz` observation-normalized MLP with **ELU** hidden layers **`[512, 256, 128]`**, mapping a **`130`-D observation** (`x_t^L`, `u_t`, `g_k`) to a **`29`-D** dimensionless joint action.
   - **G1 actuation & PD**: Joint angles $\mathbf{q}$ (rad) and velocities $\dot{\mathbf{q}}$ (rad/s) across `29` actuated joints; joint-wise scaling $\boldsymbol{\alpha}_a$, default pose $\mathbf{q}^{\mathrm{default}}$, soft bounds $[\mathbf{q}^{\mathrm{soft,min}}, \mathbf{q}^{\mathrm{soft,max}}]$, and joint-level **PD control**. Exact numeric PD gains ($k_p, k_d$), $\boldsymbol{\alpha}_a$, joint ordering, and Stage I/II PPO hyperparameters are not printed in the paper.
   - **Low-level training reward (Equation 2)**:
     $$r_t^L = \sum_{G \in \mathcal{G}} \sum_{j \in \mathcal{J}_G} w_j r_{j,t} + \lambda_{\mathrm{AMP}}(n) r_t^{\mathrm{AMP}}$$
     where $\mathcal{G} = \{\text{task}, \text{strike}, \text{body}, \text{safety}\}$ covers landing/return outcomes, planner-relative strike/contact quality, posture/recovery, and action/joint-limit/collision penalties; $\lambda_{\mathrm{AMP}}(n) r_t^{\mathrm{AMP}}$ is a scheduled training-only Adversarial Motion Prior term; no reward term uses opponent position.

### Stage II: Interaction-Driven Motor Self-Play (Section V)

- **Dual-Humanoid Rally Environment (Sec. V-B)**: Two Unitree G1 humanoids with independent dynamics, control, sensing, ball history, and planner states play continuous rallies in the canonical frame. Legal handover requires hitter racket contact, net crossing, and first landing on the opponent's half; illegal strokes or invalid robot states terminate the point.
- **Lagged Motor Self-Play (Sec. V-A, V-C)**: Only Player A is updated via PPO; Player B runs a lagged snapshot of Player A's motor actor and observation normalizer, updated at periodic PPO-update boundaries. Crucially, landing targets remain sampled **independently of opponent position**, adapting $\pi_L$ to the recursive launch distribution created by real rallies (Fig. 4) without introducing strategic bias.

### Stage III: Frozen-Motor Strategic Self-Play (Section VI)

- **Frozen Motor Stack**: $\pi_L$, its observation normalizer, $\mathcal{P}$, and joint PD control are completely frozen and shared identically by both players.
- **Table II — Stroke-Level Strategic State $\mathbf{s}_k \in \mathbb{R}^{21}$ (Sec. VI-A)**:

  | Input Group | Dim. | Information Role |
  | --- | ---: | --- |
  | Five ball positions | `15` | Recent trajectory (`5` latest `100 Hz` samples, `~40 ms`) |
  | Self base $xy$ | `2` | Player configuration (canonical frame) |
  | Opponent base $xy$ | `2` | Opponent planar context (simulation or MoCap human) |
  | Previous target $xy$ | `2` | Last landing command $\mathbf{g}_{k-1}$ (actual target incl. jitter) |

- **Action Grid & Jitter (Sec. VI-B)**: `9` discrete regions $z_k \in \{0, \ldots, 8\}$ combining depths **`{0.35, 0.75, 1.10} m`** with lateral coordinates **`{-0.45, 0.0, 0.45} m`**. Training adds uniform/bounded jitter $\boldsymbol{\epsilon}_k$ up to **`±0.05 m` in depth** and **`±0.07 m` laterally** (`0` at evaluation).
- **Event-Driven Transitions (Sec. VI-C)**: Initial receiver picks at point reset; subsequent picks occur at the end of the **first motor step registering opponent racket contact** (samples may straddle contact; no future post-contact window). Transitions link a player's stroke choice to that same player's next decision for irregular-interval GAE; unplayable strokes emit no separate transition.
- **Strategic Network, PPO Hyperparameters & Curriculum (Sec. VI-D)**:
  - Actor & critic: observation-normalized MLPs with **ELU** hidden layers **`[256, 256, 128]`**; actor outputs a **9-way categorical** distribution.
  - PPO hyperparameters: learning rate **`3e-4`**, discount **`γ = 0.99`**, GAE **`λ = 0.95`**, clipping ratio **`0.2`**, **`4` epochs**, **`4` minibatches**, **`32,768` event transitions per update**.
  - Self-play curriculum: randomizes learner side per point; starts against **Center** and **Random** baselines; then initializes a lagged strategic opponent updated from the learner every **`50` PPO updates** (frozen between refreshes).
- **Strategic Reward (Sec. VI-D)**:
  - Terminal outcome: **`+1`** point win, **`-1`** point loss, **`0`** nonterminal.
  - Execution shaping: **`+0.02`** per legal return, plus a legal landing inside the selected region bonus starting at **`0.02`** and **linearly decaying to `0` over the first `2,000` PPO updates**. No handcrafted tactical terms (no opponent distance, corners, displacement, alternation, or depth bonuses).

---

## 4. Benchmarks, Ablations & Real-World Validation (Section VII)

### 4.1 Landing-Target Realization (RQ1, Sec. VII-A, VII-B, Fig. 3a–b)

| Domain | Protocol & Tolerance | Legal First Landings | Within Tolerance (Conditional) | Landing Error (Mean ± Sample SD) | Source |
| --- | --- | ---: | ---: | ---: | --- |
| **Simulation** | `9` targets, continuous command | **`99.2%`** | **`94.3%`** (`<= 30 cm`) | **`15.0 ± 8.4 cm`** | `arXiv:2610.14067v1` Sec. VII-B + project site |
| **Hardware (Unitree G1)** | `9` targets, conditional on legal first opponent-half landings (`<= 45 cm` tolerance) | *Not stated* | **`69.3%`** (`<= 45 cm`, website) | **`36.7 ± 17.1 cm`** (website) | Tolerance `45 cm` in paper Sec. VII-A; numeric % and mean±SD from project website (`Fig. 3b` plots distribution in paper) |

*Note*: Paper Sec. VII-A explicitly cautions that simulation (`30 cm`) and hardware (`45 cm`) tolerances are not directly comparable, and hardware error/accuracy is conditional on legal first opponent-half landings rather than measuring end-to-end return rate.

### 4.2 Matched-Budget Prescribed Continuation Ablation (RQ2, Sec. VII-A, VII-C, Fig. 3c, Fig. 4)

- **Controlled Setup**: From the same Stage-I checkpoint, two branches train with identical PPO updates, environment steps, reward definition, strike planner, target sampling, network architecture, optimizer, and LR schedule: (1) **Prescribed continuation** (retains Stage-I prescribed incoming-ball distribution) vs. (2) **Interaction-driven motor self-play** (Stage-II closed-loop dual-G1 rallies).
- **Evaluation**: `30,000` rallies per checkpoint per seed across **`8` seeds** (means ± `1` SEM) against one fixed opponent; unsuccessful returns at each stroke index count as failures.
- **Outcome**: Interaction-driven self-play achieves consistently higher target-landing accuracy and higher legal-return rate across rally depth than both Stage I and matched-budget prescribed continuation (plotted in Fig. 3c; numeric per-stroke tables are not printed).

### 4.3 Strategic Cross-Play Under Matched Execution (RQ3, Sec. VII-A, VII-D, Fig. 5)

All selectors share the exact same frozen motor actor, observation normalizer, planner, and PD controller. At evaluation, $\boldsymbol{\epsilon}_k = \mathbf{0}$ (exact region centers), learned selector uses categorical argmax, motor actor uses deterministic Gaussian mean; **`8` seeds × `200` simulated points** per unordered pair, balanced across side and initial receiver:

| Matchup (Matched Frozen Motor Stack) | Baseline Definition | Learned Strategy Point Win Rate (Mean ± Sample SD) |
| --- | --- | ---: |
| **Learned vs. Center** | Always selects Zone 4 center $\mathbf{c}_4 = (0.75, 0)\text{ m}$ | **`88.9 ± 1.4%`** *(abstract: `89%`)* |
| **Learned vs. Random** | Deterministic hash across seed/env/episode/index/side | **`81.9 ± 2.0%`** *(abstract: `82%`)* |
| **Learned vs. Away** | Opponent-aware rule picking region center farthest from opponent | **`73.1 ± 4.3%`** *(abstract: `73%`)* |

### 4.4 Controlled Target-Selection Sensitivity (RQ4, Sec. VII-E, Fig. 6)

- Using `500` categorical samples per condition with ball history, self base $xy$, and other inputs held fixed (`0–0.3` color scale on project site):
  - Varying opponent lateral position alone (previous target centered) shifts selection roughly **opposite the opponent**.
  - Varying previous landing target alone (opponent centered) shifts next-target selection roughly **opposite the previous target**.
  - Demonstrates local sensitivity to both inputs without isolating each input's causal share of win rate.

### 4.5 Real-World Human–Robot Matches (Sec. VII-F, Fig. 7 vs. Project Website)

- **Hardware Deployment**: Frozen $\pi_L$, normalizer, planner, and PD controller on **Unitree G1**, with `100 Hz` external ball tracking and motion-captured human planar $(x, y)$ position replacing the simulated opponent position in $\mathbf{s}_k$.
- **Paper-Reported Games (`arXiv:2610.14067v1` Sec. VII-F & Fig. 7)**: Reports **three** complete 11-point games against the same recreational human opponent won by G1 with scores **`11–4`**, **`11–6`**, and **`11–9`**, featuring multi-stroke rallies with both forehand and backhand returns.
- **Website Discrepancy (`https://mufanmufan.github.io/hitter-to-player/`)**: The project website displays **four** 11-point human–robot games (`01 11:4`, `02 11:5`, `03 11:6`, `04 11:7`) rather than the three (`11–4`, `11–6`, `11–9`) reported in the arXiv v1 text.

---

## 5. Limitations Stated by Authors & Grounding Gaps (Section VIII-B)

1. **External Perception & MoCap Dependency**: Relies on an external `100 Hz` ball tracker and external motion capture for human planar position (no onboard vision).
2. **Simplified Ball Aerodynamics**: Planner and simulator omit ball spin and Magnus forces.
3. **Coarse Action & Opponent Abstraction**: `9` discrete landing regions cap tactical resolution; planar opponent $(x, y)$ omits body pose, motion intent, and identity, leaving no persistent opponent model.
4. **Fixed Serve & Single Opponent Evaluation**: Serving uses a fixed target; hardware matches were evaluated against only **one** recreational human player.
5. **Unpublished Parameters & Code**: Numeric PD gains ($k_p, k_d$), action scales $\boldsymbol{\alpha}_a$, joint ordering, Stage I/II PPO hyperparameters, and per-term motor reward weights $w_j$ are not printed in the paper, and no code or weights are publicly released (`"Code Soon"`).
