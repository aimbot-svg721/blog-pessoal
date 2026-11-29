+++
title = "IMO 2014, Problem 3: a hidden tangency in coordinates"
slug = "imo-2014-problem-3"
type = "posts"
date = "2026-11-28T17:00:00-03:00"
draft = false
translationKey = "imo-2014-problema-3"
description = "A coordinate solution to IMO 2014 Problem 3, using determinants, algebraic identities, and a circle that reveals the tangency."
categories = ["geometry"]
tags = ["IMO"]

[[references]]
key = "imo-2014"
author = "International Mathematical Olympiad"
title = "IMO 2014 — Problems"
year = "2014"
publisher = "IMO Official Website"
url = "https://www.imo-official.org/problems/2014/"

[[references]]
key = "aops-discussion"
author = "AoPS Community"
title = "Discussion of solutions to IMO 2014 Problem 3"
year = "2014"
publisher = "Art of Problem Solving"
url = "https://artofproblemsolving.com/community/c6h596927p3542092"

[[references]]
key = "eulersolve"
author = "EulerSolve"
title = "IMO 2014 — Problem 3: solution"
year = "2026"
publisher = "EulerSolve"
url = "https://eulersolve.org/imo/2014/3/"

[[references]]
key = "otis-excerpts"
author = "Evan Chen"
title = "The OTIS Excerpts"
year = "2026"
publisher = "web.evanchen.cc"
url = "https://web.evanchen.cc/textbooks/OTIS-Excerpts.pdf"

+++

IMO 2014 Problem 3 is one of those statements in which the conclusion seems far removed from the hypotheses. We are given a convex quadrilateral, two conditions involving differences of angles, and two points on its sides. What we must prove, in the end, is a tangency.

The idea of this solution is to choose coordinates that respect the configuration from the start. The angle conditions become two quadratic equations; a simple combination of them gives the identity we need.

## The problem

Let $ABCD$ be a convex quadrilateral satisfying
$$
\angle ABC=\angle CDA=90^\circ.
$$
Let $H$ be the foot of the perpendicular from $A$ to the line $BD$. Choose $S\in AB$ and $T\in AD$ so that $H$ lies inside triangle $SCT$ and
$$
\angle CHS-\angle CSB=90^\circ,
\qquad
\angle THC-\angle DTC=90^\circ.
$$
Prove that the line $BD$ is tangent to the circumcircle of triangle $TSH$.

