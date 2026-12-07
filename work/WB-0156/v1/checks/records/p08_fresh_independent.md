# Paper 08: frozen statement-only reconstruction

## Scope, exposure, and status

This is an independent reconstruction from the following two statement-only inputs. No manuscript proof, manuscript notes, overview, audit, other agent's proof, or derivative correction was opened before this document was frozen.

1. `p08_statement_only_input.tex`, SHA-256 `58ad94423b48d80192eea36332be6aeb984b282805e259b00f4c157b58fc4d3a`: definitions and the three circle/interval main statements.
2. `p08_additional_profile_statement.tex`, SHA-256 `2f7807934dd1e103d7a7d1eb17cb9100e13c0057c7ac19dd5dc4e171b26f6f55`: the component-profile statement, supplied subsequently by the coordinating agent without proof or outline.

The hashes above were independently checked on 2026-12-06 at 23:52:05 UTC. The author is the isolated statement-only reconstruction agent, identified by the coordinator as GPT-6 Astra in ChatGPT Pro mode; reasoning effort was not exposed. No human review or formal verification is claimed.

**Conclusion before comparison:** all four supplied statements are proved below. No unresolved mathematical gap was identified. The proof includes attainment, almost-everywhere issues, boundary conventions, the complete equality classifications, and explicit false neighboring claims. The equality classifications are proved analytically, not inferred from finite experiments.

**Source/exposure receipt:** no external literature, website, search result, source code, finite enumeration result, or mathematical proof from another agent was consulted. Thus there are no external page numbers or URLs to report. Standard one-dimensional BV facts used in the argument are developed in Section 1 rather than attributed to an uninspected reference. The coordinating agent stated that it had performed finite tests, but supplied no numerical outputs, examples, classifications, or proof details; those tests were not used here. Progress messages sent to the coordinator contained this reconstruction's own arguments.

## 1. One-dimensional preliminaries

All functions and sets are identified up to Lebesgue-null sets. Endpoints of arcs and intervals are immaterial. A nontrivial set has measure strictly between zero and the measure of the ambient connected space.

### 1.1 Bounded representatives, perimeter, and coarea

For a real function in `BV(0,1)`, its distributional derivative is a finite signed measure `mu`. A cumulative representative has the form

\[
 \widetilde f(x)=c+\mu((0,x]),\qquad 0<x<1.
\]

Indeed, this cumulative function has derivative `mu`, so its difference from `f` has zero distributional derivative and is constant almost everywhere. It is bounded, has one-sided limits, and has at most countably many discontinuities. Its pointwise variation between the endpoint traces is `|mu|((0,1))`. The latter identity follows by taking interval partitions of the signed measure and refining them; their sums of absolute interval masses increase to its total variation. On the circle the same construction is made after cutting at a continuity point and using the periodic representative. Cyclic partitions then give `|Df|(T)`, including the transition across the cut. In particular, a real one-dimensional BV function has finite essential infimum and supremum.

For a measurable set `A` whose indicator is BV, its essential indicator is a step function with finitely many transitions. On the interval, its perimeter is the number of transitions in `(0,1)`; transitions at 0 and 1 are not included. On the circle, a nontrivial set consists of finitely many positive-length proper arcs separated by positive-length gaps, and

\[
 \operatorname{Per}_{\mathbb T}(A)=2k,
\]

where `k` is the number of components. A set of perimeter zero is almost everywhere empty or full. These assertions also follow directly from the cumulative representative: every essential transition of a binary-valued function contributes one unit of variation, so finite variation permits only finitely many transitions.

For completeness, the one-dimensional coarea identity needed below is

\[
 |Df|(X)=\int_{a}^{b}\operatorname{Per}_{X}(\{f>t\})\,dt,
 \qquad a=\operatorname{ess\,inf}f,
 \quad b=\operatorname{ess\,sup}f,                 \tag{1.1}
\]

where `X` is the interval or the circle. One can obtain (1.1) from the elementary identity

