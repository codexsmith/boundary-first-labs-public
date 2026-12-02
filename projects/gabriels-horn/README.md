# Gabriel's Horn: A Boundary-First Examination of the Painter's Paradox

**Boundary First Labs | Mathematical reference note | v0.1.0 | 2026-12-01**

> **Series follow-up (navigation only):** This note is Case 00, the worked example for [The Anatomy of a Paradox](../anatomy-of-a-paradox/README.md), a proposed public suite of mathematical and interdisciplinary investigations. [Original v0.1.0 release snapshot](https://github.com/codexsmith/boundary-first-labs-public/blob/81aebfb28b49d3ca4c89871b94ff75bd7dcdbf2e/projects/gabriels-horn/README.md).

## Abstract

Gabriel's Horn is a classical solid with finite volume and infinite lateral surface area. The apparent painter's paradox arises when measurements of different dimension and distinct material-deposition operations are treated as interchangeable. We recover the standard integral results, decompose their convergence by dyadic scales, compute an exact saturated radial interior coating, and generalize the convergence thresholds to higher-dimensional horns. The Boundary First contribution is the organization of these familiar mathematical mechanisms as an explicit examination of representational boundaries. No mathematical novelty or priority is asserted.

## 1. Constructing Gabriel's Horn

Rotate the curve $r(x)=1/x$, for $x\geq 1$, about the longitudinal axis. In normalized length coordinates the resulting solid is

$$H=\{(x,u)\in\mathbb R\times\mathbb R^2:x\geq1,\ \|u\|\leq x^{-1}\}.$$

The lateral surface consists of the points with $\|u\|=x^{-1}$. The base disk at $x=1$ contributes a finite area of $\pi$ to the full boundary and does not affect the convergence classification. All length quantities below use the same normalized unit.

The customary painting question asks how the horn can be filled with a finite volume of paint while its surface area is infinite. Before treating this as a contradiction, specify the operation called painting.

## 2. Volume and surface area

By the disk method,

$$V=\pi\int_1^\infty x^{-2}\,dx=\pi.$$

The standard surface-of-revolution formula yields lateral area

$$S=2\pi\int_1^\infty x^{-1}\sqrt{1+x^{-4}}\,dx.$$

Because the square-root factor is at least one, the area is bounded below by the divergent integral $2\pi\int_1^\infty x^{-1}\,dx$. Hence $S=\infty$.

These are compatible results. Volume and area are different measures. In a cross-section of radius $r$, the circumference scales as $r$ and the disk area as $r^2$. Their longitudinal accumulation therefore has different convergence behavior.

## 3. A recursive scale decomposition

For integers $k\geq0$, partition the horn into longitudinal intervals $I_k=[2^k,2^{k+1}]$ (shared endpoints have measure zero). The length of each successive interval doubles and the radius at corresponding rescaled points halves.

The volume of a block is exactly

$$V_k=\pi\int_{2^k}^{2^{k+1}}x^{-2}\,dx=\frac{\pi}{2^{k+1}}.$$

Its lateral surface area satisfies

$$2\pi\ln2\leq S_k\leq 2\pi\ln2\sqrt{1+2^{-4k}}.$$

The upper bound follows from the monotonicity of $x^{-4}$ on the interval. Consequently $S_k\to 2\pi\ln2$ as $k\to\infty$, while $V_k\to0$ geometrically.

Summing gives finite total volume and divergent total lateral area. The scale transformation is asymptotically preserving of each block's area contribution and contracting of its volume contribution. This is not a claim of exact surface-area invariance at finite scales.

## 4. Painting as a specified geometric operation

The approximation $V_{\rm paint}\approx tS$ is useful for thin coatings of thickness $t$ under appropriate local geometric assumptions. It is not a universal identity. In an unbounded horn, no fixed positive thickness is uniformly small relative to the radius.

### 4.1 Saturated interior radial coating

Define a radial (not surface-normal) interior coating of nominal thickness $t>0$, with saturation when the cross-section is narrower than the nominal thickness. The remaining uncoated radius is

$$r_{\rm remaining}(x)=\max(0,x^{-1}-t).$$

The coating is a subset of $H$; it meets every point of the lateral surface. Its volume is

$$P_{\rm in}(t)=\pi\int_1^\infty\left[x^{-2}-\max(0,x^{-1}-t)^2\right]dx.$$

For $0<t\leq1$, split the integral at $x=1/t$:

$$P_{\rm in}(t)=\pi\left[\int_1^{1/t}(2t/x-t^2)dx+\int_{1/t}^\infty x^{-2}dx\right].$$

Evaluating,

$$\boxed{P_{\rm in}(t)=2\pi t\ln(1/t)+\pi t^2.}$$

For $t\geq1$, the entire horn is filled, so $P_{\rm in}(t)=\pi$. At $t=0$ the coating volume is zero. In particular,

$$\lim_{t\downarrow0}P_{\rm in}(t)=0.$$

For every positive nominal thickness the coating contacts the entire lateral surface; its actual radial thickness is $\min(t,1/x)$. Thus arbitrarily small positive volumes suffice for contact in this idealized mathematical construction. A distinct, uniformly thick, unsaturated internal layer cannot exist on the entire horn: beyond $x=1/t$ the remaining interior radius is zero. The construction specifies a material region, not a physically executable filling or drainage process.

### 4.2 Exterior radial coating

For comparison, add a fixed positive radial thickness outside the horn. Truncate at $L>1$. The volume added is

$$P_{\rm out}(L,t)=\pi\int_1^L\left[(x^{-1}+t)^2-x^{-2}\right]dx$$

$$=2\pi t\ln L+\pi t^2(L-1).$$

For any fixed $t>0$, this diverges as $L\to\infty$. An interior saturated coating and an exterior fixed-thickness coating are therefore different operations with different convergence properties. This does not preclude exterior coatings with sufficiently rapidly decaying thickness.

No assertion about paint molecules, flow, gravity, wetting, or finite-time access follows from these continuum constructions.

## 5. A family of dimensional convergence thresholds

Let $r(x)=x^{-p}$ with $p>0$. In $\mathbb R^{d+1}$, take a $d$-dimensional Euclidean ball as each cross-section, with $d\geq2$. Write $\omega_d$ for the volume of the unit $d$-ball.

The $(d+1)$-dimensional volume and $d$-dimensional lateral area are

$$V_d=\omega_d\int_1^\infty x^{-pd}\,dx,$$

$$S_d=d\omega_d\int_1^\infty x^{-p(d-1)}\sqrt{1+p^2x^{-2p-2}}\,dx.$$

The surface formula follows by parametrizing the lateral boundary by $(x,r(x)\theta)$ for $\theta\in S^{d-1}$: the longitudinal tangent has norm $\sqrt{1+r'(x)^2}$, the angular metric scales by $r(x)^2$, and the two sets of tangent directions are orthogonal.

The square-root factor lies between $1$ and $\sqrt{1+p^2}$ on the entire domain. Thus the integral comparison test gives exactly

$$V_d<\infty\iff pd>1,\qquad S_d<\infty\iff p(d-1)>1.$$

Consequently:

| Exponent | Volume | Lateral area |
| --- | --- | --- |
| $0<p\leq1/d$ | Infinite | Infinite |
| $1/d<p\leq1/(d-1)$ | Finite | Infinite |
| $p>1/(d-1)$ | Finite | Finite |

In three-dimensional ambient space ($d=2$), Gabriel's Horn is $p=1$, the critical threshold for lateral area. The finite-volume/infinite-area region is an entire family, not an isolated exception.

## 6. Boundary First interpretation

The apparent paradox crosses three distinguishable representational boundaries:

- **Dimensional:** boundedness of one measure does not imply boundedness of a different-dimensional measure on the associated boundary.
- **Operational:** measuring area, contacting a surface with material, depositing a fixed-thickness layer, and filling a region are distinct operations.
- **Limiting:** a local approximation cannot be extended across an unbounded domain without checking the conditions that justify it, including uniformity where required.

The mathematical mechanism is especially transparent under recursive scale decomposition: one measure has a persistent contribution per scale while another contracts to a summable series.

> Finiteness is a property of a specified measure on a specified geometric construction. It is not an invariant automatically transported between an interior and its boundary.

There is no mathematical contradiction. The apparent contradiction comes from transporting an operational interpretation across a representational boundary without preserving its assumptions.

## 7. Inherited mathematics and related work

The horn, its classical integrals, the convergence tests, and the observation that paint thickness matters are inherited mathematics and mathematical pedagogy. The lab's contribution in this note is an explanatory composition: dyadic measurement, explicit coating operations, a dimensional classification, and the Boundary First diagnostic. We claim neither discovery of the horn nor priority for resolving the painter's paradox or for the individual formulas.

- Eric W. Weisstein, [Gabriel's Horn](https://mathworld.wolfram.com/GabrielsHorn.html), MathWorld.
- OpenStax, *Calculus Volume 2*, [Arc Length of a Curve and Surface Area](https://openstax.org/books/calculus-volume-2/pages/2-4-arc-length-of-a-curve-and-surface-area) and [Improper Integrals](https://openstax.org/books/calculus-volume-2/pages/3-7-improper-integrals).
- Robert M. Gethner, *Can You Paint a Can of Paint?*, The College Mathematics Journal 36(5), 400–402 (2005). Related pedagogical resolution; bibliographic attribution, not a claim of complete prior-art review.

## Status and corrections

This reference note gives self-contained analytic arguments under stated Euclidean assumptions. It is not an independently peer-reviewed paper, physical experiment, or formal proof-assistant certification. See [claims](claims.md), [provenance](provenance.md), and [release manifest](release.yaml). Corrections may be submitted via the [public repository's issues](https://github.com/codexsmith/boundary-first-labs-public/issues) or [contribution route](../../CONTRIBUTING.md). Rights remain subject to the [repository's licensing policy](../../LICENSING.md); no new license is granted by this release.
