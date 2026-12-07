# Continuation consistency: the exact obstruction and an improved lower bound

**7 December 2026 — symmetric rendezvous on the line, initial separation two, speed at most one.**

## Results

The investigation now gives two distinct, exactly verified conclusions.

First, enforcing a single common law for all 21-step word choices does **not** allow the archived hybrid comparison, with its weights and disclosed continuation prices fixed, to certify the conjectured value 17/4. A rational law on 1,658 complete canonical words has coherent-comparison value

\[
4.2499566265330152922073261324077135021371548514307\ldots<4.25.
\]

This is a ceiling on the minimum of that lower comparison, not an upper bound on the rendezvous value. The continuation information after time 21 remains relaxed. The result therefore resolves the capacity question for the comparison presently used in the manuscript, without claiming an obstruction for every horizon, every mixing vector, or every possible consistency constraint.

Second, retaining and recentering part of the original nonnegative matrix residual gives the uniform increment

\[
\eta=\frac{32086}{10^{10}}=0.0000032086.
\]

The revised enclosure is

\[
\boxed{4.24942708054008<R<4.25068382821627.}
\]

The improvement closes approximately **0.25465963% of the previous interval**. It is a proved improvement, but a small one. The conjecture that the value equals 17/4 remains unresolved.

The complete packaged replay passed all original and new stages in **327.87 seconds** on the audit machine. The revised source includes the compact supplement, which depends on the unchanged public v1.0.0 numerical archive.

## 1. Model and scope

The value is the infimum of expected meeting time for two agents initially two units apart, each moving at speed at most one, using independent copies of the same private randomized strategy, without a shared orientation. The underlying manuscript permits arbitrary private memory, waiting, and changes of direction. Its grid reduction transfers a uniform bound on grid strategies to the continuous-path model.

The archived finite construction partitions canonical 20-step words into 9,317 parents, refines each parent into two children, and compares the resulting 18,634 fine cells at horizon 21. Every canonical word starts with the fixed first move F, so there are 2^20 possible full 21-step words. The partition is complete; no strategy is excluded by the comparison.

Two sources of information are kept separate throughout this report:

- A **game lower bound** must hold for every admissible strategy law.
- A **feasible value of a lower-comparison program** only upper-bounds the minimum of that program. It does not give an admissible game strategy with that expected time.

The rational witness below has the second role. The retained-residual certificate has the first.

## 2. What is meant by restoring consistency

The original cross-cell entry minimizes a disclosed-information comparison independently over each pair of cells. Different pairs can select different completions of the same private prefix. Such independent choices need not come from one conditional private-word law.

To impose consistency completely for the finite word choices, use a single distribution on full canonical 21-step words. Conditional on belonging to a given fine cell, that distribution specifies one law of completions, shared against every opponent cell. Both agents independently draw from this same distribution.

It is essential to retain the earlier self-cell inequalities. Simply replacing the old cells by full-word diagonal prices can discard stronger conditional bounds and need not produce a monotone strengthening. The coherent comparison used here preserves the original fine and coarse self-cell prices through their archived convex combination.

Let the fine cell and parent of a full word be denoted by I and P. Let the scalar fine self-cell price be f, the coarse parent price be c, and the parent mixing coefficient be lambda. For distinct words, let b be the symmetric full-word disclosed comparison computed by the original kernel. Define

\[
A_{vw}=\begin{cases}
f_j,&I(v)=I(w)=j,\\
b(v,w),&I(v)\ne I(w),
\end{cases}
\]

and

\[
C(\lambda)_{vw}=\begin{cases}
(1-\lambda_i)A_{vw}+\lambda_i c_i,&P(v)=P(w)=i,\\
A_{vw},&P(v)\ne P(w).
\end{cases}
\]

For a common full-word law, the objective is

\[
\mu^{\mathsf T}C(\lambda)\mu
=\sum_v C(\lambda)_{vv}\mu_v^2
+2\sum_{v<w}C(\lambda)_{vw}\mu_v\mu_w.
\]

The factor two includes the two ordered occurrences of each unequal pair. The self-cell entries encode lower bounds on entire conditional contributions, not pointwise costs for each individual pair inside the cell.

Conditioning on the ordered parent pair proves the validity of this comparison by the same argument as the original hybrid construction. If the fine masses are the aggregate full-word masses, then

\[
\mathbb E[T]\ge\mu^{\mathsf T}C(\lambda)\mu
\ge x^{\mathsf T}M(\lambda)x.
\]

Thus the comparison genuinely restores the common finite word law and dominates the archived matrix at the corresponding aggregate law. It still uses the original disclosed comparisons after time 21.

## 3. Exact obstruction for the fixed comparison

**Theorem.** For the archived mixing vector and continuation prices, the coherent comparison satisfies