\[
 |u-v|=\int_{\mathbb R}|\mathbf 1_{\{u>t\}}-
                              \mathbf 1_{\{v>t\}}|\,dt.
\]

Choose nested finite partitions whose union is dense and whose sample points are continuity points of the regulated representative. For an interval let the first and last sample points approach the endpoints; for a circle use cyclic partitions. The variation sums increase to `|Df|(X)`. For all heights outside a countable exceptional set of sample values and positive-measure level values, the corresponding binary variation sums increase to the perimeter of `{f>t}`. To see the last assertion, at every continuity point where `f(x) != t`, the sign of `f-t` is locally constant; these points cover almost all of the domain at each such height. Dense samples therefore detect every essential binary transition, and an unbounded number of detected transitions means infinite perimeter. Monotone convergence applied to the displayed elementary identity proves (1.1). Consequently the superlevel sets have finite perimeter for almost every height. All subsequent superlevel arguments discard the same harmless null set of heights as needed.

For every `t` strictly between `a` and `b`, the superlevel set has measure strictly between 0 and 1. This follows directly from the definitions of essential infimum and supremum. Thus its perimeter is at least 1 on the interval and at least 2 on the circle at every good height.

### 1.2 Median costs and their layer representation

For a measurable region `B` of measure `w>0`, put

\[
 M_B(f)=\inf_{c\in\mathbb R}\int_B|f-c|,
 \qquad q_B(t)=|B\cap\{f>t\}|.
\]

A median is any `m` satisfying

\[
 |B\cap\{f<m\}|\le w/2,
 \qquad |B\cap\{f>m\}|\le w/2.
\]

Medians exist, can be chosen in `[a,b]`, and minimize the displayed convex cost. For example, the one-sided derivatives of that cost at `m` have opposite signs exactly under the median inequalities. Alternatively, its change as the constant moves is obtained by integrating `w-2q_B(t)`.

Layer cake at a median gives the exact identity

\[
 M_B(f)=\int_a^b\min\{q_B(t),w-q_B(t)\}\,dt.    \tag{1.2}
\]

For `t<m`, the smaller quantity is `w-q_B(t)`; for `t>m`, it is `q_B(t)`. Single heights do not affect the integral, so atoms of the value distribution cause no difficulty. This proves both the formula and attainment of every constant approximation used below.

For a half-circle `I`, define

\[
 d_I(f)=M_I(f)+M_{I^c}(f).
\]

This is the best error for two arbitrary constants on `I` and `I^c`. If the larger constant is on `I^c`, exchanging the names of the halves puts the approximant in the stated class `S`. Hence

\[
 \delta(f)=\inf_{I\text{ a half-circle}}d_I(f).   \tag{1.3}
\]

Let

\[
 \phi(r)=\min(r,\tfrac12-r),\qquad 0\le r\le\tfrac12,
\]

and for a measurable set `A` put

\[
 \Phi_I(A)=\phi(|A\cap I|)+\phi(|A\cap I^c|).
\]

Then (1.2) yields

\[
 d_I(f)=\int_a^b\Phi_I(\{f>t\})\,dt.           \tag{1.4}
\]

The interval's fixed-midpoint quantity satisfies the same formula with `I=(0,1/2)` and `I^c=(1/2,1)`. Also, on either ambient space,

\[
 D(f)=\int_a^b s(t)\,dt,
 \qquad s(t)=\min(q(t),1-q(t)),\quad q(t)=|\{f>t\}|. \tag{1.5}
\]

### 1.3 Three elementary facts about the split cost

For any set `A` of measure `q`, with `s=min(q,1-q)`, one has

\[
 \min(s,\tfrac12-s)\le\Phi_I(A)\le s.           \tag{1.6}
\]

For the upper bound, each minimum defining `Phi` is bounded by the occupied measure and by the unoccupied measure in that half. Summing bounds it by both `q` and `1-q`.

