# Correspondence with AIM problem 271

The frozen source is [A diameter bound for diffusion to uniform equilibrium](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/271-transitive-mixing-diameter.md) at revision `b2ec0fac559f532fc0ed04fce81deea0ce07c68b`. It asks for an absolute upper bound on the worst-start total variation mixing time at threshold $`1/4`$ of the lazy simple walk, uniform over the specified class of graphs. Theorem 1 of the [paper](paper/slow-mixing.pdf) is a counterexample to that universal statement.

| Requirement in the problem | Verification in the paper |
| --- | --- |
| Connected finite vertex-transitive simple graph with at least two vertices | Section 2 constructs $`G_r`$ for every integer $`r\ge1`$. It has $`6^r`$ vertices, with a clique on each first-word class and one undirected reversal edge at each vertex. Independent coordinate permutations act transitively. The bridge word gives a connecting walk. |
| Degree $`d`$ and shortest-path diameter $`D`$ of the same graph | Section 2 counts $`d_r=2^r`$ and proves $`D_r\le5`$ without weighting any edge. |
| The exact kernel $`P=I/2+A_G/(2d)`$ in discrete time | Section 3 checks that the refresh, swap and hold representation assigns probability $`1/(2d)`$ to each neighbor and probability $`1/2`$ to staying at the current vertex. |
| Uniform equilibrium on vertices and worst-start total variation threshold $`1/4`$ | Section 1 gives the definitions. Section 2 identifies the first-word marginal under the uniform law. Equation (2) compares the true chain from a specified vertex with the uniform law using a single event on graph vertices. The time bound follows from total variation contraction. |
| One constant for all admissible graphs | Section 4 proves that $`t_{\mathrm{mix}}(G_r)/(d_rD_r^2)\to+\infty`$. Thus every proposed universal constant fails. |

The argument is analytic and self-contained. The citations identify the book question, the graph construction and related estimates under growth hypotheses.
