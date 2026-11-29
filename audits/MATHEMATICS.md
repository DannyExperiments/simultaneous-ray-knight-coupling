# Q3592 / #109 — mathematical referee report

**Disposition.** Pass. High confidence in the finite-state, all-times coupling for the source's reversible walk and local-time convention.

```text
independent H, exponential seeds
                ↓
past of L  →  R_t = sqrt(H² + 2L_t)  →  finite sign race  →  h(t)
future increments of L are independent of everything on the left
```

At deterministic t the fixed-time second Ray–Knight theorem identifies the law of the radii because H and L are independent. At a positive radius the Jacobian of reflection is one. Expanding the Gaussian density leaves the sign-dependent quadratic and linear terms used in the costs. Conditional on the radius the exponential clocks retain their original independent laws, so dividing them by the weights gives the desired finite probability vector. This argument alone only proves marginal laws, which is precisely all it is asked to do.

For the path claim, fix any locally finite radius path. Between radius jumps, the costs are affine in the strictly increasing continuous variable sqrt(2t). At a tie among minima, the line of least slope wins for a sufficiently small right neighborhood, since finitely many other lines are separated by positive gaps. Equal lines are resolved persistently by the fixed order. At a radius jump the new right-continuous radius supplies the right neighborhood, while the previous finite arrangement supplies the left limit. This argument applies at random tie times and does not require excluding them by a fixed-time null set. The root value stays zero. The positive initial radii and nonzero finite clock seeds hold simultaneously almost surely for the finite vertex and sign sets.

Biskup's root parametric time has marked Poisson departures, with the excursion vector counted at its departure level under the strict inverse convention. Root local time is deterministic and causes no dependence issue. The field history is measurable in seeds and the local-time history, hence independent of the whole future increment process for each fixed t. A pathwise algebraic identity using one H gives the equality for every r,t, including jump levels and t=0. No stronger transition or Markov property is needed. [Biskup, Theorem 2.7, Lemma 2.8 and Question 2.15](https://arxiv.org/pdf/2502.09853v1#page=20)