For the lower bound, complementation leaves `Phi` unchanged, so suppose `q<=1/2` and write `u=|A cap I|`, `v=q-u`. If both `u,v<=1/4`, then `Phi=q`. Otherwise, say `u>1/4`, and necessarily `v<1/4`; then

\[
 \Phi_I(A)=\tfrac12-u+v=\tfrac12-q+2v
 \ge\tfrac12-q.
\]

This proves (1.6). Two consequences will be important:

* If `q=1/4` or `q=3/4`, then `Phi_I(A)=1/4` for **every** half-circle or fixed interval split, irrespective of the geometry of `A`.
* If `q=1/2` and `r=|A cap I|`, then

\[
 \Phi_I(A)=\tfrac12-2|r-\tfrac14|.              \tag{1.7}
\]

Thus in the latter case `Phi_I(A)=1/2` exactly when each half contains measure `1/4` of `A`.

### 1.4 Attainment

All constant medians are attained by Section 1.2. The interval's two constants can be chosen independently, so its two-constant infimum is attained as well.

For the circle write `I_x=(x,x+1/2)` modulo 1. Clamp both proposed constants to `[a,b]`; this never increases the error. The resulting parameter domain

\[
 \mathbb T\times[a,b]^2
\]

is compact. The error integral is continuous in the two constants and in `x`: changes in `x` change the indicator of the half-circle continuously in `L^1`, while all values are uniformly bounded. Therefore its minimum exists. Exchanging the halves if necessary orders the two constants as required by `S`. Constants themselves present no exception. If constants were removed from `S`, a constant input would still have infimum zero but could not attain it with a genuinely nonconstant approximant.

## 2. A simultaneous half-circle for all one-component levels

Here is the geometric ingredient behind the circle and profile bounds.

**Nested-arc lemma.** Let `A_t` be any family of proper arcs on the circle that is nested modulo null sets. There is a half-circle `I` such that

\[
 A_t\subset I\quad\text{if }|A_t|\le\tfrac12,
 \qquad
 I\subset A_t\quad\text{if }|A_t|\ge\tfrac12,   \tag{2.1}
\]

with all inclusions understood modulo null sets.

To prove it, take the increasing essential union `U` of the arcs of length at most `1/2`, and the decreasing essential intersection `C` of those of length at least `1/2`. Set `U=empty` or `C=T` when the corresponding subfamily is empty. The union and intersection can be obtained from countable cofinal sequences by choosing arc lengths approaching their supremum and infimum. If a supremum or infimum length is attained, nesting makes every same-length arc equal modulo null sets. Thus no uncountable-union issue is involved.

Nested limits of proper arcs remain arcs, possibly empty or full here; this follows by unwrapping inside one fixed containing proper arc, or by the analogous argument for complements. We have

\[
 U\subset C,\qquad |U|\le\tfrac12\le|C|.
\]

A half-circle can be fitted between them. Explicitly, after unwrapping a proper `C=[c,d]` and a nonempty `U=[u,v]` inside it, its left endpoint may be chosen in

\[
 [c,d-\tfrac12]\cap[v-\tfrac12,u].
\]

This intersection is nonempty because `c<=u`, `v<=d`, `v-u<=1/2`, and `d-c>=1/2`. The empty/full cases require only extending an arc to length `1/2` or selecting a half-circle inside a longer arc. This proves the lemma.

Apply the lemma to **all good one-component strict superlevel sets of `f`**, a nested family. For its chosen half-circle `I`, a one-component level of measure at most `1/2` lies inside `I`, and a level of measure at least `1/2` contains `I`. Consequently

\[
 \Phi_I(\{f>t\})=\min(s(t),\tfrac12-s(t))
 \quad\text{whenever }k(t)=1.                 \tag{2.2}
\]

For all remaining good heights, (1.6) gives `Phi_I<=s`. The geometric construction works even if no level has exactly half the circle's measure, and even if many other levels have several components.

