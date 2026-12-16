# Weak seeds for the circulant construction

Supplement to *Joint Limits of Sum and Difference Representations of Integer Sets*

Discovery Lab · v1.0.1 · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

[Main manuscript (PDF)](../paper/joint-sum-difference-representations.pdf) · [TeX source](../paper/main.tex)

## The input to Theorem 10.1

For $A=\{a_1,\ldots,a_k\}\subseteq\mathbb Z/m\mathbb Z$, write

$$
F_m(A)=\{\alpha a_i+\beta a_j\mid i\ne j,\ \alpha,\beta\in\{1,-1\}\},
\qquad h=m-|F_m(A)|.
$$

**Weak seed assertion.** For each parity there is a sequence of moduli $m$ of that parity tending to infinity, with sets $A$ satisfying

$$
k\le\sqrt{m/2},\qquad h=o(m).
$$

Since $|F_m(A)|\le4\binom{k}{2}$, we then have $k\sim\sqrt{m/2}$. These are the two subsequences needed in the proof of Theorem 10.1. There one fixes an odd seed modulus for even degrees and an even seed modulus for odd degrees, then enlarges the seed and covers the missing fibres. Here we prove only the seed assertion. The construction selects the moduli and gives no conclusion for every prescribed graph order.

The main manuscript does not depend on this supplement. It obtains $k\sim\sqrt{m/2}$ and $h=o(m)$ for all sufficiently large moduli from the joint realization theorem via Section 2.4. The direct proof below bypasses that theorem. It shares the four graphs, the two finite-field constructions and the use of carry buffers with the main proof, so it provides only a partial check on the arithmetic common to both arguments.

The coarse residue will be the **lowest** digit. At each coarse address we shall need only one induced matching. We need to find a representation, so additional representations are harmless. The last carry can be discarded.

## 1. Conditional exclusion at a common address

Fix a number $l$ of labels and $0<\varepsilon<1/2$. We first construct an odd modulus $m_0$, probability measures $w_i$ on $\mathbb Z/m_0\mathbb Z$ for the labels, a set of at most $\varepsilon m_0$ bad residues, and forbidden relations on pairs of residues of distinct labels. Reversing the order transposes the relation. Draw the residues $X_i$ independently with laws $w_i$.

**Unconditional cost.** For any two distinct labels $i,j$, the sampled pair $(X_i,X_j)$ is forbidden with probability at most $\varepsilon$.

**Marginal probabilities.** For any distinct labels, any signs and any good residue $t$,

$$
\mathbb P(\alpha X_i+\beta X_j=t)=\frac{1\pm\varepsilon}{m_0},
$$

where $\pm$ gives two-sided bounds.

**Conditional exclusion.** For two pairs on four distinct labels with specified signs, condition on both signed sums equalling the same good residue. Any specified cross, joining one end of each pair, is then allowed with probability at most $\varepsilon$.

### 1.1. Adding outside vertices to a family of graphs

We use the following enlargement twice. Over a sufficiently large finite field $K$ of odd characteristic, suppose each of finitely many active vertices has a graph $(x,f_i(x))$ with $x$ in an $a$-dimensional subspace $P_i$ of a front space $K^{2a-1}$. The last coordinate is the height. We can add any fixed finite number of outside vertices so that every pair of distinct vertices involving an outside vertex decomposes every target uniquely with arbitrary nonzero coefficients.

Add $K^{2b}$ to the front space, with $b$ larger than the total number of incidences $(v,i)$ between outside and active vertices. Extend each active plane by a $b$-plane $D_i$ in the new space, ignoring the new variables in its height. Choose these planes pairwise complementary by using distinct scalar slopes. For any two active vertices the new coordinates of a weighted sum now have a unique decomposition independent of the old coordinates.

For each outside vertex $v$ force a column $r_{vi}\in D_i$ into its front plane for every active $i$. Require all forced columns to be linearly independent. Also require, for each $v,i$, the columns $r_{vj}$ with $j\ne i$ to be independent modulo $D_i$. The first requirement alone can be met by avoiding the span of the previous columns at each choice. Each quotient requirement alone is possible since $D_j$ maps isomorphically onto $K^{2b}/D_i$ for $j\ne i$. Choose a nonzero minor polynomial for each rank requirement. Their product is nonzero and has bounded degree, so over sufficiently large fields all requirements hold simultaneously for some choice.