This is IMO 2014/3; the official page collects the problems from that edition {{< cite "imo-2014" >}}. I have also listed the [AoPS community discussion](https://artofproblemsolving.com/community/c6h596927p3542092) among the references {{< cite "aops-discussion" >}}, since comparing approaches is a valuable part of studying an olympiad problem.

## 1. Choosing coordinates

Since $H$ lies inside $SCT$, and this triangle is contained in the quadrilateral, $H$ lies inside $ABCD$. In particular, $H$ is between $B$ and $D$.

By a similarity, we may take $AH=1$ and choose our axes so that $BD$ is horizontal. Write
$$
H=(0,0),\qquad A=(0,1),\qquad
B=(-b,0),\qquad D=(d,0),
$$
where $b,d>0$.

The two perpendicularities in the statement determine $C$. Indeed, the lines $BC$ and $DC$ have equations
$$
y=-b(x+b),\qquad y=d(x-d),
$$
respectively. Their intersection is
$$
C=(d-b,-bd).
$$

We now parametrize $S$ and $T$ along their sides:
$$
S=(-bu,1-u),\qquad T=(dv,1-v),
$$
where $0\leq u,v<1$. The endpoints $S=B$ and $T=D$ are impossible because they would make angles in the statement undefined. Either $S=A$ or $T=A$ is allowed, but not both: otherwise triangle $SCT$ would be degenerate.

## 2. Translating the angle conditions

To keep the calculations compact, we use the oriented determinant.

{{< definition id="determinante-orientado" title="Determinant of two plane vectors" >}}
For $X=(x_1,y_1)$ and $Y=(x_2,y_2)$, define
$$
[X,Y]=x_1y_2-y_1x_2.
$$
We also write $X\cdot Y=x_1x_2+y_1y_2$ for the dot product.
{{< /definition >}}

The determinant records orientation and the oriented area of the parallelogram spanned by the vectors. In particular, when the angle between $X$ and $Y$ is in the appropriate range, the ratio
$$
\frac{X\cdot Y}{[X,Y]}
$$
is the cotangent of that angle. The fact that $H$ lies strictly inside $SCT$ guarantees the signs needed in the ratios below. We will use this notation in the proof of the {{< mathref id="determinante-orientado" >}}.

Set
$$
L=b^2+d^2+b^2d^2.
$$

{{< lemma id="relacoes-uv" title="The two parameter equations" >}}
The angle conditions in the problem imply
$$
b^2u^2-Lu+d^2=0, \tag{1}
$$
and
$$
d^2v^2-Lv+b^2=0. \tag{2}
$$
{{< /lemma >}}

{{< proof >}}
Start with the right triangle $SBC$. Since $BC\perp AB$,
$$
\tan\angle CSB=\frac{BC}{BS}
=\frac{d\sqrt{1+b^2}}{(1-u)\sqrt{1+b^2}}
=\frac{d}{1-u}.
$$
On the other hand, the coordinates give
$$
C\cdot S=b^2u-bd,
\qquad
[S,C]=b^2du-(d-b)(1-u).
$$
Since $H$ lies inside $SCT$, we have $[S,C]>0$. The first angle condition gives
$$
\frac{C\cdot S}{[S,C]}
=\cot\angle CHS
=-\tan\angle CSB
=-\frac{d}{1-u}.
$$
Substituting the dot product and determinant and simplifying, we obtain
$$
(b^2u-d^2)(1-u)+b^2d^2u=0,
$$
which is exactly (1).

The second angle is handled in the same way. In the right triangle $TDC$,
$$
\tan\angle DTC=\frac{DC}{DT}
=\frac{b}{1-v}.
$$
The coordinates give
$$
C\cdot T=d^2v-bd,
\qquad
[C,T]=bd^2v+(d-b)(1-v).
$$
The second angle condition therefore yields
$$
\frac{C\cdot T}{[C,T]}
=-\tan\angle DTC
=-\frac{b}{1-v}.
$$
After simplification, we arrive at
$$
d^2v^2-Lv+b^2=0,
$$
which is (2).
{{< /proof >}}

## 3. The identity connecting the parameters

The equations in the {{< mathref id="relacoes-uv" >}} look almost symmetric. The key step is to combine them so that the terms involving $L$ disappear.

Multiplying (1) by $v$ and (2) by $u$, then subtracting, we obtain
$$
(uv-1)(b^2u-d^2v)=0.
$$
Since $0\leq u,v<1$, we have $uv<1$. Hence
$$
b^2u=d^2v. \tag{3}
$$

Substituting this relation into (1), we get
$$
\begin{aligned}
d^2(1-u)(1-v)
&=d^2-(b^2+d^2)u+b^2u^2\\
&=b^2d^2u.
\end{aligned}
$$
Dividing by $d^2>0$ and using (3), we conclude:

{{< proposition id="identidade-chave" title="The fundamental identity" >}}
$$
(1-u)(1-v)=b^2u=d^2v.
$$
{{< /proposition >}}

This is the step that makes the coordinate choice genuinely useful. So far, the angle hypotheses have produced equations; now they give us a direct relation between the distances from $S$ and $T$ to $H$.

## 4. Finding the circle

The {{< mathref id="identidade-chave" >}} lets us calculate the squared distances from $S$ and $T$ to the origin directly. Let us calculate the squared distances from $S$ and $T$ to the origin. By the identity above,
$$
\begin{aligned}
HS^2
&=b^2u^2+(1-u)^2\\
&=u(1-u)(1-v)+(1-u)^2\\
&=(1-u)(1-uv).
\end{aligned}
$$
Similarly,
$$
HT^2=(1-v)(1-uv).
$$

Since the vertical coordinates of $S$ and $T$ are $1-u$ and $1-v$, respectively, these two equalities can be combined into a single equation.

{{< theorem id="equacao-circunferencia" title="Equation of the circle through H, S, and T" >}}
The three points $H,S,T$ lie on the circle
$$
x^2+y^2=(1-uv)y.
$$
Its center is
$$
O=\left(0,\frac{1-uv}{2}\right).
$$
{{< /theorem >}}

{{< proof >}}
For $S$, the equality $HS^2=(1-u)(1-uv)$ means precisely that
$$
x_S^2+y_S^2=(1-uv)y_S.
$$
The same holds for $T$, since $HT^2=(1-v)(1-uv)$ and $y_T=1-v$. The origin $H=(0,0)$ also satisfies the equation.

Completing the square gives
$$
x^2+\left(y-\frac{1-uv}{2}\right)^2
=\left(\frac{1-uv}{2}\right)^2.
$$
Since $uv<1$, the radius is positive. Thus this equation represents a nondegenerate circle. Moreover, $H,S,T$ are not collinear, because $H$ lies inside $SCT$; hence this is precisely the circumcircle of $TSH$.
{{< /proof >}}

## 5. The tangency

The equation obtained in the {{< mathref id="equacao-circunferencia" >}} already determines the position of the center. We can now conclude:

{{< corollary id="tangencia-bd" title="The line BD is tangent at H" >}}
The line $BD$ is tangent to the circumcircle of triangle $TSH$ at $H$.
{{< /corollary >}}

{{< proof >}}
The center $O$ of the circle has coordinates
$$
O=\left(0,\frac{1-uv}{2}\right).
$$
Thus the radius $OH$ is vertical. Meanwhile, $BD$ is the horizontal axis, since $B=(-b,0)$, $D=(d,0)$, and $H=(0,0)$. Therefore, $OH\perp BD$.

A line perpendicular to the radius at a point of a circle is tangent to the circle at that point. We conclude that $BD$ is tangent to the circle at $H$.
{{< /proof >}}

The conclusion was hidden in the position of the center: once we find the circle, tangency is no longer an additional calculation. It follows immediately from the fact that the center lies on the perpendicular to $BD$ through $H$.

## Remarks on the solution

The delicate part is not the algebraic expansion, but the choice of parameters and the control of signs in the trigonometric relations. In problems involving differences of angles, replacing a cotangent with a tangent without justifying orientation can produce an equation with the wrong sign.

It is also worth noticing the role of the hypothesis $H\in\operatorname{int}(SCT)$. It is not decorative: it guarantees that $H$ lies between $B$ and $D$, prevents $S,H,T$ from being collinear, and fixes the signs of the determinants used in the proof.

To compare this approach with others, see the AoPS discussion {{< cite "aops-discussion" >}} and the coordinate solution on EulerSolve {{< cite "eulersolve" >}}. The latter notes that its solution was checked against the official shortlist solutions. The official IMO page provides the problems and files from the 2014 edition {{< cite "imo-2014" >}}.

Finally, a note on exposition: Evan Chen's *The OTIS Excerpts* devotes its first chapter to observations about proofs and mathematical style. It is not a geometry reference—the book itself makes clear that geometry is outside its scope—but it is a useful reference for thinking about how much detail a solution should include {{< cite "otis-excerpts" >}}. In this article, I have tried to make explicit the points where the geometric hypotheses enter the calculations, rather than hiding everything behind the phrase “after simplification”.

{{< bibliography >}}