## 3. The sharper component-profile theorem

For a nonconstant circle function, coarea gives

\[
 V(f)=2\int_a^b k(t)\,dt,
 \qquad
 \frac{E(f)}4=\int_a^b\left(\frac{k(t)}2-s(t)\right)dt.
                                                               \tag{3.1}
\]

Choose `I` from Section 2. By (1.3), (1.4), (2.2), and the upper bound in (1.6),

\[
 \delta(f)\le d_I(f)
 \le B(f):=
 \int_{\{k=1\}}\min(s,\tfrac12-s)\,dt
 +\int_{\{k\ge2\}}s\,dt.                      \tag{3.2}
\]

For `k=1`, the difference between the integrand in (3.1) and the first integrand in (3.2) is

\[
 \tfrac12-s-\min(s,\tfrac12-s)=(\tfrac12-2s)_+.
\]

For `k>=2`, that difference is `k/2-2s`, which is nonnegative because `s<=1/2`. Therefore

\[
 B(f)=\frac{E(f)}4-\mathcal R(f),
\]

with precisely the nonnegative remainder in the supplied statement. All terms are integrable: the level-height interval has finite length and `int k=V/2<infinity`. This proves the entire profile theorem and, in particular, the stability inequality. A constant function has empty nontrivial level interval and satisfies the same zero identities if that convention is used.

## 4. The circle's sharp inequalities and first equality statement

At every nontrivial good circle level, `k>=1` and `s<=1/2`, so

\[
 D(f)=\int_a^b s(t)\,dt
 \le\int_a^b\frac{k(t)}2\,dt=\frac{V(f)}4.      \tag{4.1}
\]

The stability inequality has already been proved by (3.2), and attainment was proved in Section 1.4.

If `f` is nonconstant and equality holds in (4.1), its nonnegative levelwise difference vanishes almost everywhere. Hence

\[
 k(t)=1,\qquad q(t)=\tfrac12
 \quad\text{for almost every }t\in(a,b).
\]

Nested sets of the same measure are equal modulo null sets. Alternatively, taking limits of `q(t)` as `t` approaches the endpoints gives

\[
 |\{f=a\}|=|\{f=b\}|=\tfrac12.
\]

There is therefore no intermediate-value part of positive measure, and a good superlevel set is a half-circle `I`. Thus `f=a+(b-a)1_I` almost everywhere. Conversely such a function has

\[
 V(f)=2(b-a),\qquad D(f)=\frac{b-a}{2},
\]

so equality holds. Constants also satisfy equality and belong to `S`. This proves the asserted exact equality class for the first inequality.

For sharpness of the stability coefficient take `f=1_A`, where `A` is a single arc of length `p` with `1/4<=p<1/2`. Its best half-circle error, by (1.6) and containment of the arc in a half-circle, is

\[
 \delta(f)=\tfrac12-p,
 \quad D(f)=p,
 \quad V(f)=2,
 \quad E(f)=2-4p>0.
\]

Hence `delta(f)/E(f)=1/4`, so no smaller coefficient works even on single-arc indicators. Taking `p=1/2` also verifies sharpness of the first coefficient.

## 5. All circle stability equality cases

### 5.1 Consequences of equality in the profile proof

Suppose `f` is nonconstant and

\[
 \delta(f)=E(f)/4.
\]

Use the half-circle `I` from Section 2. The chain

\[
 \delta(f)\le d_I(f)\le B(f)=E(f)/4-\mathcal R(f)\le E(f)/4
\]

forces equality everywhere. In particular, `R(f)=0`. Its integrands are nonnegative, so almost every nontrivial height satisfies exactly one of the following alternatives:

\[
 \begin{array}{ll}
 k(t)=1,&q(t)\in[\tfrac14,\tfrac34];\\[2pt]
 k(t)=2,&q(t)=\tfrac12.
 \end{array}                                                    \tag{5.1}
\]

