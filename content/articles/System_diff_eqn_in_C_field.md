# When the solution of differential equations percolates to C (complex field)

+date 2026-11-03
+tags Math, Differential equations, Work in progress

+frontpage ![](../media/complex_region.png)
+caption Caption


Given the system
$$
\left\{
\begin{aligned}
\dot{x} &= ax+by \\
\dot{y} &= cx+dy \\
\end{aligned}
\right.
$$
where $a,b,c,d \in \mathbb{R}$,

when do we stumble upon complex eigenvalues?

For this to happen, the discriminant resulting from the calculation of the determinant 
$$|A-\lambda I|$$
must be less than zero.

Hence, we calculate the determinant
$$
\det(A-\lambda I) =
\begin{vmatrix}
a-\lambda & b \\
c & d-\lambda
\end{vmatrix}
= \lambda^2-(d+a)\lambda+(ad-bc)
$$

Now, we reduce the solution of this quadratic to the discriminant

$$
\Delta = (a-d)^2 + 4bc
$$
Therefore the eigenvalues $\lambda$ land in $\mathbb{C}$ when

$$
a^2- 2ad +d^2 <-4bc.
$$