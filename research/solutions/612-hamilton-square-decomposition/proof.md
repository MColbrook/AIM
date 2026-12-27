# A ninefold construction for squares of Hamilton cycles

Partial result for [AIM 612](../../../problems/612-hamilton-square-decomposition.md).

**Theorem.** Let $`p\ge 13`$ be a prime with $`4\mid\mathrm{ord}_p(2)`$. For every integer $`k\ge 1`$, the edges of $`K_n`$ with $`n=9^k p`$ can be partitioned into $`(n-1)/4`$ squares of Hamilton cycles. In particular, one can fix $`p=13`$ and obtain infinitely many composite orders.

The starting prime construction is that of Parczyk, Rathke and Szabó, [The Maximum Diameter of 2-Dimensional Simplicial Complexes](https://doi.org/10.1007/s00454-026-00844-8), Theorem 1.3. Their [Section 4 and Appendix C](https://arxiv.org/pdf/2511.10144) give Conjecture 4.1, several small composite examples and a construction at 105. The proposed extension here is the repeatable multiplication by nine. It addresses a subfamily of the conjecture. The question for general admissible orders remains open.

## 1. What has to survive a lift

Regard each underlying Hamilton cycle as a cyclic permutation $`C`$. Write $`C^{[d]}`$ for the cycle obtained by taking every $`d`$th step when $`d`$ is coprime to the order. Write $`C^2`$ for the undirected graph of distances one and two. A **pair** will mean two underlying cycles $`C,C^{[4]}`$ in the decomposition, after choosing orientations. Disjoint pairs use four different factors.

We use the following rule for $`b\ge13`$, $`b\equiv1\pmod4`$.

* Given two disjoint pairs in a decomposition at $`b`$, there is a decomposition at $`9b`$ with two disjoint pairs.
* At $`b=13`$ the three cycles with steps $`1,4,16`$ modulo 13 also give two disjoint pairs at $`117`$.

To see why this suffices, on the nonzero differences modulo $`p`$ identified up to sign, doubling has orbits of length $`L=\mathrm{ord}_p(2)/2`$. Indeed, halfway around the multiplicative orbit of 2 one reaches $`-1`$. Thus $`L`$ is even, and $`L=2`$ would imply $`p\mid 4\pm1`$. In each orbit take alternating differences as steps of Hamilton cycles. Each nonzero step generates a Hamilton cycle since $`p`$ is prime. Its square uses all edges of the chosen difference and its double, so these squares partition all edges. In each orbit, list the chosen steps in order and pair the first two, then the next two, and so on, leaving an unpaired step if necessary. Within each pair orient the second step as four times the first. This does not require a consistent orientation around a whole orbit. Each orbit supplies $`\lfloor L/4\rfloor`$ disjoint pairs. For $`p\ge17`$ there are at least two pairs, since either there are two or more orbits or the sole orbit has length at least eight. For $`13`$ the indicated three steps cover all six differences up to sign. Since $`4\mid\mathrm{ord}_p(2)`$ implies $`p\equiv1\pmod4`$ and multiplication by nine preserves this congruence, induction gives the theorem.

Replace each vertex by a column of nine vertices with rows in $`\mathbb Z_9`$. For each base square take the complete bipartite graphs between columns adjacent in that square. These edge sets partition the edges between distinct columns. Use one pair to cover its two edge sets **and all edges inside columns** (Sections 3 and 4). Every other square can be lifted on its own (Section 2). We coordinate the lifts of a second pair to retain two pairs. Section 5 supplies the special start for 13.

## 2. Ordinary lifts and preservation of a pair

Number columns in the order of a base cycle, using indices in $`\mathbb Z_b`$. For a list $`s=(s_j)`$ in $`\mathbb Z_9`$ follow the successor
$`(j,y)\mapsto(j+1,y+s_j)`$.
This gives a single Hamilton cycle precisely when the total shift $`\sum_j s_j`$ is nonzero modulo 3. In fact, after one tour of the columns the row advances by that sum, which must generate $`\mathbb Z_9`$. The square uses shifts $`s_j`$ from column $`j`$ to $`j+1`$ and $`s_j+s_{j+1}`$ from $`j`$ to $`j+2`$.

Use a permutation $`M_j`$ of the nine rows at each position, with lift $`t`$ taking $`s_j=M_j(t)`$. We need each pointwise sum $`M_j+M_{j+1}`$ to be a permutation modulo 9, and each lift to have a generating total. Write $`I(t)=t`$. Arrays start at index zero. Subscripts on shifts and permutations are cyclic modulo the number of columns unless indicated otherwise.

* If $`3\mid b`$, take $`M_0=I+1`$ and all others $`I`$. Totals are $`bt+1`$.
* Otherwise put $`r=b\bmod 3`$ in $`\{1,2\}`$. Start with all $`I`$. For $`0\le i<r`$ set $`M_{4i}=A`$ and $`M_{4i+2}=B`$, where

```text
  A = 0 1 2 4 6 3 8 5 7
  B = 1 2 4 6 0 3 5 7 8
```

The exceptional positions are isolated. For the second case, both $`I+A`$ and $`I+B`$ are permutations modulo 9, as is $`2I`$. The corresponding totals modulo 3 are $`r(A+B-I)`$, where $`A+B-I`$ reduces to $`(1,2,1,1,2,1,1,2,1)`$. Thus each of the nine shifts occurs exactly once at each column pair of the base square.

In both cases $`M_j(1)-M_j(0)=1`$. If a second pair $`H,H^{[4]}`$ is available, use $`M`$ on $`H`$ and the following array on $`H^{[4]}`$, with both cycles starting at the same column. Set $`u_j=M_j(0)`$ and use

```math
N_i(t)=4(M_i(t)-u_i)+\sum_{\ell=0}^{3}u_{4i+\ell}\pmod9.
```

Scaling by 4 and translating each permutation preserves both permutation tests. The total for lift $`t`$ is four times the old total modulo 9, since $`4i`$ runs through all indices and hence the double sum of the offsets counts each $`u_j`$ four times. For $`t=0,1`$, we have $`M_j(t)=u_j+t`$, so $`N_i(t)`$ is exactly the sum of the four consecutive shifts starting at column $`4i`$ of $`H`$. The two lifted cycles with these indices on $`H^{[4]}`$ are the fourth-step cycles of the corresponding lifts on $`H`$. They give the two required disjoint pairs.

## 3. Including the edges inside columns

Index columns in the order of the first cycle of the reserved pair. The second cycle advances by 4. Thus the allowed positive column distances are $`1,2,4,8`$ together with distance zero. The four nonzero distances are distinct up to sign since the sum of any two different ones is at most 12 and $`b`$ is odd and at least 13. For distance $`d>0`$ orient from $`j`$ to $`j+d`$ and record the ending row minus the starting row. At distance zero identify row differences up to sign.

Use template U if $`3\nmid b`$ and template D if $`3\mid b`$. The lists $`v`$ and $`z`$ give column increments and rows, respectively.

```text
U   v = 8 0 0 1 1 -2 -2  4 -8
    z = 0 1 8 2 5  4  3  7  6
D   v = 8 0 0 1 1 -2  2 -4 -4
    z = 0 1 8 5 2  7  3  6  4
```

Start in column zero. At time $`i`$ use row $`z_{i\bmod9}`$, then advance the column by $`v_{i\bmod9}`$. Repeat the nine positions $`b`$ times. The column advance per block is 2 in each template. Each position therefore visits every column, and the nine rows are distinct. This proves Hamiltonicity. Add each constant $`t\in\mathbb Z_9`$ to all rows to obtain nine cycles.

Here is the complete list of shifts used by their squares. Each digit denotes one shift modulo 9. For each $`i`$ modulo 9 the two entries to record are

```math
(v_i,z_{i+1}-z_i),\qquad
(v_i+v_{i+1},z_{i+2}-z_i).
```

Negate both components if the first is negative. For column difference zero use the representative in $`\{1,2,3,4\}`$ of the row difference up to sign.

```text
Column distance       0       1       2       4       8
U used              1234    2368    1235     678     168
U remaining            -   01457   04678  012345  023457
D used              1234    3568    2348     246     168
D remaining            -   01247   01567  013578  023457
```

Each of the 18 entries in a template accounts for every edge of its indicated type exactly once. The block number ranges over the starting columns and the nine translations range over the starting rows. This also holds after edge reversal. With no repeated type in a used row, the nine squares are disjoint and the internal edges are exhausted.

## 4. The eleven remaining cycles

For each $`d=1,4`$, index a tour of the columns by $`j`$, starting at zero and visiting column $`dj`$ at step $`j`$. Use the rule of Section 2 on this tour. We need to realize the remaining shifts in the columns headed $`d`$ and $`2d`$ of the preceding table.

For a cyclic list $`a`$ of length $`m`$, choose a closed walk $`h`$ of length $`b`$ on the indices modulo $`m`$, recording the starting index of each step. Consecutive indices, including the wraparound, differ by $`+1`$ or $`-1`$. Form $`m`$ lifts indexed by $`t=0,\ldots,m-1`$ with

```math
s_j(t)=a_{(t+h_j)\bmod m}.
```

At each $`j`$ the first shifts range over $`a`$ and the second shifts over the cyclic adjacent sums of $`a`$, in either direction. Use the following lists. The last column gives the adjacent sums in cyclic order modulo 9.

```text
Template    d     a       Adjacent sums
   U        1   04517        40687
   U        4   03254        35704
   U        4   1            2
   D        1   01427        15607
   D        4   057          537
   D        4   138          420
```

For the singleton use shift 1 throughout. Its total $`b`$ is a unit modulo 9 in U. The lists and sums give exactly the remaining sets without repetition.

For completeness, the next table gives the walks and the ordinary integer sums of the shifts in each lift before extending the walks. Digits of $`h`$ are indices. The integer sums use the displayed representatives of the entries of $`a`$.

```text
b mod 6    a            h                 Totals
   5      04517    01234040404        38 29 44 35 41
   5      03254    01234040404        26 23 29 35 41
   1      04517    0123232343404      44 44 44 40 49
   1      03254    0432123212104      35 40 41 32 34
   3      01427    012123234343404    50 44 37 38 41
   3      057      010121212010101    56 74 50
   3      138      010121212010101    50 74 56
```

Append copies of the six digits 010101 until the walk has length $`b`$. The listed lengths are 11, 13 and 15, respectively, so this works for every allowed $`b`$. Each listed walk returns to index zero on its closing step. Each extension makes three trips from zero to one and back, adding $`3(a_t+a_{t+1})`$ to the total for lift $`t`$, with subscripts cyclic. Every listed total is nonzero modulo 3. All eleven lifts are therefore Hamilton cycles.

Together Sections 3 and 4 yield twenty squares. The other base squares each supply nine, for a total of
$`20+9((b-1)/4-2)=(9b-1)/4`$.
The edge partitions above establish the rule whenever two disjoint pairs are available.

## 5. The start at 13

Use Sections 3 and 4 with $`b=13`$ for steps 1 and 4. For the remaining step 16 modulo 13 we specify an ordinary lift that preserves two pairs.

In the list 03254 for step 4 take lifts $`t=1,2`$ with the displayed walk 0432123212104. Call their shift lists $`x,y`$. Their fourth-step cycles advance by 16 in the columns. Starting at column zero, their shifts at position $`i`$ are $`\sum_{\ell=0}^3 x_{4i+\ell}`$ and $`\sum_{\ell=0}^3 y_{4i+\ell}`$, respectively, with indices modulo 13. Reducing modulo 9 gives

```text
u = 3 7 3 7 7 5 6 7 7 8 2 7 1
w = 0 4 7 8 4 0 1 4 4 3 3 4 5
```

For the nine lifts of step 16, use the shifts $`u_i+T_i(t)`$ modulo 9. Here $`I`$ is the identity and the other permutations and their order are

```text
P = 0 1 2 5 3 7 4 8 6
Q = 0 2 8 3 4 6 1 7 5
R = 0 5 1 2 7 3 4 6 8
T = I I P Q I P P I I P Q I R
```

For adjacent sums, the mixed pairs are $`I+P,I+Q,I+R,P+Q`$. They give, respectively, 024873165, 031682754, 063528147 and 031874562 modulo 9. Each is a permutation. Equal consecutive permutations also work since 2 is invertible. Translation by the entries of $`u`$ preserves these properties. Summing the nine columns of shifts over the thirteen positions, with each shift represented in $`\{0,\ldots,8\}`$, gives $`(70,71,35,35,49,53,47,56,52)`$. Thus all nine cycles are Hamiltonian.

Every $`T_i`$ fixes 0 and $`T_i(6)=w_i-u_i`$ modulo 9. Lifts 0 and 6 therefore supply exactly the two desired fourth-step cycles, completing the second part of the rule and the proof.

## Direct checks

The accompanying [verifier](verify.py) uses only the Python standard library. From the repository root, run

```sh
python3 research/solutions/612-hamilton-square-decomposition/verify.py
```

It checks the shift tables, the seven initial walks, and the extension rule. I expanded the cyclic vertex orders at $`117,153,261,333`$ and at $`1053=9\cdot117`$. At each order I checked that each cycle visits every vertex once, that both designated fourth-step relations hold, and that all unordered pairs at cyclic distances one and two occur exactly once across the family. At 1053 this gives 263 squares and 553878 distinct edges. These checks supplement the construction above.