Complete each outside plane to dimension $a+b$, requiring every pair involving an outside vertex to span the full front space of dimension $2(a+b)-1$. For an active partner, omit the one common forced column and complete a basis in the quotient by the active plane. For two outside partners the combined forced columns are independent and the two completed bases together allow one redundant column. The same product of minors argument imposes the ranks simultaneously.

Take linear heights on the outside planes, nonzero on each of their forced columns and distinct on the intersection line of each pair of outside planes. This avoids finitely many proper hyperplanes. Along a fibre of a weighted front sum, move the first variable in the common direction divided by its coefficient and the other in the opposite direction divided by its coefficient. The height sum has nonzero slope, since an active height is constant in a forced direction. This proves the asserted uniqueness.

### 1.2. Four graphs

Fix a choice of four labels, signs and cross. Number the pairs $12,34$ and the cross $13$. For a large odd prime $p$ take $K=\mathbb F_p$ and give $K^7$ the ordered basis

$$
e_{12},e_{13},e_{14},e_{23},e_{24},e_{34},e_0.
$$

The first three basis vectors of $P_i$ are the edge axes incident with $i$, in the displayed order. The fourth vectors for the four planes are respectively

$$
e_0,\quad e_0+e_{34},\quad e_0+e_{14}+e_{24},\quad
e_0+e_{12}+e_{13}+e_{23}.
$$

Two triples span five edge axes. The difference of the fourth vectors has coefficient $\pm1$ on the missing axis, so the planes span $K^7$ and intersect in $Ke_{ij}$. In local coordinates $(x,y,z,t)$ set

$$
\begin{aligned}
 f_1&=-xy+xt+yz-yt, & f_2&=xz-xt-yz,\\
 f_3&=-xy-xz+yt, & f_4&=xy-xt+yz-yt+t^2.
\end{aligned}
$$

Use the linear forms $L=(0,1,0,0,1,0,-1)$ and $R=(-1,0,1,1,0,1,-1)$ in the ambient basis. For $a_i\in P_i$ with $\sum_i a_i=0$ we have

$$
\sum_i f_i(a_i)=L(a_1+a_2)R(a_1+a_3).
$$

Indeed the $t_i$ sum to zero and the four local triples have the form

$$
\begin{aligned}
 &(A,B,C),\quad (-A-t_4,D,E),\\
 &(-B-t_4,-D-t_4,F),\quad (-C-t_3,-E-t_3,-F-t_2).
\end{aligned}
$$

Substitution with $t_4=-t_1-t_2-t_3$ gives $(B+E-t_1-t_2)(-A+C-D+F-t_4-t_1)$ on both sides.

For the requested signs $(\alpha,\beta),(\alpha',\beta')$ put $\rho=(\alpha,\beta,-\alpha',-\beta')$. Use graph points $(a_i,\rho_i f_i(a_i))$. If the signed pairs hit the same target then $\sum_i\rho_i a_i=0$ and $\sum_i f_i(a_i)=0$. Apply the identity to $\rho_i a_i$, using quadratic homogeneity. If $L$ is nonzero on the common front target, we obtain

$$
R(\rho_1a_1+\rho_3a_3)=0.
$$

Forbid this cross. Its unconditional probability for independent uniform graph points is $1/p$, since $R(e_{12})\ne0$.

We also need decoding for arbitrary choices of the pair and signs. For nonzero coefficients $c_i,c_j$, a front fibre runs in direction $(e_{ij}/c_i,-e_{ij}/c_j)$. The pure squares on these axes vanish, making the height sum affine along the fibre. Write $df(a;e)=f(a+e)-f(a)-f(e)$. The slope is $\rho_i\,df_i(a_i;e_{ij})-\rho_j\,df_j(a_j;e_{ij})$. The triples of polar forms for the four rows are

$$
\begin{aligned}
 &(-y+t,-x+z-t,y),\quad (z-t,-z,x-y),\\
 &(-y-z,-x+t,-x),\quad (y-t,x+z-t,y).
\end{aligned}
$$

All are nonzero. The two endpoint variables are independent, so the slope is a nonzero linear form on the input space, constant on each fibre. It vanishes on exactly $1/p$ of the front targets. Every other target has a unique decomposition.