No level of three or more components can occur on a positive-measure set of heights. Moreover, equality in the upper split-cost bound at every good two-component height gives

\[
 |\{f>t\}\cap I|=|\{f>t\}\cap I^c|=\tfrac14.    \tag{5.2}
\]

The measure bounds in (5.1) imply both endpoint plateau bounds. Indeed, as `t` decreases to `a`, `q(t)` increases to `1-|{f=a}|`; as `t` increases to `b`, it decreases to `|{f=b}|`. Thus each endpoint plateau has measure at least `1/4`.

If two-component heights have measure zero, almost every nontrivial superlevel is an arc, so `f` is circularly unimodal. This is exactly class (i).

### 5.2 A positive band of two-component heights

Suppose instead that two-component heights have positive measure. All their superlevel sets are nested and have the same measure `1/2`; hence they agree modulo null sets with one fixed two-component set `Q`. Define

\[
 \ell=\operatorname{ess\,sup}_{Q^c} f,
 \qquad h=\operatorname{ess\,inf}_{Q} f.
\]

Every height for which the superlevel equals `Q` lies in `[ell,h]`, apart from endpoint conventions. Since such heights have positive measure, `ell<h`. For every `t` in `(ell,h)`, the superlevel is exactly `Q` modulo null sets. For `t>h` it is a subset of `Q` of measure strictly less than `1/2`; for `t<ell` it contains `Q` and has measure strictly greater than `1/2`. By (5.1), almost every nontrivial height in these outer ranges is a one-component height. There cannot be another two-component set of measure `1/2` because nesting would make it equal to `Q`.

By (5.2), `|Q cap I|=|Q^c cap I^c|=1/4`. For almost every `t` in `(h,b)`, the sandwich property says

\[
 \{f>t\}\subset Q\cap I.
\]

Its measure is at least `1/4` by (5.1), so it has measure exactly `1/4`. These upper sets are nested, hence they all equal a single quarter-length arc `U`, if `h<b`. Similarly, for almost every `t` in `(a,ell)`,

\[
 \{f\le t\}\subset Q^c\cap I^c
\]

and the set on the left has measure at least `1/4`; it therefore equals one fixed quarter-length arc `L`, if `a<ell`.

Consequently, layer cake gives the following exact structure before the geometry of `Q` is determined:

* On `Q`, the function has value `b` on `U` and value `h` on `Q\U`, if `h<b`; it is constant `h=b` on `Q` if that upper band is empty.
* On `Q^c`, it has value `a` on `L` and value `ell` on `Q^c\L`, if `a<ell`; it is constant `ell=a` on `Q^c` if that lower band is empty.

No inference about individual exceptional heights is required: equality of almost all superlevel sets determines the function almost everywhere.

### 5.3 Global minimization forces antipodal quarters

The outer quarter/three-quarter levels have split cost `1/4` for **every** half-circle, by Section 1.3. Hence for an arbitrary half-circle `K`,

\[
 d_K(f)=\frac{(\ell-a)+(b-h)}4+(h-\ell)\Phi_K(Q). \tag{5.3}
\]

The profile expression, and hence `E(f)/4`, is

\[
 \frac{(\ell-a)+(b-h)}4+\frac{h-\ell}{2}.        \tag{5.4}
\]

Because `h-ell>0`, equality of the global infimum with (5.4) implies

\[
 \inf_K\Phi_K(Q)=\tfrac12.
\]

But every such split cost is at most `1/2`. Thus **every** half-circle has split cost `1/2`, and (1.7) gives

\[
 |Q\cap(x,x+\tfrac12)|=\tfrac14
 \quad\text{for every }x\in\mathbb T.          \tag{5.5}
\]

This is the step that rules out further equality cases; one selected balanced cut alone would be insufficient.

The function on the left of (5.5) is an absolutely continuous periodic sliding integral. Its derivative is

\[
 \mathbf1_Q(x+\tfrac12)-\mathbf1_Q(x)
 \quad\text{for almost every }x.
\]

