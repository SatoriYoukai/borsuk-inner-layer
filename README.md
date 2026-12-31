# Cycles and rays in the strict inner layer of a four-dimensional diameter graph

Siyuan Li · [Paper](main.pdf) · [Source](main.tex) · [Ten-point example](supplement.pdf) · [Verifier](verify.py) · [Checksums](SHA256SUMS)

A compact four-dimensional counterexample to Borsuk’s conjecture would force a cycle or an infinite simple path of diameter edges strictly inside a ball chosen in the proof. The [ten-point example](supplement.pdf) shows how a seven-cycle can meet the angular condition even when four parts suffice.

[Chen Zhisui’s public post of 30 December 2026](https://github.com/SatoriYoukai/SatoriYoukai/issues/1) prompted this paper. Chen described a reduction to an inner diameter edge whose two ends are nonleaves in the **whole** diameter graph. His post does not specify the layer or the choice of center. We use the active-chord threshold from [Lemma 3 of his upper-bound paper](https://hexagonmath.org/pdf/2612.05638v1#page=4). It is unclear whether Chen uses the same layer.

The paper adapts the projection and equal-radius arguments from Sections 3.1–3.3 of Chen’s paper ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). We change the center condition and the treatment of the cap to keep the remaining compact set strictly inside the critical sphere.

**Contributions.** Siyuan Li organized the project and set its goals and review criteria. OpenAI Codex with GPT models developed the proofs, wrote both papers and the verifier, and carried out the internal reviews. Google Antigravity with Gemini 4 Neon assisted with the preliminary exploration of the spindle graph in the supplement. There has been no independent human verification. We make no priority claim.

## What the theorem says

Suppose a compact set $K$ of diameter one in four-dimensional Euclidean space has no partition into at most five parts of diameter strictly less than one. For a center $O$, put

$$
t(O)=\max_{x,y\in K,\ |x-y|=1}\min\{|x-O|^2,|y-O|^2\}.
$$

[Theorem 1](main.pdf#page=1) gives a choice of $O$ with $1/4<t(O)<1/2$ for which the strict inner layer $|x-O|^2<t(O)$ contains a simple cycle or a one-way infinite path with distinct vertices. Every step has length exactly one. Both ends of some edge therefore have a second neighbor **in the same strict inner layer**.

The cycle or path lies in a compact subset of that layer that cannot be covered by three sets of diameter strictly less than one. After projection to a fixed plane chosen using an active chord, the signed angular deviation from the antipodal direction averages at least $\pi/3$ on every nonempty initial segment, repeating the cycle if needed. [Lemma 2](main.pdf#page=2) explains how the proof passes from finite graphs to actual diameter edges.

The proof selects a center and gives no guarantee for a prescribed one, even the center of a smallest enclosing ball. The bound on $t(O)$ does not require all of $K$ to lie in the open ball of radius $1/\sqrt{2}$ about $O$. For a nonclosed set, normalization and passage to the closure give witnesses in the closure. This is a necessary condition for a counterexample. The four-dimensional Borsuk problem remains open.

## Why the condition is not sufficient

For a finite counterexample, the proof would give a cycle with average signed deviation strictly greater than $\pi/3$. Such a cycle in the construction has at least seven edges.

[A ten-point test for the strict inner layer](supplement.pdf) gives a set whose strict inner layer needs four colors and contains a seven-cycle. Every step of that cycle has signed deviation greater than $\pi/3$. The **whole set still admits a strict four-coloring**. Thus the layer and the angular obstruction alone cannot certify a counterexample.

The supplement uses a contraction argument to turn approximate coordinates into an exact realization ([source](supplement.tex)). To verify the integer inequalities in that argument, run `python -IBS verify.py` from this directory with CPython 3.10 or later. The [script](verify.py) uses only the standard library.

## Rebuilding

Run `sha256sum -c SHA256SUMS` before rebuilding. Both PDFs were built with Tectonic 0.17.0. The timestamp is a build constant.

~~~sh
SOURCE_DATE_EPOCH=1798682400 tectonic main.tex
SOURCE_DATE_EPOCH=1798682400 tectonic supplement.tex
~~~