Use Section 1.1 to add the remaining labels. The full output dimension $d$ is even and independent of $p$. Each graph has $p^{d/2}$ points.

### 1.3. Passing from vectors to residues

For odd $s$ write $[x]_s$ for the representative in $D_s=\{-(s-1)/2,\ldots,(s-1)/2\}$. Centred mixed-radix digits give a unique representative in the centred interval for the product radix. With two signed inputs, carries starting at zero stay in $\{-1,0,1\}$.

Take another large odd prime $h_0$. Before each of the $d$ field digits of a uniform graph point, insert an independent uniform digit of radix $h_0$. The radices from low to high are $h_0,p,\ldots,h_0,p$, with product $P=(h_0p)^d$. Write a target as $(b_j,z_j)_{j=1}^d$. Enumerate the strings $e\in\{-1,0,1\}^d$ of carries entering the field digits. Discard any target for which some pair of distinct labels and signs fails to decode uniquely at $z-e$ for some $e$. Also discard $L(z)=0$ on the original seven front coordinates. The total loss is $O_{\mathrm{fixed}}(1/p)$, with the dimension and label set fixed.

For a given $e$ the required two graph vectors have probability $p^{-d}$. They determine the actual carries $c_j(e)$ out of the field digits, with $c_0=0$. The signed sum of two uniform independent centred digits of radix $h_0$ equals an integer $v$ with probability $h_0^{-1}\Lambda(v/h_0)$, where $\Lambda(x)=(1-|x|)_+$. The required sum at position $j$ is $b_j-c_{j-1}(e)+h_0e_j$. Each representation has a unique carry string, and the top carry is ignored. The hit probability multiplied by $P$ is therefore

$$
\sum_{e\in\{-1,0,1\}^d}
 \prod_{j=1}^d\Lambda\left(\frac{b_j-c_{j-1}(e)}{h_0}+e_j\right)
 =1+O_d(1/h_0).
$$

Even though the $c_j$ can depend on the entire string, replacing them by zero costs at most $3^dd/h_0$ by the Lipschitz bound. Then the three translates sum to one at each position. The term $e=0$ is at least $3^{-d}$ for large $h_0$, and the total is at most two. Conditional on the two hits at the same good target, the two independent pairs thus both use zero strings with probability at least $\kappa=3^{-2d}/4$. In that case they have the same field target and the cross is forbidden by Section 1.2.

For each choice of labels, signs and cross take enough independent copies that $(1-\kappa)^b\le\varepsilon$ for $b$ copies. Only then choose all the primes $p,h_0$ distinct and sufficiently large. Form the product modulus $m_0$ by the Chinese remainder theorem and take the unions of bad sets and of forbidden relations lifted from the factors. The hit probabilities multiply, and conditional on full hits the laws across factors still factorize. The finite products and union bounds give the three assertions of Section 1. With fewer than four labels uniform laws on an odd modulus and empty forbidden relations suffice.

## 2. One induced matching per coarse address

Choose $Q=3^{2e}$ and $T=2^\ell\ge Q+1$ tending to infinity with $T/Q\to1$. This is possible since $\log_2 9$ is irrational and the fractional parts of $e\log_2 9$ come arbitrarily close to one from below. With $Q,T$ fixed, choose $l$ large compared with $Q^2$, then $\varepsilon$ sufficiently small, and apply Section 1. Let $H$ tend to infinity through multiples of $m_0$ of the desired parity. Sample

$$
v=\left\lfloor\sqrt{QH/2}\right\rfloor
$$

independent vertices. Each has a uniform label $i$ and a position obtained by sampling $w_i$ and lifting uniformly modulo $H$.

Call an unordered pair of vertices a support. For each integer $0<s<H/2$ above a good residue, let $X_s$ count hits at $s\bmod H$ from supports with distinct labels, testing all four sign choices in a fixed endpoint order. Each admissible residue pair modulo $m_0$ has $H/m_0$ lifts giving that hit. Thus

$$
\begin{aligned}
 \mathbb E X_s
 &=\binom v2(1-1/l)\frac{4(1\pm\varepsilon)}{H}\\
 &=Q(1-1/l)(1\pm\varepsilon)+o_H(1),\\
 \operatorname{Var}X_s
 &\le\mathbb E X_s+O_{\mathrm{fixed}}\big((v^3+v^2)/H^2\big).
