# Q3592: a simultaneous adapted Ray–Knight coupling

**Exact source.** Marek Biskup, *Extremal properties of the random walk local time*, Question 2.15, printed p. 19, PDF p. 20, [arXiv:2502.09853v1](https://arxiv.org/pdf/2502.09853v1#page=20). The lead-in reads: “a question remains whether an almost-sure coupling can be constructed simultaneously for all times.” Question 2.15 asks for the pinned Gaussian marginal at every time, independence of the past field from future local-time increments, and a coordinatewise square-minus-local-time identity holding simultaneously. We prove all three on one probability space.

Let V be the finite set of unpinned vertices, ρ the root, L the inverse-root-local-time field started at ρ, Σ the Green covariance on V, and Q=Σ⁻¹. The case V empty is trivial. For an irreducible finite reversible chain the killed generator with Dirichlet boundary at ρ has positive definite energy on V, so the Green covariance is nonsingular. We always put h(t,ρ)=0; L_t(ρ)=t by the inverse time definition, so the identity at the root is automatic.

## 1. A single coupled collection of radii

Let H be an independent copy of the pinned centered Gaussian field, independent of the whole L. In this time parametrization, L restricted to V is a compound Poisson process: the levels of root local time at which excursions leave the root are Poisson arrival times (successive root holdings, in local-time units, are independent exponentials); the marks are i.i.d. vectors of excursion occupation and independent of the root holdings by the Markov property. At the level of a departure, the strict inequality in the inverse-local-time definition counts the entire excursion at that level. Thus the process is right continuous, locally has finitely many jumps, and has independent increments as a vector. If jump attempts at the root may hold the same state, use actual departures, which simply thins the exponential clock. In particular L₀=0.

Set a(t)=√(2t), and on V set R_t(x)=√(H(x)²+2L_t(x)), all with nonnegative roots. Almost surely H(x)≠0 for every x∈V, so all radii stay positive. By the fixed-time second Ray–Knight theorem (Theorem 2.7, (2.21)–(2.22)), for each deterministic t the law of R_t is the law of |Z+a(t)1|, where Z has the centered Gaussian law with covariance Σ. The vector radius process is locally a step function.

## 2. One persistent exponential race for all sign choices

Fix a total order on the finite sign set S={−1,+1}^V. Independently of (H,L), draw once a family of independent rate-one exponentials E_s, s∈S. For a positive radius vector r and s∈S write z_s=s⊙r. Conditional on |Z+a1|=r, the sign of Z+a1 is s with probability proportional to the Gaussian density at z_s−a1. This follows from the density restricted to each orthant, changing variables by coordinatewise reflection, with absolute Jacobian 1. Equivalently the probabilities are proportional to the positive weights

    w_s(r,a) = exp(−z_sᵀQ z_s/2 + a 1ᵀQ z_s),

since the term −a²1ᵀQ1/2 is common.

Select s_t by minimizing over s the cost

    C_s(r,a) = log E_s + z_sᵀQ z_s/2 − a 1ᵀQ z_s,

at r=R_t and a=a(t). At ties take the smallest slope of the tied affine costs in a, and then take the first sign in the fixed order. Define h(t)|_V=z_{s_t}−a(t)1.

At any deterministic t, conditional on R_t, the variables E_s/w_s are independent exponentials of rates w_s. Their unique minimum has index s with probability w_s/Σ_j w_j by integrating the exponential density against the competing survival functions. Thus the sign rule reproduces the exact conditional Gaussian sign law; with the radius law this gives h(t)∼N(0,Σ). The reuse of clocks across times does not affect any such fixed-time marginal.

## 3. Paths, independence, and the simultaneous identity

On each interval of constant R, the costs are a fixed finite family of affine functions in the strictly increasing scalar a(t). Each distinct pair has at most one crossing unless the lines coincide, in which case the fixed order decides persistently. At a crossing of tied minima, the minimum-slope rule chooses the winner immediately to the right; non-minimizers stay out for sufficiently small right displacement. Thus the selected signs are right-continuous, piecewise constant and have left limits there, with finitely many switches. At a radius jump we use the new radius, so right continuity holds there too, while the old finite family gives a left limit. There are finitely many radius jumps on each compact time interval. Therefore h is càdlàg. In fact there are at most 2^|V|−1 switches between successive radius jumps: the minimum of affine functions is concave, so the slopes decrease strictly at switches after identifying identical lines.

The tie rule uses only the current radius and constant seeds; it never inspects future local time. For each t, the entire past h(s), s≤t, is measurable with respect to σ(H,(E_s)_s,L_u:0≤u≤t), since the finite minimization is a Borel function of its inputs. This sigma algebra is independent of the future increment process (L_{t+u}−L_t)_{u≥0} by independent increments and seed independence. Finally on the single probability-one event of positive initial radii, finite clocks and locally finite jumps, for all x∈V and all t≥0,

    (h(t,x)+a(t))²/2 − L_t(x) = R_t(x)²/2 − L_t(x) = H(x)²/2.

At ρ both sides are zero. The equality is pathwise by construction, not an uncountable intersection of fixed-time events. This proves the precise Question 2.15. No Markov property of h alone or optimal sign-refresh dynamics is claimed.

## Literature and version check, November 29, 2026

The arXiv record lists v1 only, and the author's [preliminary Budapest Lecture 2](https://www.math.ucla.edu/~biskup/Budapest/PDFs/lec2.pdf#page=9) contains the same question. No later publisher edition or answer to this question was located in title, author, question-number, equation-number and related-result searches.

- Biskup's fixed-time construction (2.52) already samples signs from the conditional Gaussian distribution. That conditional law is not itself a process construction: independently applying the kernel at times need not produce càdlàg paths, and choosing an arbitrary path coupling need not preserve future-increment independence. The contribution here is the shared race with its finite affine lower envelope and explicit right-continuous, nonanticipating tie rule.
- [Eisenbaum–Kaspi–Marcus–Rosen–Shi](https://doi.org/10.1214/aop/1019160507) is the fixed-level isomorphism input as stated in the source's Theorem 2.7. [Sabot–Tarrès](https://arxiv.org/abs/1311.6622) use a coupled stopped process to invert the isomorphism at a fixed root-local-time threshold. [Lupu–Sabot–Tarrès](https://arxiv.org/abs/1701.01092) treat sign coupling with a loop soup and inversion; their sign-cluster construction is not the stated all-level adapted marginal/path result. The [2023 Biskup local-time paper, Theorem 4.1](https://www.math.ucla.edu/~biskup/PDFs/papers/thick-n-thin-discrete-final-EJP.pdf), likewise states a fixed-time theorem.
- Exponential sampling of a finite distribution is standard. The full conclusion does not follow from that sampling fact or from fixed-time Ray–Knight alone without checking the simultaneous sample-path mechanism above. No claim of exhaustive priority or peer review is made.
