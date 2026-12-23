+++
title = "Working Through the OTIS Application Homework"
slug = "working-through-the-otis-application-homework"
type = "posts"
date = 2026-12-22
draft = false
translationKey = "meu-teste-no-otis-application-homework"
description = "How I got unstuck on the functional equation in C.2 and why I’m still sorting through cases in the word problem."
categories = ["off-topic"]
tags = ["OTIS", "TST"]

[[references]]
key = "otis"
author = "Evan Chen"
year = "2026"
title = "OTIS Application Homework — Year XII (2026–2027)"
publisher = "Sections A–C, pp. 4–5"
url = "https://web.evanchen.cc/upload/otis-app-xii.pdf#page=4"

[[references]]
key = "homogenization"
author = "Evan Chen"
year = "2026"
title = "The OTIS Excerpts, §2.2.5, “Practice with homogenization”"
publisher = "p. 30"
url = "https://web.evanchen.cc/textbooks/OTIS-Excerpts.pdf#page=38"

[[references]]
key = "egmo"
author = "Evan Chen"
year = "2016"
title = "Euclidean Geometry in Mathematical Olympiads"
publisher = "Problems 2.28, 2.35 and 3.25"
url = "https://web.evanchen.cc/geombook.html"

[[references]]
key = "imo2012"
author = "International Mathematical Olympiad"
year = "2012"
title = "53rd International Mathematical Olympiad, Problem 5"
publisher = "Day 2, p. 2"
url = "https://www.imo-official.org/assets/documents/problems/2012/2012_eng.pdf#page=2"

[[references]]
key = "lin"
author = "Andrew Lin"
year = "2026"
title = "Enough Python to solve N = p² + q³"
publisher = "Guide recommended in Problem C.1"
url = "https://web.evanchen.cc/handouts/C1Python/C1Python.pdf"

[[references]]
key = "functions"
author = "Evan Chen"
year = "2026"
title = "The OTIS Excerpts, §3.4.4, “Isolated parts”"
publisher = "Injectivity and surjectivity, p. 60"
url = "https://web.evanchen.cc/textbooks/OTIS-Excerpts.pdf#page=68"
+++

So far, I’ve solved A.1, A.3, C.1, and C.2, plus a bit of C.3.
Well, almost all of it, actually {{< cite "otis" >}}.

The **B** problems
are a pain. I can’t seem to solve any of them. I’m still not very comfortable
with homogenization {{< cite "homogenization" >}}.

## The **A** problems

All three problems come from Evan Chen’s geometry book {{< cite "egmo" >}}.

I wouldn’t say they were hard. I spent quite a while studying geometry just
because I liked it. My algebra got pretty rusty in the meantime, but I
think I’m getting better at it.

### A.1

This one went pretty smoothly. The last problem I’d spent time thinking
about was Problem 5 from the 2012 IMO {{< cite "imo2012" >}}. What felt
familiar was the way we used similar triangles to get equal angles.

### A.2

I guess I was still thinking about A.1. I managed to prove pretty much the
same thing for the triangles you get when you use the power of a point.
That didn’t get me very far.

I also figured out that the sides of triangle **ABC** are parallel to the
corresponding sides of the smaller triangle. Maybe there’s a way to use a
homothety here. I’m going to give that a try!

### A.3

I’m not sure how to explain my train of thought on this one. After about
an hour of thinking, it just sort of came together. I feel like I’ve seen
similar problems somewhere before, but I’m not sure.

## The **B** problems

Total failure. That’s all I can say for now. I’m going to spend a good
part of tonight working on the combinatorics problem and come back to
these tomorrow.

## The **C** problems

### C.1

This was probably one of the most frustrating problems on the whole list.
I’d played around with Python before, just for fun, but this was really hard.

The problem set recommends Andrew Lin’s Python guide for C.1 {{< cite "lin" >}}.

### C.2

My favorite so far. I learned a lot from this one, which made it all the
more satisfying when I finally found a solution.

At first I wanted to prove that $f(0) = 0$, but that seemed really hard,
even after I’d worked out that $f(f(0)) = f(0)^2$. I tried setting $f(0) = u$
and making every substitution I could think of. No luck.

One good thing came out of that. I tried treating $f(0) = 0$ as a lemma
just to see if it would get me anywhere. It did.

$$
f(x) = \pm x
$$

That works.

Then I realized I didn’t need $f(0) = 0$. I just needed $f$ to take the
value $0$ somewhere. I ended up trying

$$
y = -f(x)^2
$$

It was easy to see that $f$ had to be a function $f:\CC\rightarrow\CC$.

In the end, I realized I could use injectivity and surjectivity {{< cite "functions" >}}.
Since the function is bijective, there’s a one-to-one correspondence
between the domain and the codomain. So there’s some $t\in\RR$ such that

$$
f(t) = 0
$$

Together with all the calculations I’d done earlier, that solved it.

### C.3

I’m working on this one right now. So far, it doesn’t seem too hard.
There are just so many cases, and I think I need to find a better way
to handle them. I got a simpler result for a word of the form
$x_1 - x_2 - x_3$ with $x_1\neq x_2\neq x_3$.

I just realized that a word of the form $x_1 - \cdots - x_1 - x_2 - x_3 -
\cdots - x_3$ might work too. I think. I’m still not sure. That’s what
I’ll be working on for the rest of the night.

I want to send everything in before Christmas, so I’m giving myself until
midnight on the 24th. I’ll send it to Evan Chen even if I haven’t finished
every problem. I’ve been working on these for a long time.

Tomorrow I want to “finish” the combinatorics problem and make some
progress on the inequalities.

My birthday is on December 25, so I think it’d be nice to wrap things up
around then. These problems have taught me a lot. I’ve really enjoyed
spending the last few days thinking about them. I’m a better problem
solver for it.

---

*A note on the problem statements.* On page 5 of the OTIS problem set {{< cite "otis" >}}, the function in C.2 maps ℝ to ℝ. The word problem, called C.3 in this post, is listed as C.4.

{{< bibliography >}}