\end{aligned}
$$

For the variance, disjoint supports are independent. With one common vertex, condition on it. Each remaining position is then prescribed and has probability at most $m_0/H$. On one support opposite sign patterns cannot both hit $s$ since $2s\ne0\bmod H$. For a sum and a difference the determinant is $\pm2$, giving at most two solutions even for even $H$ by elimination. These same bounds show that the probability of any two hits sharing a vertex or repeating a support is $o_H(1)$. Discard the entire address if this occurs.

Also discard the address if two disjoint hits repeat a label or if a cross between two hits on four distinct labels is allowed. For the first event, a repeated label has prior probability $O(1/l)$ and conditional on the labels the two hits are independent, each of probability at most $(1+\varepsilon)/H$ when its labels differ. Summing gives $O(Q^2/l)$. For the second event the equal number of lifts preserves the conditional residue law. The cross bound in Section 1 therefore gives total probability $O(Q^2\varepsilon)$.

Globally delete forbidden supports, at most $\varepsilon\binom v2$ in expectation. Delete all vertices whose positions are repeated. This removes $O_{\mathrm{fixed}}(v^2/H)$ vertices in expectation, incident with $o_H(QH)$ supports in expectation. Each deleted support costs at most two hits on the positive half of the cycle.

If $N_s$ hits remain at a surviving address, keep exactly $\min(T,N_s)$ and assign them distinct binary words of length $\ell$. Denote this matching with its signs and words by $M_s$, taking it empty at bad or discarded addresses. Keep only the supports in the union of these matchings. In the resulting simple graph each $M_s$ is induced, since every cross between two of its edges was forbidden. Each support occurs in at most two matchings. If used twice it has opposite relative signs in the two uses, one sum and one difference up to overall sign.

By $\mathbb E(T-X_s)_+\le|T-\mathbb E X_s|+\sqrt{\operatorname{Var}X_s}$ and the deletion bounds,

$$
\mathbb E\left[\frac{2}{HT}\sum_{0<s<H/2}(T-|M_s|)\right]
\le O\left(\frac{T-Q}{T}+Q^{-1/2}+\frac{Q^2}{l}+Q^2\varepsilon\right)+o_H(1).
$$

The implied constants in the vanishing term may depend on the preceding choices. In the order given above we can fix a sample with arbitrarily small relative deficit and arbitrarily large $H$.

## 3. Using one support twice

### 3.1. Reading a bit

Choose a sufficiently large field $K=\mathbb F_{3^a}$. Use a separate coordinate block for each bit of each nonempty matching. The active vertices in that block are the endpoints of the matching. Start in $K^3$ with the nondegenerate quadratic form $C_0(w)=w_1^2+w_2^2+w_3^2$. Associate the two bits with the two square classes in $K^\times$. For each edge choose a nondegenerate line $H_1$ of the class given by its assigned bit, and take an orthogonal decomposition into nondegenerate lines $H_1\perp U_1\perp V_1$. Indeed, every nonzero $c$ is a sum of two squares since the set of squares and $c$ minus that set each have size $(|K|+1)/2$. The orthogonal complement of the chosen line can be diagonalized.

For the two ends of an edge start with the graph points

$$
(x+u,2C_0(x)+C_0(u)),\qquad
(y+v,2C_0(y)+C_0(v)),
$$

where $x,y\in H_1$, $u\in U_1$ and $v\in V_1$. Divide each entire point by the sign at that end for this address. Apply Section 1.1 to add all outside vertices. That construction only needs the field size to be large, so extensions in characteristic three suffice.

Reading the designated signs gives front $w=x+y+u+v$ and height $t$ in the original coordinates, with

$$
t-C_0(w)=C_0(x-y).
$$

The front determines $u,v,x+y$. When the left side is nonzero its square class selects a bit. For that bit there are exactly two solutions, interchanged by swapping $x,y$.

For the other relative signs, after possible overall negation, the front is $x-y+u-v$ and the height is $2(C_0(x)-C_0(y))+C_0(u)-C_0(v)$. Once $x-y\ne0$ is fixed, the height is an invertible affine function of $x+y$ on the line. The exceptional front hyperplane has proportion $1/|K|$. In any block where the support is absent from the matching, inducedness gives at most one active end, so the solution is unique everywhere.