It is constant, so `Q` is invariant modulo null sets under translation by `1/2`. Its two positive-length components each have length less than `1/2`. The half-turn cannot fix either proper component, and must interchange them. They therefore have equal length `1/4`. The two intervening gaps are also interchanged and have length `1/4`. Thus

\[
 Q=J_0\cup J_2
\]

for four consecutive quarter-circle arcs. Any quarter-length arc contained in `Q` equals one entire component, and any such arc contained in `Q^c` equals one entire gap. The function is therefore constant on each of `J_0,J_1,J_2,J_3`, with alternating values

\[
 h_0,l_0,h_1,l_1,
 \qquad \min(h_0,h_1)=h>\ell=\max(l_0,l_1).
\]

This proves necessity of class (ii) in the branch with a positive two-component height band. The stated weak inequality also includes its boundary cases, addressed below.

### 5.4 Sufficiency of both classes

For a circularly unimodal function with both endpoint plateaux of measure at least `1/4`, every nontrivial level has `q` in `[1/4,3/4]`, and almost every such level has `k=1`. For every half-circle `K`, the lower bound in (1.6) gives

\[
 d_K(f)\ge\int_a^b(\tfrac12-s(t))\,dt.
\]

The sandwich half-circle attains this lower bound. Coarea gives `V=2(b-a)`, so

\[
 \delta(f)=\int_a^b(\tfrac12-s(t))\,dt
 =V(f)/4-D(f)=E(f)/4.
\]

Now take a function constant on four consecutive quarters with alternating values satisfying `min(h0,h1)>=max(l0,l1)`. Put

\[
 a=\min(l_0,l_1),\quad \ell=\max(l_0,l_1),
 \quad h=\min(h_0,h_1),\quad b=\max(h_0,h_1).
\]

Between `a` and `ell`, its superlevel is the complement of a low quarter. Between `ell` and `h`, it is the union `Q` of the two high quarters. Between `h` and `b`, it is a high quarter. Empty height bands contribute zero. The first and last bands have split cost `1/4` for every cut, while half-turn invariance of `Q` gives split cost `1/2` for every cut in the middle band. Therefore

\[
 \delta(f)=D(f)=\frac{(\ell-a)+(b-h)}4+\frac{h-\ell}{2}.
\]

Coarea gives

\[
 V(f)=2[(\ell-a)+(b-h)]+4(h-\ell),
\]

and hence `V/4-D=delta`. This remains valid when `h=ell`, when some adjacent values coincide, and when all values are equal. It proves sufficiency without imposing a strict high/low separation. Constants satisfy the zero equality separately as well. The complete circle classification follows.

## 6. The interval inequalities and their equality cases

Let `A_t={f>t}` in `(0,1)`, let `p(t)=Per_(0,1)(A_t)`, and use the fixed split `H=(0,1/2)`. Coarea and the median formulas give

\[
 V_J(f)=\int_a^b p(t)\,dt,
 \quad D_J(f)=\int_a^b s(t)\,dt,
 \quad\delta_J(f)=\int_a^b\Phi_H(A_t)\,dt.       \tag{6.1}
\]

The last equality is an equality, not merely an upper bound: the two separate medians minimize the two half-interval costs independently.

### 6.1 A complete level-set inequality

For every nontrivial finite-perimeter interval set `A`,

\[
 s+\Phi_H(A)\le\frac{\operatorname{Per}(A)}2.   \tag{6.2}
\]

Here are all equality possibilities.

**One transition.** The set is a prefix or suffix. By complementation and reflection, take `A=(0,q)` with `q<=1/2`. Then

\[
 s+\Phi_H(A)=q+\min(q,\tfrac12-q)
 =\begin{cases}2q,&q\le1/4,\\1/2,&q\ge1/4.\end{cases}
\]

Thus equality holds exactly when the original set has measure in `[1/4,3/4]`.

