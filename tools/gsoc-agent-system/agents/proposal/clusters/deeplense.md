# Proposal Context — DEEPLENSE

## Anmol's Angle
Lead project: **Face Sentinel** (CNN-ViT hybrid, 92.74% acc) — shows image deep learning competence.
Secondary: M.Sc. Physics enables understanding of lensing geometry and physical constraints.
Diffusion model differentiator: flow matching over standard DDPM (better geometry, cleaner training).

## "About Me" Framing
"My Face Sentinel project involved building a CNN-ViT hybrid for image analysis, demonstrating
experience with deep learning on image data. My physics background gives me understanding of
gravitational lensing geometry — Liouville's theorem, Einstein radius, lens equations — 
that informs physically meaningful model design choices."

## "Project Understanding" Must Cover
- What strong gravitational lensing is and why it matters (dark matter, cosmology)
- The lens equation and Einstein radius as key physical parameters
- Why diffusion models are well-suited (generative model for rare, structured images)
- The imbalance problem (lensed images are rare in training data)
- Physical constraints: isotropy → rotation/flip augmentation valid; surface brightness conservation

## "Proposed Approach" Differentiator
Flow matching instead of DDPM: geometrically cleaner, faster training, better reconstruction.
Physics-informed conditioning on lensing parameters (Einstein radius, ellipticity).
Evaluation includes Einstein radius reconstruction error, not just FID/SSIM.

## "Why Me" (3-4 sentences)
Reference Face Sentinel (image DL), physics background (lensing geometry), flow matching choice, test task result.

## Mentor's Likely Priority
DEEPLENSE has many applicants — need to stand out. Physical understanding of lensing + non-obvious architecture choice (flow matching) + strong image DL background is the combination to emphasize.