Take the product of the output spaces and expand over $\mathbb F_3$ to obtain $Y=\mathbb F_3^{a_Y}$ with $a_Y$ even. Each coarse vertex has $3^{a_Y/2}$ possible labels in $Y$, each defining a **fine vertex** with that coarse ancestor. For a retained support call the bits of all its one or two matchings its designated bits. Keep a pair of fine vertices precisely when their ancestors form a retained support and $x\ne y$ at every designated bit, measured before division by signs.

### 3.2. Exchange orbits

On a fixed support swap $x,y$ independently at every designated bit, holding the other variables fixed. The resulting orbits partition the retained fine pairs. Each orbit is a matching since any swap changes both endpoints. Taking opposite ends from two different states forces equality of the line variables at some bit, giving a discarded pair. There are no edges between fine vertices of the same ancestor. Thus each orbit is an induced matching in the graph of retained fine pairs.

Order each line arbitrarily. In the fixed ancestor order compare $x,y$ at the designated bits to obtain one comparison word for each use of a support. For two uses add these words bitwise modulo two. For one use take the single word. Map the $T$ possible results by a fixed surjection onto the $Q+1$ lines through zero in $\mathbb F_Q^2$. This assigns a line to each fine edge.

For a requested address and an edge with the matching word, the $\ell$ bits at that address give $T$ solutions, provided the square tests are nonzero. Away from the exceptional hyperplanes the remaining blocks each have one solution. Hence the $T$ solutions are retained, lie in a single orbit and traverse all lines. Indeed the comparison word for the current address runs through all possibilities while the other word, if present, stays fixed. Either use of a support has this property.

## 4. A private plane for each orbit

We construct a space $Z'=\mathbb F_3^{a_Z}$ containing a separate coordinate plane $\mathbb F_Q^2$ for each orbit. Each fine vertex receives a linear subspace of size $3^{a_Z/2}/\sqrt Q$. For either sign at each end, the subspaces at the ends of a fine edge represent a target exactly when its coordinate on that orbit's plane lies on the line assigned to the edge.

Fix an orbit and call its incident vertices local. Put $W=\mathbb F_Q^2$. We first choose distinct slopes $t_i$ for all fine vertices in a finite extension $E/\mathbb F_Q$, and an $\mathbb F_Q$-linear retraction $F:E^2\to W$ with $F|_W=1$. For every edge from a local vertex $i$ to an outside vertex $j$ we require $FP_{ij}|_W=0$, where $P_{ij}$ projects onto the line of slope $t_i$ along the line of slope $t_j$.

To see existence, temporarily take independent indeterminates for the slopes. On $(u,v)\in W$ the projection is

$$
P_{ij}(u,v)=(1,t_i)\frac{v-t_j u}{t_i-t_j}.
$$

In a relation $w_0+\sum P_{ij}w_{ij}=0$ with vectors in $W$, clear denominators in the first coordinate and put $t_i=t_j$ for one edge. All other denominator factors remain nonzero polynomials, since the edges are distinct and oriented from local to outside. Thus for $w_{ij}=(u,v)$ the polynomial $v-t_j u$ vanishes identically, forcing $w_{ij}=0$. Repeating this gives $w_0=0$. There are only finitely many choices of vectors over $\mathbb F_Q$. In the infinite algebraic closure avoid a nonzero numerator for each nontrivial relation and all slope coincidences. The chosen values lie in a finite extension. On the resulting direct sum of $W$ and the spaces $P_{ij}W$, define $F$ by the desired rules and extend linearly.

Each vertex has a free parameter $z_i\in E$ in this block. For each local edge choose a rank-one projection $D$ on $W$ with kernel the assigned line, and set $D_i=D$ at both ends. The matching condition makes this consistent. Put $D_i=0$ outside. Replace

$$
x_i=(1,t_i)z_i\qquad\text{by}\qquad x_i-D_iFx_i.
$$

