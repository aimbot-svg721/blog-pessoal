+++
title = "The beginning of my blog"
slug = "my-first-article"
type = "posts"
date = 2026-11-09
draft = false
translationKey = "meu-primeiro-artigo"
description = "A first exploration of olympiad geometry through Cono Sur 2025 Problem 1."
categories = ["geometry"]
tags = ["Cone-Sul"]
+++

On November 9, 2026, I begin building this blog. I want it to be a place to write about olympiad problems, ideas that come up while working through a solution, and paths that do not always fit into a short answer.

I am still at the beginning of this journey. I am in my second year of high school, and I hope to study Mathematics at university. Perhaps one day a section called **Calculus** will appear here — haha.

To open the blog, I chose a geometry problem from Cono Sur 2025. I like problems like this because a seemingly complicated configuration can hide a sequence of quite natural ideas: recognizing right angles, finding circles, and noticing when two triangles must be congruent.

<!--more-->

## A problem to begin with

> **Problem (Cono Sur 2025/P1).** Let $ABCD$ be a square. Let $P$ be a point on segment $BC$, and let $G$ be the intersection of $AP$ with the diagonal $DB$. The line through $G$ perpendicular to $AP$ meets side $CD$ at $E$. Let $K$ be a point on segment $GE$ such that $AK=PE$. Let $Q$ be the intersection of diagonal $AC$ with segment $KP$. Prove that the points $E,K,Q,C$ are concyclic.

The construction involves several lines and auxiliary points, but the goal is simple: prove that four points lie on one circle.

{{< theme-figure light="images/cono-sur-1.svg" dark="images/cono-sur-1-dark.svg" alt="The geometric construction: square ABCD, points P, G, E, K and Q, and the auxiliary lines." >}}

## The theoretical tools

Before the proof, it is useful to collect the facts that make the problem work. They appear frequently in olympiad geometry.

{{< definition id="quadrilatero-ciclico" title="Cyclic quadrilateral" >}}
A quadrilateral is **cyclic** if all four of its vertices lie on the same circle.
{{< /definition >}}

{{< theorem id="criterio-ciclico" title="Opposite-angle criterion" >}}
A convex quadrilateral $ABCD$ is cyclic if and only if one pair of opposite angles is supplementary:
$$
\angle ABC+\angle ADC=180^\circ.
$$
{{< /theorem >}}

We will also use the fact that inscribed angles subtending the same chord, in the same segment of a circle, are equal. In particular, if two such angles are equal, their corresponding chords are equal as well.

Finally, we need two familiar facts about triangles:

- **Side-angle-side congruence:** if two sides and the included angle of one triangle equal the corresponding parts of another, the triangles are congruent.
- **Altitude in an isosceles triangle:** the altitude from the principal vertex to the base is also a median, so it divides the base into two equal segments.

These tools explain why the solution does not require lengthy calculations. The work lies in recognizing where each one appears.

## Proof

Let $S=PK\cap AD$ and $R=EG\cap AB$. These auxiliary points are not part of the statement, but they help reveal the angle and length relations.

### Claim 1

$$
\angle GBP=\angle ERP=\angle GRP=45^\circ.
$$

Since $G$ lies on $AP$ and $R,G,E$ are collinear, we have $PG\perp GR$. Also, since $AB\perp BC$, we have $BR\perp BP$. Hence
$$
\angle PGR=\angle RBP=90^\circ,
$$
so the quadrilateral $GRBP$ is cyclic by the opposite-angle criterion.

Since $DB$ is a diagonal of the square, it bisects the right angle at $B$. Therefore,
$$
\angle GBP=\angle RBG=45^\circ.
$$
The angles $GRP$ and $GBP$ are inscribed angles subtending the same chord $GP$, so they are equal. Since $R,G,E$ are collinear and $G$ lies between $R$ and $E$, we also have $\angle ERP=\angle GRP$. This proves the claim.

### Claim 2

$$
GP=GR.
$$

The angles $RBG$ and $GBP$ are both equal to $45^\circ$. In the circle through $G,R,B,P$, they are inscribed angles corresponding to the chords $RG$ and $GP$, respectively. Since the angles are equal, the chords are equal:
$$
\boxed{GP=GR.}
$$

### Claim 3

$$
GA=GE.
$$

Notice that $GA\perp GE$, because $GA$ lies on $AP$ and $GE$ is perpendicular to $AP$. Also, $DE\perp DA$, since $DE$ lies on side $DC$ of the square. Thus
$$
\angle EGA=\angle EDA=90^\circ,
$$
and the quadrilateral $EDAG$ is cyclic.

The diagonal $DB$ bisects the right angle at $D$, so
$$
\angle EDG=\angle GDA=45^\circ.
$$
Since inscribed angles subtending the same chord are equal, we obtain
$$
\angle EAG=\angle EDG=45^\circ
$$
and
$$
\angle GEA=\angle GDA=45^\circ.
$$
Therefore, triangle $AGE$ is isosceles, and
$$
\boxed{GA=GE.}
$$

### Claim 4

$$
GK=GR.
$$

Consider triangles $AGR$ and $EGP$. By Claims 2 and 3,
$$
GA=GE\qquad\text{and}\qquad GR=GP.
$$
Moreover, $\angle AGR=\angle EGP$, since they are vertical angles. Thus the triangles are congruent by side-angle-side, and
$$
AR=EP.
$$

But the problem gives $AK=PE$. Hence
$$
AR=EP=AK,
$$
so triangle $KAR$ is isosceles, with $AR=AK$.

Since $R,G,K$ are collinear and $AG\perp GE$, the line $AG$ is the altitude from vertex $A$ to the base $KR$. In an isosceles triangle, this altitude is also a median. Therefore, $G$ is the midpoint of $KR$, and
$$
\boxed{GK=GR.}
$$

## Conclusion

By Claims 2 and 4,
$$
GP=GR=GK.
$$
Since $GP\perp GK$, triangle $KGP$ is a right isosceles triangle. Consequently,
$$
\angle PKG=45^\circ.
$$

Now, $Q$ lies on segment $KP$, while $E,G,K$ are collinear and $K$ lies between $G$ and $E$. Thus the rays $KQ$ and $KP$ coincide, whereas $KE$ and $KG$ are opposite rays. Therefore,
$$
\angle EKQ=180^\circ-45^\circ=135^\circ.
$$

On the other hand, $Q$ lies on diagonal $AC$ and $E$ lies on side $CD$. Since a diagonal of a square bisects its right angles,
$$
\angle QCE=\angle ACD=45^\circ.
$$

It follows that
$$
\angle EKQ+\angle QCE=135^\circ+45^\circ=180^\circ.
$$
By the opposite-angle criterion, the quadrilateral $EKQC$ is cyclic. This completes the proof. $\square$

## What is worth remembering

This solution is a good example of how olympiad geometry often works: an auxiliary construction reveals a circle; that circle turns angle relations into equalities of segments; and those equalities allow us to recognize congruent and isosceles triangles.

The important part is not memorizing the sequence of claims, but understanding the role of each tool:

1. The right angles reveal the circles $GRBP$ and $EDAG$.
2. Inscribed angles give $GP=GR$ and $GA=GE$.
3. Congruence of $AGR$ and $EGP$ gives $AR=EP$.
4. The condition $AK=PE$ turns this equality into $AR=AK$, and the isosceles triangle gives $GK=GR$.
5. Finally, two supplementary angles show that $E,K,Q,C$ lie on the same circle.

It is this chain of ideas — not a single formula — that makes the proof work.

This is the first article on the blog. I hope it will be the first of many problems, ideas, and solutions that I can record here.
