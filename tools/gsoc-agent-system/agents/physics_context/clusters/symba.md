# Physics Context — SYMBA (Squared Amplitude Prediction)

## Core Physics
- **Goal:** Predict |M|² — the squared matrix element (scattering amplitude)
- **Why it matters:** |M|² determines interaction rates, cross-sections, observable predictions
- **Scale:** |M|² spans many orders of magnitude → always work in log space

## Mathematical Structure
- |M|² = sum over Feynman diagrams of (amplitude × complex conjugate)
- Tree-level: exact analytic results exist for simple processes — use for validation
- Loop-level: multi-scale, very complex expressions

## Known Analytic Results (Validation Ground Truth)
- e+e- → μ+μ-: |M|² = e⁴(1 + cos²θ) — QED tree-level, must match exactly
- qq̄ → gg: known analytic form
- If model gets these wrong, something is fundamentally broken

## Symmetries / Conservation Laws to Check
- Crossing symmetry: related processes have related amplitudes
- Gauge invariance: amplitude must be gauge invariant
- CP symmetry: |M(a→b)|² = |M(b̄→ā)|² for CP-conserving processes

## Input Representation
- Particle process as tokens (NLP-style)
- 4-momenta of incoming/outgoing particles
- Particle species via PDG codes

## Why Titans Architecture
- Amplitude expressions are long (many particles, many terms)
- Standard attention is O(n²) — expensive for long sequences
- Titans uses memory-efficient attention for long sequences — directly motivated

## What Other Agents Should Take From This
- **Architecture:** Add physics constraint validation layer; output in log space
- **Data:** Normalize in log space, group by process type
- **Eval:** Test on known analytic cases first; report % predictions within 10% and 1% of truth
- **Proposal:** Lead with domain understanding of Feynman diagrams; mention validation against analytic results as differentiator