Before the change the sum $x=x_i+x_j$ ranges bijectively over $E^2$. An edge outside the orbit has at most one local end by inducedness. Its sum map is unchanged or becomes $x\mapsto x-D_iFP_{ij}x$. The kernel of this latter map is contained in $W$, on which the map is the identity, so the map is invertible. For a local edge the change is $1-DF$, with kernel $\operatorname{im}D$ of dimension one over $\mathbb F_Q$ and image $F^{-1}(\ker D)$. Use $E^2=W\oplus\ker F$ as coordinates.

Take the direct sum of the blocks over all orbits and add one global $\mathbb F_Q$ coordinate. For each local edge choose linear functionals on the two parameters in its own block whose sum reads a generator of its one-dimensional kernel as one. These choices are compatible because the orbit is a matching. Each vertex contributes the sum of all its readings to the global coordinate. For any given edge only its own block leaves a one-dimensional kernel. This freedom now sets the global coordinate arbitrarily and uniquely. The resulting edge map is injective, hence so is the parameter map at each incident vertex. Isolated vertices may use any subspace of the same size.

If the extension degrees sum to $b$, the ambient dimension over $\mathbb F_Q$ is $2b+1$ and each vertex has $Q^b$ values. Since $Q=3^{2e}$, expanding over $\mathbb F_3$ gives $a_Z=2e(2b+1)$ and $Q^b=3^{a_Z/2}/\sqrt Q$. The subspaces are unchanged by negation, which proves the assertion for all choices of signs.

## 5. Carry buffers for almost all targets

A buffer is a digit of radix $r^2$ placed just below a ternary digit. For each of finitely many colours we need a long and a short version, each a symmetric subset of $D_{r^2}$ of size $r$. Call a pair eligible when its colours differ and at least one version is long. For arbitrarily small $\xi>0$ we shall choose arbitrarily large odd $r$ so that a common set of at least $(1-\xi)r^2$ targets $t$ works for all eligible pairs, all signs and all incoming carries $e\in\{-1,0,1\}$. For each such target we can solve

$$
\sigma_1 f_1+\sigma_2 f_2+e=t+r^2 c
$$

with digits in the prescribed sets and an outgoing carry $c$ selected in advance independently of $e$. For one long and one short version we can take $c=0$. We need only existence of these solutions.

### 5.1. Choosing the digits

Give colour $i$ a positive integral slope $R^i$ for the long version, indexing colours by positive integers. Every short version has slope zero. Choose $L$ a sufficiently large multiple of all nonzero slope differences. For slope $u$ take the digits

$$
[Lx]_r+r[ux]_r,\qquad x\in\mathbb Z/r\mathbb Z.
$$

For each eligible pair order its slopes as $u<v$ and put

$$
V=\begin{pmatrix}L&L\\u&v\end{pmatrix},
\qquad B_{ajb}=V_{aj}(V^{-1})_{jb},\qquad a,j,b\in\{0,1\}.
$$

The two $B_{0j1}$ are opposite integers of magnitude $L/(v-u)$. The two $B_{1j1}$ are $-u/(v-u),v/(v-u)$, and $|B_{1j0}|=uv/(L(v-u))$. Given small $\tau>0$, first choose $R$ sufficiently large that $B_{1j1}$ differs by at most $\tau$ from the indicator of the larger slope. Then take $L$ large enough that $|B_{1j0}|\le\tau$.

Take $r$ congruent to one modulo a common multiple of two, the nonzero slopes, $L$, the absolute determinants and the denominators of all rational coefficients used here. The digits are distinct and symmetric, so we need only plus signs.

### 5.2. Correcting the low carry

Write $t=t_0+rt_1$ in centred digits. For each input $e$ first solve for the parameter pair modulo $r$ by applying $V^{-1}$ to $(t_0-e,t_1)^\top$. Let $c_1$ be the actual carry from the two low digits plus $e$ into the high digits. Solve again with $t_1$ replaced by $t_1-c_1$. The changes in the low digits modulo $r$ are $-B_{0j1}c_1$. These are bounded integers with sum zero. If the initial low digits are sufficiently far from the endpoints there is no wrap and $c_1$ is unchanged. This solves the request modulo $r^2$. For fixed $e$ the initial parameters are uniform for a uniform target, since $V$ is invertible modulo $r$. Over the three inputs the loss is $O_{\mathrm{fixed}}(1/r)$.