**Two transitions.** Always `s<=1/2` and `Phi_H<=1/2`, so (6.2) holds. Equality requires `q=1/2` and occupied measure `1/4` in each half. A two-transition interval set is either one interior interval or the complement of one interior interval. These measure conditions force it to be exactly

\[
 C=(\tfrac14,\tfrac34)
 \quad\text{or}\quad C^c=(0,\tfrac14)\cup(\tfrac34,1)
 \quad\text{modulo null sets}.                 \tag{6.3}
\]

For example, an interior interval of length `1/2` has first-half intersection of length `1/4` only when its left endpoint is `1/4`; complementation handles the other case.

**Three or more transitions.** The left side is at most 1, whereas the right side is at least `3/2`. Equality is impossible.

Integrating (6.2) proves

\[
 \delta_J(f)\le V_J(f)/2-D_J(f).
\]

Also `s<=1/2<=p/2` at every nontrivial good height, so

\[
 D_J(f)\le V_J(f)/2.
\]

Attainment was already proved in Section 1.4.

### 6.2 Equality in the first interval inequality

For a nonconstant function, equality forces `p=1` and `q=1/2` almost everywhere in height. The level set is therefore one fixed first or last half of the interval. Its orientation cannot vary with height because the two distinct halves are not nested. Endpoint limits of the distribution show that `f` has only two values, each on one half. Conversely, arbitrary constants on the two halves give `V_J=|a-b|` and `D_J=|a-b|/2`. This includes the constant case and proves the precise first equality statement.

### 6.3 Equality in the second interval inequality: necessity

Since (6.2) has a nonnegative difference at every good height, equality of its integrals forces equality almost everywhere in (6.2). Thus every good nontrivial level is either a prefix/suffix of measure in `[1/4,3/4]`, or one of the two special sets in (6.3).

If the two-transition levels have measure zero, all good nontrivial levels are prefixes or all are suffixes. A nontrivial prefix and nontrivial suffix cannot contain one another modulo null sets, so nesting excludes any mixture. Layer cake therefore gives a monotone representative, increasing for suffixes and decreasing for prefixes. Taking distribution limits at `a` and `b` gives minimum and maximum plateaux of length at least `1/4`. This is class (i).

If two-transition levels have positive measure, their sets cannot mix `C` and `C^c`, since these two measure-`1/2` sets are distinct and not nested. Fix the one that occurs. As in Section 5.2, it occupies one positive-width height band and all other nontrivial good levels have one transition.

If the two-transition set is `C`, no nontrivial prefix or suffix can lie inside `C`, since such a set touches an endpoint and `C` is separated from both endpoints. Hence there are no higher nontrivial levels: `f` is constant at its maximum `c` on the middle half. A lower one-transition level containing `C` must be a prefix or suffix of length at least `3/4`; the equality condition caps its length at `3/4`. Thus it is exactly `(0,3/4)` or `(1/4,1)`. Nesting permits only one orientation. It follows that `f` is constant on each outside quarter, with values `a0,b0` no greater than `c`.

If the two-transition set is `C^c`, no nontrivial prefix or suffix can contain it, because it meets both endpoints. Hence there are no lower nontrivial levels: the middle half has the minimum value `c`. Higher one-transition levels lying inside `C^c` must be precisely the first or the last quarter, and nesting again fixes their orientation. The outer quarter values `a0,b0` are at least `c`.

These are exactly the asserted three-block functions with center value above both endpoints or below both endpoints. This reasoning also covers a missing outer height band and equal outer values.

### 6.4 Sufficiency and sharpness on the interval

A monotone function with both extreme plateaux at least a quarter has all nontrivial superlevels equal to prefixes or suffixes of measures in `[1/4,3/4]`; every level saturates (6.2). Therefore its second stability inequality is an equality.

