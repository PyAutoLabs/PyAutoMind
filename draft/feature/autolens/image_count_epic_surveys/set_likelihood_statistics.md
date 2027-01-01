# Set likelihoods for observed vs predicted lensed images that differ in number

Labels used throughout: **[S]** = taken from the cited source. **[D]** = my own derivation. **[N]** = checked numerically here (numpy/JAX scripts in `/tmp/claude-0/s/718257186192/scratchpad/r2/py/`: `setlik.py`, `t1.py`–`t5.py`). All logs are natural; "Δχ²" means −2 ΔlnL.

## 1. What is the exact likelihood for a set of n observed images given m model images?

### Takeaway
The exact likelihood is the standard random-finite-set (RFS) "multi-object likelihood": a multi-Bernoulli over model images convolved with Poisson clutter. It is a sum over partial one-to-one assignments. It is finite for every (n, m), including m = 0 and n > m, and integrates to one over all sets. A subset dynamic programme (DP) computes it exactly in m·n·2^(n−1) multiply-adds (400 for 5×5, 20,480 for 8×20), with fixed shapes and finite gradients.

### Cited Findings
- **[S]** With detections independent given the objects and independent Poisson clutter of intensity κ, the multi-object likelihood is g(Z|X) = e^(−⟨κ,1⟩) κ^Z Σ_θ Π_ℓ ψ_Z(x_ℓ, ℓ; θ). Here ψ = p_D(x) g(z_θ(ℓ)|x)/κ(z_θ(ℓ)) if object ℓ is assigned a measurement and 1 − p_D(x) if θ(ℓ) = 0. θ may not give two objects the same measurement — [Vo, Vo & Hoang, arXiv:1506.00821, Eqs. 2–3](https://arxiv.org/abs/1506.00821)
- **[S]** Mahler writes the per-association likelihood with the same ingredients (p_D, sensor density f(z|x), Poisson clutter intensity κ) and includes an appendix on normalisation of measurement-to-track-association likelihoods — [Mahler, arXiv:1701.07078, §6 and §11](https://arxiv.org/abs/1701.07078)
- **[S]** If a likelihood matrix is extended with diagonal blocks for missed detections, the normalising sum over hypotheses is a matrix permanent. Exact methods such as Ryser's scale exponentially with matrix size — [arXiv:1807.06480](https://arxiv.org/abs/1807.06480)

### Inferences

**1a. Formula for lensing [D, specialising the sourced RFS formula].**
Notation: data d_i (i = 1..n), model images θ_j with magnification μ_j (j = 1..m).
- p_j = p_D(μ_j F, θ_j): detection probability; F is the source flux.
- g_ij: density of datum i if it comes from model image j. For position only, g_ij = N(d_i; θ_j, Σ_i). With other data, multiply by a flux term N(f_i; μ_j F, s_i²) and a delay term N(t_i; T0 + τ_j, σ_t,i²).
- κ_i = κ(d_i): spurious-detection density. For Λ expected spurious points uniform over area A, κ = Λ/A (× a flux density for spurious sources if fluxes are used). Λ = ∫κ.

> **L(D|M) = e^(−Λ) Σ_σ [ Π_{i matched} p_σ(i) g_{iσ(i)} ] · [ Π_{i unmatched} κ_i ] · [ Π_{j unused} (1 − p_j) ]**

σ runs over all partial injections {1..n} → {1..m} ∪ {unmatched}: each model image is used at most once. The number of terms is Σ_k C(n,k) C(m,k) k!: 7 (2×2), 209 (4×4), 1,546 (5×5), 1,441,729 (8×8), 9.1×10⁹ (8×20) [N].

More general and safer form [D]: replace p_j g_ij by **w_ij = density of "image j is detected AND yields datum i"**, and 1 − p_j by **u_j = 1 − ∫ w_ij dd_i**. This avoids the p_D double-counting trap in section 3.

**1b. Normalisation [D, N].** This is a set density: Σ_n (1/n!) ∫ L dd_1…dd_n = 1. The implied count distribution is Poisson-binomial(p_1..p_m) ⊕ Poisson(Λ).
- Numerical check in 1-D with m = 2, p = (0.9, 0.6), Λ = 0.2: ∫L/n! for n = 0–5 agreed with the analytic P(n) to 8 decimals. The cumulative total was 0.99996836 at n = 5; the remainder is the n ≥ 6 Poisson tail.
- For an *ordered list* of data, divide by n! (irrelevant to inference).
- Per-datum noise Σ_i is legitimate if the noise level is ancillary (does not depend on which model image produced the point). Its density then cancels. If noise depends on image flux, make it Σ(μ_j F).

**1c. Subset DP [D, N].** Let S be a bitmask of data already explained by model images 1..j:

> F_0(∅) = 1, F_0(S ≠ ∅) = 0
> **F_j(S) = u_j F_{j−1}(S) + Σ_{i∈S} w_ij F_{j−1}(S∖{i})**
> **L = e^(−Λ) Σ_S F_m(S) Π_{i∉S} κ_i**

- Cost: m·n·2^(n−1) multiply-adds and 2^n memory. It is *linear* in m, so padding model images to 20 is cheap. 4×4: 128; 5×7: 560; 8×8: 8,192; 8×20: 20,480.
- All terms are positive, so there is no cancellation (unlike Ryser's inclusion–exclusion). It works in log space with log-sum-exp.
- It never divides by κ or 1 − p, so p_j = 1 and κ = 0 are allowed. Then lnL = −∞ is the honest answer when a datum cannot be explained.
- Per-assignment posterior probabilities are ∂lnL/∂ln w_ij: autodiff returns "which image is which" free of charge.
- Max-product version (replace Σ by max) gives the best assignment including misses and clutter; a Hungarian solver is unnecessary for n ≤ 8.

**1d. Fixed-shape JAX recipe [N].**
- Precompute, for the fixed n_max, integer tables `prev[S,i] = S ^ (1<<i)` and `has[S,i]`; `lax.scan` over model images.
- Padded model image: ln w = −∞, ln u = 0 (exact no-op). Padded datum: ln w = −∞, ln κ = 0 (exact no-op).
- Use a large finite number (−1e300) rather than −inf. In the log-sum-exp subtract a `stop_gradient` maximum, then clip. This avoids NaN gradients when every entry of a sum is empty.
- Results: DP = brute force to 3.6×10⁻¹⁵ in lnL for all n, m in 0..5 (108 random cases, garbage values in the padding). Autodiff matched finite differences to <1×10⁻⁸ relative. Gradients stayed finite for m = 0 and for all data 10⁴σ from every model image.
- Single-core CPU times, unoptimised and on a shared machine: 5×8 ≈ 0.14 ms (0.16 ms with gradient); 8×20 ≈ 0.67 ms (1.2 ms with gradient). Treat as upper-end indications only.
- Memory for large batches: 256 states (n = 8) × batch. For n above about 12, gate first: images many σ apart factorise into independent blocks.

**1e. Permanent form, and a trap [D, N].** L = e^(−Λ) Π_j(1−p_j) · per[ G̃ | diag(κ) ] with G̃_ij = p_j g_ij/(1−p_j), where per is the *rectangular* n×(m+n) permanent. Verified. The square (n+m)×(n+m) matrix commonly used for optimal assignment, with an all-ones (zero-cost) lower-right block, is fine for the *maximum* but **wrong for the sum**: it overcounts each term by (number of detected images)!. In a 2×3 test it gave 0.737 instead of 0.412.

**1f. Several sources, or families.** If the images of each source are already identified, multiply the per-source likelihoods. The clutter normalisation e^(−Λ) and any κ^n common to all models are constants for fixed data.

### Gaps
- I found no source that states the subset DP for this likelihood in JAX. It is a standard technique for permanents, but the recurrence here should be credited as derived and verified, not cited.

## 2. How do nearest-neighbour, Hungarian and the 1/m^n mixture relate to the exact form?

### Takeaway
All three drop the count information. The 1/m^n mixture **is** a properly normalised density, but for the wrong process: n independent draws, which lets one model image create several observed images. It charges only n ln(m'/m) for extra images, regardless of brightness, and almost nothing when one model image explains two close observed ones.

### Cited Findings
- **[S]** Lombardi (2024, Gravity.jl) defines three options. (i) *Direct association*, which needs equal numbers. (ii) *Best match*, with "permutations with repetitions" (nearest predicted image in Mahalanobis distance; two observed images may share one predicted image) or without. (iii) *Marginalisation over all matches*, P = (1/|Σ|) Σ_σ Π_i P(d_i|θ_σ(i)), with |Σ| = P^I with repetition or P!/(P−I)! without, for I observed and P predicted images — [Lombardi 2024, arXiv:2406.15280, §"Image positions"](https://arxiv.org/abs/2406.15280)
- **[S]** With repetition this factorises to P^(−I) Π_i Σ_p P(d_i|θ_p) (log-sum-exp form with softmax gradients). Without repetition the paper sums over permutations explicitly — [same](https://arxiv.org/abs/2406.15280)
- **[S]** The paper assumes all permutations are equally probable. It says the 1/|Σ| factor "introduces, effectively, a factor that penalizes cases where we have many images predicted and only a few images observed", and calls this "a penalty factor for unobserved images" — [same](https://arxiv.org/abs/2406.15280)
- **[S]** The no-repetition choice "requires that the predicted images are at least as numerous as the observed ones", which the paper calls "potentially problematic" for convergence far from a realistic configuration — [same](https://arxiv.org/abs/2406.15280)
- **[S]** The example configuration has options `matches: all`, `duplicates: true` and `missedpredictionspenalty: true`. The paper text does not define `missedpredictionspenalty` — [same, Appendix A](https://arxiv.org/abs/2406.15280)
- **[S]** Williams shows that replacing a Bernoulli component by a Poisson one has very small KL error only for existence probability below about 0.1 — [Williams, arXiv:1203.2992](https://arxiv.org/abs/1203.2992)
- **[S]** Catalogue cross-matching gives the MAP counterpart: Budavári & Basu map maximum-likelihood matching of two catalogues, with orphans allowed, to the assignment problem and solve it with the Hungarian algorithm in O((n1+n2)³). It outperformed nearest-source matching in their mocks — [arXiv:1609.03065](https://arxiv.org/abs/1609.03065)

### Inferences

**2a. Exact identities [D, N].**

| Existing choice | What it is, relative to the exact likelihood | Normalised? |
|---|---|---|
| Lombardi, no repetition: (m−n)!/m! Σ_inj Π g | **Exactly** the RFS likelihood with equal p_j and κ = 0, *conditioned on the observed count n* (p cancels). Verified numerically | Yes, at each n ≤ m; undefined for n > m |
| Lombardi, with repetition: m^(−n) Π_i Σ_j g_ij | A *Poisson point process* with intensity Σ_j g_ij, conditioned on n | Yes, at each n; undefined for m = 0 |
| Nearest neighbour with repeats: Π_i max_j g_ij | Largest term of the row above, times m^n | **No.** Integral → m^n for well-separated images |
| Hungarian: max_inj Π g | Largest term of the exact sum with p, κ and (1−p) omitted | **No.** Integral → m!/(m−n)! |
| Exact, all p_j → 0 | Poisson process e^(−Σp) Π_i Σ_j p_j g_ij | Yes |
| Exact, p = 1, κ = 0, n = m | The permanent of g | Yes |

1-D integrals over the ordered data list, m = 2 images 2.5σ apart (n = 2): mixture 1.000000, no-repeat average 1.000000, nearest neighbour 3.22, Hungarian 1.91. For n = 3: mixture 1.000000, nearest neighbour 5.77.

**2b. The key insight [D].** 1/|Σ| is what remains after dividing out P(n|model). Conditioning on n throws away exactly the evidence about too many or too few images. The missing factor is the probability of the observed count, plus (when p_j differ) *which* images were seen. So Lombardi's factor is a combinatorial normalisation, not a missing-image likelihood.

**2c. What the 1/m^n mixture gets wrong [D].**
- *Extra images*: cost is n ln(m'/m). It is the same for a brilliant image and an invisible demagnified central image, and it scales with n, which has no meaning.
- *Missing images*: it lets one model image explain two observed ones at no charge beyond the offset. For two observed images separated by s, a one-image model at the midpoint **beats** the exactly correct two-image model whenever s ≲ 2.2σ. (For two images alone, solve e^(−x²/4) > ¼(1+e^(−x²/2))², x = s/σ.) With cluster-scale σ = 0.5″ that is pairs closer than about 1.1″.
- For n = m, only m!/m^m of the mixture's prior probability has one datum per image: 50% (2), 9.4% (4), 3.8% (5).

**2d. ΔlnL = lnL(wrong) − lnL(right) [N].** σ = 5 mas, A = 12.57 arcsec², Λ = 0.01, bright p = 0.99, perfect positions otherwise:

| Case | Exact RFS | 1/m^n mixture | Nearest nb. | No-repeat |
|---|---|---|---|---|
| 2 observed; model predicts 4 bright vs 2 | −9.21 | −1.39 | 0 | −1.79 |
| 4 observed; 1 extra bright | −4.61 | −0.89 | 0 | −1.61 |
| 4 observed; 1 extra faint (p = 0.01) | −0.01 | −0.89 | 0 | −1.61 |
| 4 observed; 1 model image absent, next one ~1″ away | −15.9 | −38,049 | −38,050 | −∞ |
| Pair 1σ apart explained by one midpoint image | −15.6 | −0.05 | −0.25 | −∞ |
| Pair 3σ apart, same | −16.3 | −1.1 | −2.3 | −∞ |
| Pair 10σ apart, same | −27.7 | −23.9 | −25 | −∞ |
| Pair 20σ apart, same | −36.4 | −98.9 | −100 | −∞ |

Reading: the mixture and nearest neighbour are far too lenient on extra images and close pairs, and far harsher on a widely separated missing image. That harshness is *useful as guidance in a search*, since it is a smooth quadratic pull with no ceiling. It is not a calibrated probability.

**2e. When is Hungarian adequate? [D]** Sum and max differ by at most ln(number of assignments), and by ≈0 when images are ≫σ apart. The worst common case is a merging pair with separation ≪ σ, where the sum is 2× the max (0.69 in lnL). A corrected assignment uses reward ln[p_j g_ij / ((1−p_j) κ_i)] for matched pairs, plus the constant Σ_j ln(1−p_j) + Σ_i ln κ_i. Its gradient jumps when the assignment switches; the DP sum has none of these kinks and costs little.

**2f. Small simulation [N].** 4,000 draws each from a 4-image and a 2-image truth (p = 0.9, Λ = 0.05; choose the model with the larger likelihood). The informative number is the size of the preference: the median lnB for the 2-image truth was 4.61 (RFS) vs 1.39 (mixture), and 1.39 vs 0.69 for p = 0.5. The rate of correct choices differs little. Given the 2-image truth, RFS was right every time and the mixture in 96.7% of draws. About 1 point of that 3.3% deficit is draws with no detections at all, where the mixture cannot decide; the rest is spurious points. Given the 4-image truth the two were equal within noise (99.1% vs 99.2%). This assumes the RFS p and Λ are the true ones.

### Gaps
- What `missedpredictionspenalty` does in code is unknown. The repository github.com/astrozot/Gravity.jl (address from a web search result) could not be cloned without credentials, and gravity-jl.pages.dev is not reachable from this session. Do not infer its meaning from the name.

## 3. How should detection probability depend on magnification and flux, and how do outlier, censoring and selection treatments fit in?

### Takeaway
Use a smooth completeness curve in predicted flux, p_j = p_max Φ[(μ_j F − f_lim)/s] (or its ln-flux form). An undetected image then contributes exactly the censored-data factor 1 − p_j. If the image *fluxes* are also fitted and are the same data used for detection, do **not** also multiply the matched term by p_D. Marginalise the unknown source flux by one-dimensional quadrature around the DP.

### Cited Findings
- **[S]** Hogg, Bovy & Lang handle outliers with per-point flags q_i. Marginalising the flags analytically gives a product over points of (1−P_b) p_fg + P_b p_bg, avoiding an exponential enumeration; (P_b, Y_b, V_b) are then nuisance parameters — [arXiv:1008.4686, §3](https://arxiv.org/abs/1008.4686)
- **[S]** Loredo derives the survey likelihood L = exp[−ω∫η(m)σ(m)dm] Π_i ∫ℓ_i(m)σ(m)dm. The efficiency η enters the *non-detection* term but **must not** also multiply the per-object source integrals. For a detected object the probability of detection *given its data* is one by definition. Including the extra η gives biased estimates that do not improve with sample size — [Loredo 2004, arXiv:astro-ph/0409387, Eqs. 6–10](https://arxiv.org/abs/astro-ph/0409387)
- **[S]** Mandel, Farr & Gair make the same point: detectability is a deterministic function of the data, so p_det(θ) = ∫_{d>threshold} p(d|θ) dd. It appears in the normalisation that corrects for selection. Unseen objects can be included by marginalising over their censored data and number — [arXiv:1809.02063](https://arxiv.org/abs/1809.02063)
- **[S]** Budavári & Szalay compare "same object" and "different objects" with a Bayes factor. For two catalogues with small errors, B = 2/(σ1²+σ2²) exp[−ψ²/(2(σ1²+σ2²))] in radians. The match posterior also depends on a prior set by source surface densities — [arXiv:0707.1611, Eq. 16 and §5](https://arxiv.org/abs/0707.1611)

### Inferences

**3a. Links to the RFS form [D].**
- *Hogg mixture*: with n = m, known pairings and well-separated images, the RFS likelihood factorises to Π_j [p_j g_j + (1−p_j)κ], which is Hogg's form with κ as the background density. RFS extends it to unknown pairing and unequal numbers.
- *Cross-matching*: the pair weight p g_ij/((1−p)κ) is a Bayes factor (g/κ) times prior odds, the same structure as Budavári–Szalay. As σ → 0 the peak value ∝ 1/σ², which is why precise astrometry makes "spurious" so expensive.
- *Censoring*: an upper limit on an unseen image is P(undetected|f_j) = Φ[(f_lim − f_j)/s_f] = 1 − p_j. No extra term is needed; adding a separate upper-limit χ² would double count.
- *Better than censoring*: if the image data are available, use forced photometry at the predicted position. Replace 1 − p_j by the ratio N(f̂(θ_j); μ_j F, s)/N(f̂(θ_j); 0, s). This is smooth and uses all the information.

**3b. The double-counting rule [D, N; consistent with Loredo].**
- *Fluxes fitted, detection made on the same measured flux*: w_ij = N(d_i;θ_j) N(f_i; μ_j F, s_i) with **no** p_j, and u_j = Φ[(f_lim − μ_j F)/s].
- *Positions only*: w_ij = p_j N(d_i;θ_j) and u_j = 1 − p_j.
- *Detection in a different band or dataset from the fitted flux*: keep p_j (independent data).
- Check with threshold 5, s = 1 and f = 4, 5, 6: the correct version totals 1.000000. The version with an extra p_D totals 0.867, 0.750, 0.867.

**3c. Hard or smooth threshold [D].** A hard cut makes lnL jump by −∞ as an image crosses it. A smooth curve costs, for an unseen image predicted x standard deviations above the limit, −ln(1−Φ(x)):

| x | −2 | −1 | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|---|---|
| lnL cost | 0.02 | 0.17 | 0.69 | 1.84 | 3.78 | 6.61 | 10.4 | 15.1 |

- The error function follows from Gaussian flux noise; a logistic is a near-equivalent, but its tail costs only grow linearly (gentler gradients).
- Cap p_j at p_max < 1 (e.g. 0.99) for blending with the lens light, dust, microlensing or an incomplete search. This caps the extra-image cost at −ln(1−p_max): 4.6 for 0.99, 6.9 for 0.999. **p_max is the real "too many images" knob.**
- Scatter in ln-flux (microlensing, substructure) belongs in s: use p = p_max Φ[(ln μ_j F − ln f_lim)/s_ln].
- Let f_lim depend on position: central images under the lens galaxy should have p ≈ 0, which removes the need for an ad hoc magnification cut.

**3d. Unknown source flux [D, N].**
> L = ∫ dF π(F) L_set(D | F), evaluated as Σ_q w_q L_set(D|F_q), with the DP vmapped over nodes in ln F.

- Given F the DP is exact. After marginalising F the images are correlated, so F must be integrated *outside* the DP, not separately per image.
- With 10% fluxes and an ln F range of 6 (units of flux/f_lim), 64 nodes converged to 3×10⁻⁵ and 32 nodes were off by 0.16. Centring nodes on the flux implied by the detected images would need fewer.
- The observed fluxes then tighten p_D for the unseen images automatically: L_set contains both terms at the same F.
- *Positions only, hard limit, ln F uniform over range R*: P(detected set S) = [ln(μ_min,detected / μ_max,undetected)]₊ / R (when the interval lies within the prior range). This was verified. Detected images must be the brightest ones, and the evidence is the log magnification gap. The absolute flux scale drops out, so only R needs choosing. This is a parameter-light option when no flux information exists.
- **The prior on F must be proper.** With flat ln F and every model image observed, the integral grows without bound with the upper limit (5.6, 9.6, 17.6 for limits 4, 8, 16). It converges once a model image is missed (0.911, close to ln(5/2) = 0.916).
- An unknown f_lim is degenerate with F when only positions are used; marginalise the ratio.

**3e. Selection of the system itself [D].** If a system entered the sample *because* it showed, say, ≥2 images, divide L by P(n ≥ 2 | model) from the Poisson-binomial count distribution. This matters for population studies. For one known lens with p near 1 the correction is close to zero.

### Gaps
- No single published p_max or completeness curve applies across data sets; it should come from injection tests or be a user setting. I did not look for survey-specific values.

## 4. Continuity at caustics: which jumps are unavoidable, and what if there are zero images?

### Takeaway
When an unseen bright pair appears, the likelihood must fall by about −ln(1−p_max), or 2× that if both would be separately visible. That *change* is real information, but the *jump* is not. With a smooth p_D(flux), a finite source size and pair blending, lnL is continuous, over a width set by the source size. With clutter included, zero images gives a finite, correct value: e^(−Λ) Π κ_i.

### Cited Findings
- **[S]** Near a fold the two images have equal magnification and opposite parity and are equidistant from the critical curve — [Gaudi & Petters, arXiv:astro-ph/0112531](https://arxiv.org/abs/astro-ph/0112531)
- **[S]** For a uniform disc source of radius ρ at distance u = zρ from a fold, the pair's total magnification is μ_f = (u_f/ρ)^(1/2) G_0(z), with G_0 = 0 for z < −1. It is finite everywhere — [same, Eqs. 54–55](https://arxiv.org/abs/astro-ph/0112531)
- **[S]** Halkola, Seitz & Pannella note that "for some values of the model parameters not all observed images necessarily exist", so an image-plane χ² can become trapped in a local minimum — [arXiv:astro-ph/0605470, §3.4](https://arxiv.org/abs/astro-ph/0605470)

### Inferences

**4a. Point source, resolved pair [D].** Just inside a fold both μ → ∞, so p → p_max. If the pair is not observed, lnL steps by 2 ln(1−p_max) (−9.2 for 0.99), and by −∞ if p_max = 1. This step cannot be removed for a true point source with instantaneous resolution.

**4b. What makes it smooth [D, N].**
1. *Finite source*: replace |μ| by the disc-averaged value, which rises continuously from zero at z = −1. I recomputed G_0: maximum 1.39 near z = 0.65, and → z^(−1/2) by z ≈ 10.
2. *Blending*: at birth the pair separation is zero, so an instrument sees one source. Use a resolution probability q(s), e.g. Φ[(s − s_res)/w]:
   > L = q(s_ab) L_set({…, a, b}) + [1 − q(s_ab)] L_set({…, ab})
   where ab has flux f_a + f_b and the flux-weighted centroid. This costs one extra DP per close pair. The pair cost at birth is then a *single* ln(1−p_max).
3. *Smooth p_D of the blended flux.*

With all three, using S/N-like units (limit 1, scatter 0.2, p_max = 0.99, peak flux factor c), lnL for an unseen pair goes as follows:

| z = u/ρ | −1 | −0.9 | −0.7 | −0.5 | 0 | 3 | 10 | 100 |
|---|---|---|---|---|---|---|---|---|
| c = 2 | 0 | 0 | −0.17 | −2.36 | −4.61 | −1.56 | −0.03 | 0 |
| c = 10 | 0 | −3.32 | −4.61 | −4.61 | −4.61 | −4.61 | −4.61 | −0.68 |

It is continuous, but the wall is about 0.1–0.5 source radii wide. If ρ is far smaller than the posterior width of the source position (typical for a compact quasar), a sampler still sees a step of height about 4.6. That is harmless for nested sampling and MCMC. HMC would need an artificial minimum smoothing radius comparable to the source-position uncertainty.

**4c. The reverse case, an observed pair not yet produced by the model [D].** Before the caustic the pair is paid for as clutter (2 ln κ). After it, new model images appear at the critical curve. If that point is many σ from both data, L changes only through (1−p)², i.e. it gets *worse* before it gets better. This is a real barrier for local optimisers. The broad component in section 5 lowers it.

**4d. Zero images [D, N].** m = 0 gives L = e^(−Λ) Π_i κ_i (verified: −27.641 for n = 4, κ = 0.001, Λ = 0.01), with zero but finite gradient. The mixture (m^(−n)) and no-repetition forms are undefined there. A smooth, non-singular lens always gives at least one image of any source, so zero images usually signals a solver failure, a magnification cut or a too-small search region. Flag it, and do not let it silently score as a legitimate model.

### Gaps
- I did not verify in the literature a published merged-measurement (blended pair) likelihood; an arXiv search returned nothing. The blending formula is my own construction.
- The 1-D disc average is valid only near a fold; cusps need a numerical finite-source magnification.

## 5. Too few images: what replaces a floor such as (1e4)² per missing image?

### Takeaway
The principled price of one unexplained observed image is Δχ² = 2 ln[p/(2πσ²κ)], which is about 20–38 for realistic settings, not 10⁸. But a bounded price gives no gradient beyond ~5–6σ. A search therefore also needs a broad position component or an annealed or free extra scatter.

### Cited Findings
- **[S]** The cost structure is the clutter term κ(z) in the standard multi-object likelihood — [arXiv:1506.00821](https://arxiv.org/abs/1506.00821). The outlier-mixture analogue, with the background parameters as nuisances, is in [arXiv:1008.4686, §3](https://arxiv.org/abs/1008.4686)
- **[S]** One published lens-modelling precedent for a growing penalty: an image-plane mismatch term multiplied by a parameter p that "is gradually increased, until all possible models are effectively producing images originating from the same source-position" — [Agnello et al., arXiv:1702.00406, Appendix A](https://arxiv.org/abs/1702.00406)

### Inferences

**5a. Size of the penalty [D, N].** Matching a datum exactly is worth p/(2πσ²); calling it spurious is worth κ = Λ/A. The Δχ² cap per image, with p = 0.99, is:

| σ | A (arcsec²) | Λ (expected spurious points) | Δχ² cap | Equivalent offset |
|---|---|---|---|---|
| 1 mas | 12.6 | 0.01 | 38.2 | 6.2σ |
| 5 mas | 12.6 | 0.001 | 36.4 | 6.0σ |
| 5 mas | 12.6 | 0.01 | 31.8 | 5.6σ |
| 5 mas | 12.6 | 0.1 | 27.2 | 5.2σ |
| 50 mas | 12.6 | 0.01 | 22.6 | 4.7σ |
| 0.5″ (cluster) | 3600 | 0.01 | 24.7 | 5.0σ |
| 0.5″ (cluster) | 3600 | 0.1 | 20.1 | 4.5σ |

- The cap depends only logarithmically on Λ and A: a factor 10 in Λ changes Δχ² by 4.6. A default is therefore defensible.
- A floor of 10⁸ corresponds to Λ ≈ exp(−5×10⁷). It says a spurious or mis-modelled image is impossible, and it makes one missing image equivalent to a 10⁴σ miss. It also wrecks evidences.
- The cap applies to *each datum*: an image matched worse than ~5–6σ is also reclassified as spurious. If σ is pure astrometric noise (mas) and the lens model is imperfect, this would discard genuine images. **σ must include model error**, or an extra scatter σ_int must be fitted. σ_int needs the −n ln(2πσ²) normalisation kept in lnL.

**5b. No guidance far away [N].** With σ = 5 mas and one of four images offset by x, plain Gaussian + clutter gives lnL = 14.49 with zero gradient for every x ≥ 0.1″.

**5c. Fixes, in order of preference [D, N].**
1. *Heavy-tailed match density* (still normalised): g = (1−ε)N(σ) + εN(σ_b), e.g. ε = 0.05, σ_b = 0.5″, representing model inadequacy. This restores a pull out to r_c = σ_b √(2 ln[pε/(2πσ_b²κ)]) ≈ 1.36″ for these numbers. In the same test dlnL/dx was −0.4, −2.0, −4.0, −5.9 per arcsec at x = 0.1, 0.5, 1.0, 1.5″, against exactly 0 without it. The cost at a perfect fit is −ln(1−ε) = 0.05 per image. No change to the DP.
2. *Free σ_int with a prior*: self-annealing, since a poor model prefers large scatter.
3. *Annealing*: start with large σ (or tiny κ), end at the calibrated values, and only quote evidence from the final stage. If one search must do both, use option 1.
4. *Source-plane or 1/m^n distance as a pre-search only* (section 2d shows it pulls strongly at any distance).

**5d. If a hard requirement is wanted.** Users who are certain that every listed image is real can set Λ → 0; lnL then falls without limit. A finite small value (e.g. Λ = 10⁻⁶, Δχ² cap ≈ 50 per image at 5 mas) keeps the same ranking in practice while staying finite. Images confirmed by spectroscopy can have a lower κ_i than doubtful ones, since κ is per datum.

### Gaps
- Λ has no universal published value for vetted lens systems. 0.001–0.1 per system is my judgement of a plausible range, not a sourced number.

## 6. How does the set likelihood change when the source position is solved or marginalised from the observed images?

### Takeaway
In the source-plane linearisation each observed image has its own branch, so pairing is automatic. "Spurious" becomes a sum over 2^n subsets, each with its own best source position in closed form. "Too few" is then hidden rather than cured, and "too many" must still be checked by solving the lens equation at the fitted source position.

### Cited Findings
- **[S]** The source-plane χ² with the full magnification tensor approximates the image-plane χ² when offsets are small, and the best source position follows analytically — [Keeton 2001, arXiv:astro-ph/0102340, Eqs. 11–13](https://arxiv.org/abs/astro-ph/0102340)
- **[S]** Lombardi marginalises the source position with a conjugate Gaussian prior (total precision B = B_0 + ΣB_i). He warns that the source-plane analysis relies on local linearisation and "would not highlight possible issues of the lensing model, as the predictions of bright counter-images that are not observed in the data". Source magnitude and reference time can be marginalised exactly for the various match methods — [arXiv:2406.15280, §§ Source-plane likelihood, Marginalized source parameters](https://arxiv.org/abs/2406.15280)

### Inferences

**6a. Closed form [D, N].** Let β_i be the back-projection of d_i, A_i the lensing Jacobian there, and C_i = A_i Σ_i A_iᵀ. Since N(d_i; θ(β), Σ_i) ≈ |det A_i| N(β_i; β, C_i), with a Gaussian source prior N(β_0, B_0^(−1)):

> L ≈ e^(−Λ) Σ_{S⊆{1..n}} [Π_{i∉S} (1−p_i) κ_i] [Π_{i∈S} p_i |det A_i|] E_S · Π_{k extra}(1 − p_k)
> E_S = ∫dβ N(β;β_0,B_0^(−1)) Π_{i∈S} N(β_i;β,C_i) = |B_0/2π|^½ Π_{i∈S}|2πC_i|^(−½) · |2πB_S^(−1)|^½ · exp(−½ Q_S)
> B_S = B_0 + Σ_{i∈S} C_i^(−1), β̂_S = B_S^(−1)(B_0β_0 + Σ_{i∈S} C_i^(−1)β_i), Q_S = (β̂_S−β_0)ᵀB_0(β̂_S−β_0) + Σ_{i∈S}(β_i−β̂_S)ᵀC_i^(−1)(β_i−β̂_S)

- Cost: 2^n 2×2 solves (16 for a quad, 256 for n = 8).
- Numerical check with n = 4 and one discrepant image: lnL = −8.379517225 by the formula and by 2-D quadrature. The subset leaving out the discrepant image dominated, as it should. The extra-image product was not part of this check.
- For large B_0 uncertainty, |B_0|^½ acts as an Occam factor constant across lens models, but **|2πB_S^(−1)|^½ is not constant**. It depends on the lens through the magnifications, so dropping it (profiling) differs from marginalising.

**6b. Practical rules [D].**
- *One β̂ from all images* is corrupted by a spurious or misidentified one. Either use the subset sum, or maximise the set likelihood itself over β.
- *Too few images cannot be seen* in the source plane: every d_i back-projects somewhere. When the true model has no image near d_i, the linearisation is wrong, not merely imprecise. The symptom is a large image-plane residual after re-solving.
- *Extra-image term*: solve the lens equation at β̂, match, and multiply by (1−p_k) for unmatched images. Near a caustic the count at β̂ is unrepresentative, so average Π(1−p_k) over a few points drawn from N(β̂, B_S^(−1)).
- *Fully consistent alternative*: solve once at β̂, then evaluate the exact set likelihood of section 1 with all images. As a plug-in (profile) likelihood it needs the +½ ln|2πB^(−1)| term to approximate the marginal likelihood. Do not add the source-plane χ² to it (double counting).

**6c. Time delays and flux scale [D].** An unknown reference time T0 or flux F couples the images, so it cannot be marginalised inside the DP.
- For F: outer quadrature (section 3d).
- For T0: the delay error is usually ≪ the delay range, so a uniform grid is poor. For n ≤ 5 and small m, enumerate the assignments (209 for 4×4, 1,546 for 5×5) from a static table and marginalise T0 and any linear flux scale analytically per assignment. Otherwise, use quadrature nodes centred on the candidate offsets t_i − τ_j, or a Laplace step at the best assignment.
- The nonlinear (1−p_j(F)) terms are not Gaussian, so F with missed images always needs quadrature.
- An observed image lacking a flux or delay simply omits that factor from its g_ij.

### Gaps
- The accuracy of the averaged extra-image term near caustics was not tested on a real lens model.

## 7. Candidates ranked for a lens-modelling code

### Takeaway
Use the exact RFS likelihood via subset DP, with smooth flux-based p_D capped at p_max, clutter Λ/A, and a broad position component. Keep Hungarian + penalties as a cheap approximation, and the 1/m^n mixture only for initial searches.

### Cited Findings
- The base likelihood is standard and published — [arXiv:1506.00821](https://arxiv.org/abs/1506.00821); the main lensing alternatives are in [Lombardi 2024](https://arxiv.org/abs/2406.15280)

### Inferences

| Candidate | n > m | Unseen extra image | m = 0 | Normalised | Smooth | Cost |
|---|---|---|---|---|---|---|
| **A. RFS + clutter (DP)** | ln κ per datum | ln(1−p_j), flux-aware | Finite | Yes, over sets | Yes, given smooth p_D | m·n·2^(n−1) |
| B. RFS max (corrected Hungarian) | same | same | Finite | No (within ln #assignments) | Kinks at switches | same or (n+m)³ |
| C. No-repeat average | −∞ | ln of a count ratio | Undefined | Yes, given n | Yes, except when m changes | same DP |
| D. 1/m^n mixture | Allowed, wrongly cheap when close | n ln(m'/m) | Undefined | Yes, given n | Yes, except when m changes | n·m |
| E. Nearest neighbour | Allowed, free | 0 | Undefined | No | Kinks | n·m |
| F. Source-plane subset sum | Hidden | Needs an extra solve | n/a | Approx. (linearised) | Yes | 2^n + one solve |

Suggested defaults for A [D; judgement, not sourced]:
- p_max = 0.99; Λ = 0.01 per source over the search area.
- ε = 0.05 with σ_b ≈ 0.3–0.5″ on galaxy scale; scale up for clusters.
- p_D from flux if available. Otherwise use a log-uniform F/f_lim over a stated finite range. With no brightness information at all, use a simple magnification-based p_D.
- Report the per-image assignment probabilities and the spurious probability of each datum as diagnostics.

How this maps to types of fit [D]:
- *Positions only*: w = p_j N(position); marginalise F/f_lim.
- *Positions + fluxes*: w without p_j if detection used the same flux; outer quadrature over F, or F free.
- *Positions + delays*: extra factor per pair, with T0 as in 6c.
- *Flux ratios*: avoid; use fluxes with free F, since ratios are correlated and lose the reference image if that one is missing.
- *Clusters, many sources*: product over sources, one Λ per source, σ including model error.
- *Extended-source or joint fits*: the normalised lnL (including −ln 2πσ² and κ terms) adds directly to an imaging log likelihood; an arbitrary floor does not.

### Gaps
- Not tested here: posterior calibration with a real lens model and solver, and sampler efficiency with A versus existing choices. A simulation-based coverage test on quads, doubles and near-caustic sources is the obvious next step.