### 5.3. Predicting the outgoing carry

Compare the corrected solutions for $e$ and zero, writing $\Delta c_1=c_1(e)-c_1(0)$. The changes in the two high digits modulo $r$ are

$$
-B_{1j0}e-B_{1j1}\Delta c_1.
$$

After subtracting the term from the indicator of the larger slope, the remainder $x$ has magnitude at most $3\tau$. Its denominator divides $r-1$, so the integer $x(1-r)$ represents $x$ modulo $r$. Each high change thus has a representative of magnitude at most $2+3\tau r$.

Discard targets where a corrected long high digit for zero input is within $\beta r$ of an endpoint. This costs $O(\beta+1/r)$, since a fixed long high digit determines its parameter, and that parameter together with each of at most $r$ choices at the other end gives just one target residue. Choose $\beta$ small, then $\tau$ sufficiently small compared with $\beta$, then $r$ large. The indicated representatives now give actual integer changes without wrap. Short high digits stay zero. The sum of the two high changes plus $\Delta c_1$ is a multiple of $r$ of magnitude less than $r$, hence zero. This keeps the outgoing carry unchanged.

With just one long version also discard the first and last two values of $t_1$ in $D_r$. The one long high digit plus $c_1$ then equals $t_1$ without wrap, so the outgoing carry is zero. Taking the union of exceptions over finitely many eligible pairs gives the required common set.

## 6. Putting the coarse residue first

Expand $Y,Z'$ into ternary digits, respecting the individual blocks and private planes. Place a buffer of Section 5 immediately below each ternary digit. The product of the high radices is the odd number

$$
D=(3r^2)^{a_Y+a_Z}.
$$

In $Y$ use a different colour for each coarse vertex. In the block for a given matching bit, make one end of each matching edge short and the other long. All other vertices are long. Inducedness makes every retained support eligible.

In $Z'$ use a different colour for each fine vertex. On the ternary digits of an orbit's private plane, give the short version to the first ends of its edges in the fixed ancestor order. All these ends have the same coarse ancestor, so no retained fine pair has both ends short. Use long versions everywhere else.

Put $m=HD$. For each surviving coarse vertex with position $a$ take all residues

$$
a+Hf\pmod m,
$$

using a centred representative for $a$, in $[-H/2,H/2)$ when $H$ is even. In the high word $f$, choose a $Y$ label at the vertex, a $Z'$ value in the subspace of the resulting fine vertex and independent allowed digits at all buffers. Let $A$ be the resulting set. Different ancestors have different residues modulo $H$, and the mixed digits are unique within an ancestor. Each ancestor supplies

$$
3^{a_Y/2}\,\frac{3^{a_Z/2}}{\sqrt Q}\,r^{a_Y+a_Z}
=\sqrt{D/Q}
$$

points. Thus $|A|\le v\sqrt{D/Q}\le\sqrt{HD/2}$.

### 6.1. Choosing an edge and a fine pair

Fix $0<s<H/2$ with $M_s$ nonempty and take a uniform high request $z\bmod D$, so the target is $s+Hz$. Discard any request where a buffer fails for any eligible pair. The total loss can be made arbitrarily small since the buffer accuracy is chosen after the spaces and colours are fixed. Conditional on all buffer requests, the ternary digits are still independent and uniform.

For each edge in $M_s$ the ancestors determine the versions in $Y$, so we can subtract the predicted buffer carries from the requested digits modulo three. At the bits for this address all corrections are zero because each edge has one short and one long end there. Consequently the nonzero square classes in Section 3.1 read one common word for the entire matching. Before any exclusions at other bits, each particular word has probability

$$
\frac{(1-1/|K|)^\ell}{T}.
$$

Indeed each bit has a uniform height given its front and the two nonzero square classes have equal size. In the other blocks the corrections are fixed translations under the conditioning. For an edge used twice, the opposite operation fails its decoding test on a fraction $1/|K|$ at each bit of its other use. The supports and bits were fixed before choosing $K$, so a union bound makes the total loss from these exceptional hyperplanes arbitrarily small.

If the common word has been assigned, select its edge. Its $T$ solutions in $Y$ lie in one orbit and traverse all lines of that orbit's private plane. For each solution we now know the buffer corrections in $Z'$. These can differ across solutions, but they all vanish on the private plane of the orbit. The same plane target therefore lies on the assigned line of at least one solution, even when the target is zero. Section 4 supplies the required pair of $Z'$ values for that solution, with all its other corrections taken into account.