\[
\min_{\mu\in\Delta_{2^{20}}}\mu^{\mathsf T}C(\lambda)\mu
\le c_*<\frac{17}{4},
\]

where

\[
c_*=
\frac{37910735314717799402951217622783589941948520661727140132821}
{8920264051175557162767940971598601425571020800000000000000}.
\]

**Certificate.** The witness places positive integer masses on 1,658 distinct canonical full words, with common denominator

\[
2^{40}=1099511627776.
\]

They occupy 1,645 fine cells and 1,645 parents. The exact verifier checks positivity, total mass, canonical word codes, fine-cell membership, all required integer pair costs, dominance over the original cross-cell minima, and every retained self-cell and mixing contribution. Its objective equals the displayed rational number. One feasible probability law proves the inequality; no assertion of global optimality is required.

The exact deficit from the conjectured value is

\[
\frac{17}{4}-c_*
=0.0000433734669847077926738675922864978628451485693\ldots>0.
\]

Consequently, even an exact solution of this fixed coherent program cannot certify 17/4. This is stronger than showing that a particular collection of local star inequalities gives a small gain: the witness already satisfies one common full-word law across every cross-cell interaction.

The qualification about fixed parameters is essential. At the same witness, the maximum over all allowable hybrid weights is

\[
\max_{\lambda'\in[0,1]^{9317}}
\mu_*^{\mathsf T}C(\lambda')\mu_*
=4.2503617932380344500832552237668332160780724894155\ldots.
\]

Therefore this witness does **not** rule out a proof of 17/4 after reoptimizing the hybrid weights. Nor does that larger per-witness value prove such a lower bound: the minimum over every common law would still have to be controlled.

At the same aggregate witness, the archived matrix has value

\[
x_*^{\mathsf T}M(\lambda)x_*
=4.2499440147990378027466768501589454008824794958149\ldots.
\]

The increase from coherent word choices there is

\[
\frac{30493301670996226851}{2417851639229258349412352}
=0.0000126117339774894606492822487681012546753556158\ldots.
\]

This is a same-witness difference. It does not measure, or bound from either side, the difference between the two unknown global minima. The rigorous limitation is the absolute feasible ceiling.

## 4. The new game lower bound

The numerical improvement comes from information already present in the original exact matrix decomposition. It is separate from evaluating a consistency correction at one reference vector.

Let p be an arbitrary parent-mass vector, q the archived reference probability vector, and K its positive-definite parent Gram matrix. Let gamma be the original unrounded lower certificate. The decomposition yields

\[
\mathbb E[T]\ge\gamma+(p-q)^{\mathsf T}K(p-q)+p^{\mathsf T}Np,
\]

where N is an entrywise nonnegative parent minorant of the cross-parent remainder. The diagonal of N is zero. For each distinct parent pair, its entry is obtained by taking the minimum over all four exact child residuals and rounding downward to a multiple of 2^-24.

The complete construction checks all 173,594,344 child inequalities. It then defines a smaller retained matrix using the saved dyadic weights:

\[
W_{ij}=u_i u_j\min\{N_{ij},2^{-18}\},
\qquad 0\le u_i\le1.
\]

The weights have denominator 2^24. Thus

\[
0\le W\le N
\quad\text{entrywise}.
\]

Neither N nor W needs to be positive semidefinite. The additional exact matrix certificate proves the sufficient condition

\[
Q:=K+W\succeq2^{-23}I.
\]

### The uniform recentering argument

Set

\[
\delta=p-q,\qquad A=q^{\mathsf T}Wq,\qquad
f=Wq-\alpha\mathbf1,
\]

where alpha is any scalar. Since both probability vectors have mass one, the constant component disappears from their difference. Completing the square gives

\[
\begin{aligned}
\delta^{\mathsf T}K\delta+p^{\mathsf T}Wp
&=A+2f^{\mathsf T}\delta+\delta^{\mathsf T}Q\delta\\
&=A-f^{\mathsf T}Q^{-1}f
+(\delta+Q^{-1}f)^{\mathsf T}Q(\delta+Q^{-1}f)\\
&\ge A-f^{\mathsf T}Q^{-1}f.
\end{aligned}
\]

The minimization here is over the entire affine mass-one space. Dropping nonnegativity only enlarges the domain and is valid for a lower bound. Positive definiteness is a sufficient certificate condition; it is not claimed necessary for every possible strengthening.

The geometric point is that the reference-vector credit must be reduced by the cost of moving the strategy law. Choosing the scaling weights so that the retained matrix times q is nearly constant makes this adjustment small. Simply adding the reference value A to the original bound would be invalid.

### Exact inverse-metric bound

For a saved dyadic vector v, put

\[
e=f-Qv.
\]

The exact identity and certified ridge imply

\[
f^{\mathsf T}Q^{-1}f
=2f^{\mathsf T}v-v^{\mathsf T}Qv+e^{\mathsf T}Q^{-1}e
\le2f^{\mathsf T}v-v^{\mathsf T}Qv+2^{23}e^{\mathsf T}e.
\]

Every quantity on the right is evaluated exactly from the integer inputs. Outward rounding gives

\[
A=3.2099694743708057663\ldots\times10^{-6},
\]

\[
B=\frac{1572580221}{1152921504606846976}
=1.3639959136127477457\ldots\times10^{-9},
\]

and hence

\[
A-B
=0.00000320860547845719301859503305530652900415\ldots
>\frac{32086}{10^{10}}.
\]

The strict rational rounding surplus is approximately 5.47846e-12. The saved vector is only a proposal; its numerical solve tolerance is not used as a proof.

Adding the safely rounded increment to the archived rational lower endpoint proves

\[
L_{\mathrm{new}}
=\frac{912557516882821721979207}{214748364800000000000000}
=4.249427080540087642051312141120433807373046875.
\]

The upper strategy and its exact value are unchanged. Therefore

\[
U-L_{\mathrm{new}}
=0.00125674767618023191475081580251370148\ldots<0.001257,
\]

and the exhibited upper strategy is within 0.0296% of optimal.

## 5. Exact verification and independent review

The packaged entry point performs the original four-stage replay, then all extension checks, without trusting recorded PASS files. The observed stages were:

| Stage | Result | Observed seconds |
| --- | --- | ---: |
| Original directed, lower, upper, and horizon-eight certificates | PASS | 92.48 |
| Complete parent residual reconstruction | PASS | 26.19 |
| Dense scaled matrix and ridge | PASS | 202.41 |
| Exact completed-square moments | PASS | 2.92 |
| Fully coherent fixed-comparison witness | PASS | 2.43 |

The total, including authentication and connection checks, was 327.87 seconds. All 40 original immutable input hashes matched before and after. The extension witnesses, matrix scaling hash, residual hash, matrix multiplier, and ridge were matched explicitly before the increment was accepted.

For the dense positive-definiteness proof, a floating Cholesky factor proposes a dyadic factor with denominator 2^44. The checker reconstructs its Gram matrix exactly from signed 16-bit magnitude limbs, subtracts it from the rational target, and checks every residual row for diagonal dominance. The minimum exact margin is

\[
\frac{1234756660795246808400210793}
{5192296858534827628530496329220096}
>2^{-23}.
\]

Each bounded integer limb dot product has absolute sum at most 40,014,989,108,325, below 2^53. The source factor's exact maximum squared row norm is 2,638,821,235,655,516, also below 2^53. Larger recombinations and residuals have checked 128-bit bounds. Final endpoint and witness comparisons use arbitrary-precision integers and fractions.

Independent review checked the scaling exponents, the retention inequality, the mass projection, the square-completion argument, the word comparison's conditional interpretation, the finite-horizon scope, and the final rational endpoint. An unsafe intermediate row-norm reduction was replaced by provably bounded chunks; the independently recovered norms matched all original values. The final packaged replay used the corrected checker.

## 6. Consequences for further work

The original recommendation to examine consistency was justified: pairwise completion minima can require incompatible private choices, and one common word law gives a valid strengthening. The present investigation also identifies a precise limit to that recommendation. With the existing 21-step information, mixing coefficients, and disclosed continuation prices fixed, full consistency of the word choices still leaves a feasible value below 17/4.

The ceiling does not rule out useful improvement below that value. It does show that closing the remaining gap requires more than completing this fixed finite consistency correction. Reoptimizing the local mixing, strengthening the within-cell or post-horizon comparisons, or moving to richer horizon information can evade the obstruction. Each would require its own uniform certificate; the current witness supplies no guarantee that any particular route reaches 17/4.

The residual method establishes a separate concrete improvement by using more of the exact certificate's existing information. Its durable component is the retention-and-recentering principle and its exact verification. The achieved numerical gain remains modest, and neither endpoint now determines the optimal value.

## Reproduction files

The compact supplement is **Rendezvous_Lower_Extension.zip**. It is included in the revised arXiv source under `anc/lower_extension/` and deposited in the public verification repository. It requires the unchanged **Rendezvous_Exact_Certificates.zip** from release v1.0.0. The source's `anc/lower_extension.json` identifies the fixed public revision and supplement digest.

Run the supplement's `VERIFY_EXTENSION.py` with `--certificate-root` pointing to the extracted original archive. It includes the full mathematical proof notes, the rational witnesses, the exact verifiers, input manifests, and the recorded connected replay.
