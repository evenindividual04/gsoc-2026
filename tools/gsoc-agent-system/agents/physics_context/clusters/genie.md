# Physics Context — GENIE (Graph Anomaly Detection)

## Core Physics
- **Goal:** Detect Beyond Standard Model (BSM) signals in particle collision data
- **Data:** Collision events as graphs — particles are nodes, interactions are edges
- **Signal vs background:** Signal = rare BSM process; background = Standard Model (overwhelming majority)
- **Key challenge:** Highly imbalanced — signal events are O(1%) or less

## Relevant Observables
- 4-momentum: (E, px, py, pz) — prefer Lorentz invariant quantities
- Invariant mass: sqrt(E² - |p|²) — conserved, useful feature
- ΔR = sqrt(Δη² + Δφ²) — angular separation, natural edge weight
- pT (transverse momentum), η (pseudorapidity), φ (azimuthal angle)

## Physical Constraints to Enforce
- Energy-momentum conservation: sum of 4-momenta conserved across event
- Charge conservation
- Lorentz invariance: features should be Lorentz scalars or transform correctly

## Graph Construction
- Common: k-NN in (η, φ) space
- **Recommended differentiator:** ΔR-based edges (connect if ΔR < threshold) — physically motivated, mentors notice

## Anomaly Score
- Reconstruction error = how "unusual" the event is
- High error → BSM candidate
- Validation: check that highest-scoring events are physically interesting, not just noisy

## What Other Agents Should Take From This
- **Architecture:** Use ΔR edges, consider physics-informed loss (energy conservation penalty)
- **Data:** Normalize 4-vectors, compute ΔR as edge feature
- **Eval:** Report signal efficiency at fixed background rejection (e.g., ROC at 1% FPR)
- **Proposal:** Lead with BSM detection framing, mention Lorentz invariance in feature design
