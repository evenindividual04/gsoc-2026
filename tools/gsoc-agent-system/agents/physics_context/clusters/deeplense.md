# Physics Context — DEEPLENSE (Gravitational Lensing + Diffusion)

## Core Physics
- **What's happening:** Massive objects bend light from background sources
- **Strong lensing:** Produces arcs, Einstein rings, multiple images
- **Einstein radius:** θ_E = sqrt(4GM D_ls / c² D_l D_s) — key lensing parameter
- **Lens equation:** β = θ - α(θ) where β = source position, θ = image position, α = deflection

## Observable Features
- Einstein rings: circular arcs when source/lens/observer aligned
- Multiple images: same source appearing multiple times
- Magnification: lensed sources appear brighter
- Shear: distortion of background galaxy shapes

## Physical Constraints
- Lensing preserves surface brightness (Liouville's theorem)
- Magnification = 1/|det(A)| — Jacobian of lens mapping
- Isotropic: rotation/flip augmentation is physically valid
- Color not physically meaningful for reconstruction → grayscale fine

## Diffusion Model Context
- Goal: denoise lensed images, reconstruct source, or generate realistic lensed images
- Conditioning: on lens parameters (Einstein radius, ellipticity) for controlled generation
- Evaluation: beyond SSIM/PSNR — check if inferred lensing parameters are physically plausible

## Key Metrics with Physical Meaning
- Einstein radius error: Δθ_E / θ_E < 5% is good performance
- Source fidelity: does reconstructed source look like a realistic galaxy?
- False arc rate: does model hallucinate arcs that aren't there?

## Why This Is Hard
- Lensed images are rare in training → class imbalance
- Diffusion must learn both lensing geometry and source distribution simultaneously

## What Other Agents Should Take From This
- **Architecture:** Flow matching preferred over DDPM (better geometry); condition on lensing params
- **Data:** Rotation/flip augmentation valid; normalize carefully; check for FITS format
- **Eval:** Include Einstein radius reconstruction error alongside FID/SSIM
- **Proposal:** Lead with lensing physics; mention Liouville's theorem; physical conditioning as differentiator
