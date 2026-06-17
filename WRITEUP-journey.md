# What I built applying to GSoC 2026

I applied to Google Summer of Code this year and didn't get in. This is what I made along the
way, and why I think it was worth doing regardless.

GSoC pairs students with open-source organizations for a summer of paid work. The application
isn't a form — for the kind of projects I wanted, each org makes you complete a real
evaluation task first: train a model, write it up, submit code. I went after machine learning
for physics, and I ended up completing four of these across three organizations.

## The work

**SYMBA (ML4Sci)** was the one I cared about most. The problem is oddly beautiful: take a
Feynman amplitude — the symbolic expression physicists write for a particle interaction — and
predict its squared form, which is what you actually need for cross-section calculations.
Framed as machine translation, one string of physics in, another out.

The interesting part was the tokenizer. Standard subword tokenizers shred physics variables:
`s_12` becomes `s`, `_`, `12`, and the symbol's meaning evaporates. I wrote a greedy
longest-match tokenizer with a closed 192-token vocabulary that hit zero unknown tokens across
the entire dataset. Then I built two models: a standard Transformer baseline, and a variant
using **Titans**, a neural-memory architecture from early 2025. The memory layer was supposed
to help with long-range dependencies, and it did — but specifically on QCD, where sequences
run past 2,000 tokens. It pushed QCD exact match from 79% to 83% and token accuracy up more
than 15 points, for about 10% more parameters. On the short QED problems the plain Transformer
stayed ahead. That split is the honest result, and I reported it that way rather than cherry-
picking the win.

**ATLAS (CERN-HSF)** was calorimeter energy reconstruction — recovering deposited energy from
detector pulses, fast enough for the High-Luminosity LHC. I compared linear methods against the
detector's standard Optimal Filter and cut RMS relative error by roughly 95%. The ATLAS mentors
reviewed it and called it "very good," noting they liked the reasoning about the problem.

**LHCb (CERN-HSF)** was another calorimeter, four architectures deep — linear, MLP, CNN,
transformer. The finding I liked best was negative: the linear model turned out to be
statistically identical to just summing the energy with a calibration constant. It learned
nothing. The deeper models learned shower shape.

**RenAIssance (HumanAI)** was OCR for 17th-century Spanish books, print and handwriting. I built
a detection-to-recognition-to-correction pipeline. The result that taught me something was the
part that failed: dropping an LLM on the end to "clean up" the text made it worse, because the
model helpfully modernized historical spellings that were supposed to stay as they were.

There's a fifth thing here too. To run all of this, I built a [17-agent
system](tools/gsoc-agent-system/) that researched the organizations, read their codebases,
pulled literature, and helped draft the proposals. It's the most unusual artifact in the repo,
and it's the one I'm most likely to turn into something standalone.

## On not getting in

I want to be straight about this. With SYMBA, I had a genuine back-and-forth with the mentor —
multiple rounds, real feedback on my proposal, a "good proposal" at the end and concrete
suggestions I incorporated. ATLAS rated my submission "very good." None of that converted to a
slot.

That used to feel like a contradiction. It isn't. GSoC has far more strong applicants than
slots, and "strong and rejected" is the median outcome, not a failure state. The mentors told
me the work was good. I believe them, and the artifacts back it up.

What I controlled, I did well: I finished four evaluation tasks, got positive reviews from two
organizations, and produced code and reports I'm happy to put my name on. What I didn't control
— the number of available slots — went the other way.

## What's next

The work doesn't expire because a summer program said no. Two directions:

- **SYMBA into something real.** The Titans result has room to grow. The proposal already maps
  out MIRAS-based memory variants and scaling to larger amplitude datasets. I want to turn the
  evaluation code into a clean, reproducible library and a short writeup, and contribute to the
  upstream SYMBA project directly — GSoC was never the only door to that.

- **The agent system into a tool.** Most people applying to programs like this have notebooks.
  Almost nobody built a multi-agent system to run their application. That's worth releasing.

If you're a mentor, a researcher, or someone who just likes this corner of ML-for-physics, the
code is all here and the project READMEs go deep. I'd genuinely like to hear from you.

— Anmol Sen
