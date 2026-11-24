
  WORKING IN PROGRESS UNDER REVISION







# Lean 4 Formalization of Algebraic and Geometric Lemmas of Tetrahedral Emergent Gravity (TEG)

This directory contains a Lean 4 / Mathlib formalization of a small set of algebraic and geometric statements used in **Tetrahedral Emergent Gravity (TEG)** (Volume 8). It accompanies the tensor-verification notebook (`TEG_verificacion_tensorial.ipynb`) and the preprint on [Zenodo](https://doi.org/10.5281/zenodo.20423814).

## What this is, and what it is not

**This formalization checks that specific mathematical statements follow from stated definitions and hypotheses.** It does not verify TEG as a physical theory.

- The statements below are elementary: real arithmetic, elementary inequalities, and linear algebra in $\mathbb{R}^3$. Their value is that the algebraic chain of the paper is explicit, reproducible, and free of arithmetic or sign errors, not that they are deep results.
- The physical content of TEG resides in the **definitions and hypotheses** listed below. Lean confirms their consequences; it says nothing about whether they correctly model emergent gravity.
- Nothing here constitutes a derivation of $r_J$, a comparison with observational data, or evidence for the theory.

## Classification of results

| Category | Meaning | Items |
|---|---|---|
| **Proved lemma** | Follows in Lean from the stated definitions/hypotheses | Items 1–10 below |
| **Definition** | Adopted by construction; only consistency properties are checked | UV–IR expression for $r_J$ |
| **Interpretive bridge** | Suggested correspondence, *not* formalized | Link between $T \neq T^*$ and $\dim\mathcal{H}^{(4)}_{\text{int}} = 2$, $S_{\text{vN}} = \ln 2$ |
| **Open problem** | Not addressed here | Op. 5 (Hubble tension extension), Op. 7 (derivation of $r_J$ from EPRL tensor-network renormalization), Op. 8 (mass threshold $\log M_b \approx 10.5$) |

## Inputs that carry the physics

The lemmas are conditional on the following. These are the points a reader should scrutinize.

- $z_{\text{fund}} = 4$ and $N_{\text{bits}} = 3$ are **fixed inputs** (integers motivated in the paper, not derived here). The chain contains no *continuous adjustable* parameters, but it is not input-free.
- $D_{\text{eff}} := \ln(2^3)$ and $\partial := 3 - D_{\text{eff}}$ are definitions. Note that $\partial$ here is a scalar (the holographic codimension), not a partial derivative.
- $S_3$ equipartition of $\sigma_{\text{UV}}$ across three channels is a **hypothesis** in `S3_equipartition` and `sigma_eff_closed_form`.
- $r_J$ is a **definition** (UV–IR equilibrium expression), a weighted geometric mean of $l_{\text{Pl}}$ and $R_H$ divided by $\partial\sqrt{\pi}$:

$$
r_J(l_{\text{Pl}}, R_H) \;=\; \frac{l_{\text{Pl}}^{\,\sigma_{\text{eff}}}\; R_H^{\,1-\sigma_{\text{eff}}}}{\partial\,\sqrt{\pi}},
\qquad
\partial := 3 - \ln 8 .
$$

- The Minkowski closure $\sum_{i=1}^4 \vec{A}_i = \vec{0}$ is a **hypothesis** on the face-area vectors.

## Proved lemmas (`TEG_Core_And_Closure.lean`)

All statements below are proved without `sorry`. Axiom dependencies are listed in [Axiom audit](#axiom-audit).

### Part 1: Algebraic chain and scaling of $r_J$

1. **`D_eff_eq_ln8`:** $D_{\text{eff}} = \ln(2^3) = \ln 8$.
2. **`codim_holo_pos`:** $\partial = 3 - \ln 8 > 0$, via $8 < e^3$. This guarantees that $r_J$ has no singularity from a vanishing denominator.
3. **`sigma_eff_closed_form`:** $\sigma_{\text{eff}} = \dfrac{\ln 8}{6\pi}$ *given* $N_{\text{bits}} = 3$ and $S_3$ equipartition.
4. **`S3_equipartition`:** three symmetric channels summing to $\sigma_{\text{UV}}$ each equal $\sigma_{\text{eff}}$ [confirm the exact hypotheses as stated in the Lean theorem].
5. **`jeans_radius_pos`:** $r_J > 0$ for $l_{\text{Pl}} > 0$ and $R_H > 0$.
6. **`jeans_radius_dimensional_scaling`:** $r_J(\lambda l_{\text{Pl}}, \lambda R_H) = \lambda\, r_J(l_{\text{Pl}}, R_H)$ for $\lambda > 0$.

   *Scope:* this is **dimensional consistency of the definition**. It holds because the exponents $\sigma_{\text{eff}}$ and $1-\sigma_{\text{eff}}$ sum to 1, so $\lambda^{\sigma_{\text{eff}}}\lambda^{1-\sigma_{\text{eff}}} = \lambda$. It is a necessary sanity check, but any dimensionally consistent definition would pass it. It does not show that this definition is physically correct, nor that no other constants could be introduced.

### Part 2: Minkowski closure and chiral configurations

7. **`fourth_face_determined`:** $\vec{A}_4 = -(\vec{A}_1+\vec{A}_2+\vec{A}_3)$ from $\sum_{i=1}^4 \vec{A}_i = \vec{0}$ in $\mathbb{R}^3$.
8. **`chiral_dual_preserves_areas`:** parity inversion $\vec{A}_i \mapsto -\vec{A}_i$ preserves $\|\vec{A}_i\|^2$ for all four faces.
9. **`chiral_dual_flips_orientation`:** the oriented volume flux $U = \vec{A}_1\cdot(\vec{A}_2\times\vec{A}_3)$ satisfies $U(T^*) = -U(T)$.
10. **`two_distinct_global_solutions`:** if $U \neq 0$, then $T^* \neq T$ and $T^{**} = T$.

    *Scope:* this establishes two distinct, parity-related vector configurations. Their relation to $\dim\mathcal{H}^{(4)}_{\text{int}} = 2$ and $S_{\text{vN}} = \ln 2$ is an **interpretive bridge** made in the paper; the Hilbert-space structure is not formalized here.

## What this formalization does not establish

- That the definitions of $D_{\text{eff}}$, $\sigma_{\text{eff}}$ or $r_J$ describe emergent gravity.
- That $z_{\text{fund}} = 4$ or $N_{\text{bits}} = 3$ are forced by the theory.
- That $r_J$ agrees with galactic or cosmological observations.
- The EPRL / tensor-network origin of the UV–IR expression (Op. 7), the Hubble tension extension (Op. 5), or the mass threshold (Op. 8).
- Any statement about the quantum (Hilbert-space) structure beyond the classical vector configurations above.

## Axiom audit

To confirm that the proofs use no `sorry` and no custom axioms, append to the file:

```lean
#print axioms D_eff_eq_ln8
#print axioms codim_holo_pos
#print axioms sigma_eff_closed_form
#print axioms S3_equipartition
#print axioms jeans_radius_pos
#print axioms jeans_radius_dimensional_scaling
#print axioms fourth_face_determined
#print axioms chiral_dual_preserves_areas
#print axioms chiral_dual_flips_orientation
#print axioms two_distinct_global_solutions
```

Expected output for each: dependence only on `propext`, `Classical.choice` and `Quot.sound`. [Run it and paste the actual output here.]

## Reproducibility

Tested with:

- Lean toolchain: `[contents of lean-toolchain]`
- Mathlib commit: `[commit hash]`

Mathlib lemma names change over time; use the pinned versions above for exact reproduction.

### Option 1: Browser

Paste `TEG_Core_And_Closure.lean` into [Lean 4 Web](https://live.lean-lang.org/) using a Mathlib-enabled environment. The web environment tracks a recent Mathlib and may diverge from the pinned version.

### Option 2: Local Lean 4 + Mathlib (`lake`)

1. Install [Lean 4](https://lean-lang.org/) and `lake`, and create a project depending on the pinned Mathlib version.
2. Place `TEG_Core_And_Closure.lean` inside your `lean/` folder.
3. Run:

   ```bash
   lake env lean lean/TEG_Core_And_Closure.lean
   ```

   No errors and no `sorry` warnings indicate that the file compiles and every stated lemma is proved.