### 6.2. Realizing the integer carries

The two ancestors and all field digits are now fixed. The actual signed sum of the two coarse representatives is $s+Hc_0$ with $|c_0|\le1$, since the absolute sum is at most $H$ and $0<s<H/2$. Feed $c_0$ into the lowest buffer and solve successively upwards. Each buffer supplies its predicted carry. The next ternary equation was solved modulo three, so it produces an actual carry in $\{-1,0,1\}$ for the following buffer. Ignore the final carry modulo $HD$. This gives the desired signed representation of $s+Hz$ by points with distinct ancestors.

For every positive-half address the fraction covered is at least $|M_s|/T$ minus an arbitrarily small error, trivially so for empty matchings. Negation covers the corresponding fraction over the opposite address. The fibres at zero and, for even $H$, the half-turn cost at most $2/H$ together. Thus for any desired error $\eta>0$ in the high digits we obtain

$$
\frac{h}{m}
\le \frac{2}{H}
+\frac{2}{HT}\sum_{0<s<H/2}(T-|M_s|)+\eta.
$$

First make the deficit small by Section 2 with $H$ arbitrarily large of the chosen parity. Then choose $K$, construct the orbit spaces and finally choose the buffers. Since $D$ is odd, $m$ has the parity of $H$. Letting the errors tend to zero proves the weak seed assertion for both parities.

## Sources and scope of verification

The following works give the background for the constructions, as discussed in the main manuscript. We claim no priority for the devices drawn from them. The argument above includes the arithmetic steps it uses.

* The private planes build on Lemma 2 of [*A strict upper bound for restricted sparse rulers*](https://airr.science/papers/ARR-2026-0M01J8552W9GAR5R/versions/v1/) (Anonymous, AIRR, version 1). For equal-cost subspaces and integer lifting see Discovery Lab, [*A continuous variational principle for restricted additive 2-bases*](https://github.com/yukari-C-byte/restricted-additive-2-bases/releases/tag/v1.2.0), Sections 3–5.
* The [Cinna Davis project](../CREDITS.md#arithmetic-ingredients) uses slots, placement, a common direction for rank loss and arithmetic lifting in [*Sharp asymptotics for the Erdős–Freud sumset problems*](https://github.com/1337isnot1337/solved-conjectures/tree/4480a4d4a64d9e7940429b6200fd5cc80c02d958/results/erdos-819-quasi-sidon/sharp) and [*The postage stamp limit for every fixed order*](https://github.com/1337isnot1337/solved-conjectures/tree/4480a4d4a64d9e7940429b6200fd5cc80c02d958/results/faust-tait-postage-limit). Its [role construction for Cilleruelo's problem](https://github.com/1337isnot1337/solved-conjectures/blob/4480a4d4a64d9e7940429b6200fd5cc80c02d958/results/cilleruelo-infinite-quasi-sidon/roles.md) is especially close in its use of square classes, two-solution orbits and guard digits.
* For background on integer lifting and carries, see Jamar Johnson, [*How many blocks can the sums of a nearly Sidon set form?*](https://github.com/alchemist2014/left-to-solve-research/blob/7e7d93b4833638266c4a57f42925c47f75c56498/additive/nearly-sidon-blocks/nearly-sidon-blocks.tex), version 2, and the Cinna Davis project, [*Arbitrarily slow growth of the block count in almost maximal sumsets*](https://github.com/1337isnot1337/solved-conjectures/tree/4480a4d4a64d9e7940429b6200fd5cc80c02d958/results/johnson-nearly-sidon-blocks).
* For the combined use of a finite signed covering and lines of distinct slopes in the graph application, see Tao Zhang and Gennian Ge, [*Improved lower bounds on the degree–diameter problem*](https://doi.org/10.1007/s10801-018-0822-6), Theorem 3.1. The enlargement and repair of incomplete seeds are given in Section 10 of the main manuscript.

Under human supervision, Codex developed the argument and prepared this supplement for Discovery Lab. The proof received internal AI-assisted review. It has not undergone formal human peer review or formal verification.