A function with values `a0,c,b0` on the first quarter, middle half, and last quarter, with `c>=max(a0,b0)`, has nontrivial levels among `C`, `(0,3/4)`, and `(1/4,1)`. With `c<=min(a0,b0)`, they are among `C^c`, `(0,1/4)`, and `(3/4,1)`. Each such level saturates (6.2). This proves sufficiency, including equalities among the listed values and overlaps between the two classes. Constants have all quantities zero.

For sharpness of the first coefficient, use the indicator of the first half: `V_J=1`, `D_J=1/2`. For sharpness of the second coefficient, use the indicator of the first quarter: `V_J=1`, `D_J=1/4`, and `delta_J=1/4`. An inequality `delta_J<=c V_J-D_J` therefore requires `c>=1/2`. In both examples there are no boundary jumps in `V_J`; adding artificial endpoint jumps would answer a different problem.

## 7. Adversarial checks and false neighboring claims

The analytic argument above proves the statements without finite verification. The following explicit tests were chosen to challenge potentially overbroad or overly restrictive equality descriptions.

### 7.1 A unimodal function need not saturate stability

Let `f` be the indicator of a single circle arc of length `1/8`. It is circularly unimodal, but

\[
 V=2,\quad D=1/8,\quad E/4=3/8,\quad\delta=1/8.
\]

The last value follows from (1.6), since every half-circle split costs exactly the total occupied measure for a set of measure at most `1/4`. Thus the neighboring claim “every circularly unimodal function is a stability equality case” is false. The plateau threshold in class (i) is essential.

### 7.2 Large endpoint plateaux alone do not characterize equality

Let

\[
 A=(0,\tfrac16)\cup(\tfrac13,\tfrac12)\cup(\tfrac23,\tfrac56),
 \qquad f=\mathbf1_A.
\]

Both extreme plateaux have measure `1/2`, but `A` has three components. Here

\[
 V=6,\quad D=1/2,\quad E/4=1.
\]

A half-circle consists of one full period of length `1/3` plus one further interval of length `1/6`. Hence its intersection with `A` has measure between `1/6` and `1/3`, and both endpoints are attained. Formula (1.7) gives

\[
 \delta=\tfrac12-2(\tfrac1{12})=\tfrac13<1.
\]

Thus “both extreme plateaux have measure at least a quarter” is not a sufficient equality condition without the geometry required in classes (i) and (ii).

### 7.3 Stability equality need not mean zero deficit or unimodality

For two antipodal high quarters, `f=1_(J0 union J2)`, one has

\[
 V=4,\quad D=1/2,\quad E=2,\quad\delta=1/2=E/4.
\]

Every half-circle sees exactly one quarter of high values. The deficit is positive and the superlevel has two components. This directly excludes both neighboring claims “stability equality implies `E=0`” and “every circle equality case is circularly unimodal.”

### 7.4 The interval's midpoint is a substantive restriction

For `f=1_(0,1/4)`, the interval stability equality is positive: `delta_J=1/4`. A freely movable two-valued split would reproduce the function exactly and give distance zero. Therefore replacing the fixed midpoint by a movable breakpoint changes the distance and its equality statement. The supplied theorem correctly fixes the midpoint.

### 7.5 Counterexample search outcome and limits

The sharpness examples, the tiny-arc example, the three-component periodic example, unequal alternating quarter values, constant functions, and coincident adjacent quarter values were all checked by the exact formulas in this document. None refutes a supplied statement. No claim of exhaustive computational verification is made. The complete necessity arguments in Sections 5 and 6, rather than these controls, establish the classifications.

## 8. Freeze and comparison protocol

This document records the complete reconstruction **before** target-proof access. The coordinating agent must receive its SHA-256 receipt and read-only status before authorizing a comparison. Any later manuscript comparison, correction, or qualification must be written to a separately named post-freeze record; this file is not to be silently revised.

Mathematical dependencies are explicitly: the one-dimensional derivative-measure representation and coarea derivation in Section 1; median layer formulas; the nested-arc lemma; and the elementary split-cost inequalities. No unproved implication from a finite family of test functions is used.
