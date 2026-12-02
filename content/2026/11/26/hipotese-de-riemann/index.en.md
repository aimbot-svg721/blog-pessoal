---
title: "Understanding the Alleged Proof of the Riemann Hypothesis"
date: '2026-11-26'
slug: entendendo-a-suposta-prova-da-hipotese-de-riemann
type: posts
translationKey: entendendo-a-suposta-prova-da-hipotese-de-riemann
description: "Levent Alpöge (Anthropic) announced a proof of the Riemann Hypothesis in 17 million lines of Lean written with Claude, joked about 250,000 pages, and sparked accusations of fraud because another solution appeared hours later."
categories: ["off-topic"]
tags: ["Riemann Hypothesis"]
draft: false
references:
  - key: "alpoge-note"
    author: "Levent Alpöge"
    title: "Remark: announcement of a proof of the Riemann Hypothesis"
    year: "2026"
    publisher: "Personal website"
    url: "https://alpo.ge/remark.pdf"
  - key: "rubinstein-guide"
    author: "Michael O. Rubinstein"
    title: "Alpöge/Claude proof of the Generalized Riemann Hypothesis"
    year: "2026"
    publisher: "University of Waterloo"
    url: "https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/"
  - key: "lean-check"
    author: "Michael O. Rubinstein"
    title: "Lean verification of the Alpöge proof"
    year: "2026"
    publisher: "University of Waterloo"
    url: "https://mrubinst.github.io/grh-lean-verification/"
  - key: "masullo-manuscript"
    author: "Alessandro Maria Masullo"
    title: "The Music of the Primes"
    year: "2026"
    publisher: "Manuscript"
    url: "https://math216.wordpress.com/wp-content/uploads/2026/11/the-music-of-the-primes.pdf"
  - key: "vakil-announcement"
    author: "Ravi Vakil"
    title: "Hurried announcement: Alessandro Masullo GRH"
    year: "2026"
    publisher: "Math 216 blog"
    url: "https://math216.wordpress.com/2026/11/20/hurried-announcement-alessandro-masullo-grh/"
  - key: "nature-report"
    author: "Davide Castelvecchi"
    title: "Mathematicians astounded by AI and human-written proofs of iconic Riemann hypothesis"
    year: "2026"
    publisher: "Nature"
    url: "https://www.nature.com/articles/d41586-026-03812-7"
  - key: "nist-dlmf"
    author: "National Institute of Standards and Technology"
    title: "Digital Library of Mathematical Functions, Chapter 25: Zeta and Related Functions"
    year: "2026"
    publisher: "NIST"
    url: "https://dlmf.nist.gov/25"
  - key: "edwards"
    author: "Harold M. Edwards"
    title: "Riemann's Zeta Function"
    year: "1974"
    publisher: "Academic Press"
---

On the previous Friday, November 20, the mathematician **Levent Alpöge** (a researcher on Anthropic's technical team) published an alleged proof of the **Riemann Hypothesis** with the help of **Claude** on his [blog](https://alpo.ge/remark.pdf).

What threw the mathematical community into disarray was that he did not submit a traditional paper to a journal or publish a note on the [Internet Archive](https://archive.org/); instead, he published a **Lean** file with **17.4 million lines** spread across **175,187 files**. When he asked Claude for an intelligible version of the proof, the result Claude returned was a text draft that exceeded **250,000 pages**.

> *No, Claude flew, and danced,
and sparkled near that finish line.*

Number theorists really are dramatic; I am far too analytical for that.

Alpöge realized that he had put the internet in check with the imposition of **AI** on pure and applied mathematics, went to X (formerly Twitter) in a [thread called *"Stupid things I did"*](https://x.com/__alpoge__/status/2124987173439209561), and said without hesitation: *"250 mil+ pages ws a joke guys!, I find big number extremely hilarious"*. According to the author himself, he was doing *lengthmaxxing* out of curiosity and for fun. He admitted that his own Lean code was disorganized and later replied that many people had misunderstood and that the proof was valid.

## What is the Riemann Hypothesis about?

In number theory, the main objects of study are prime numbers. A prime number **p** is one that has only two divisors, **1** and **p**. Prime numbers are what make up the natural numbers.

### Distribution of the primes.

How many primes are there up to *x*? This question defines the function $\pi(x)$; it traces a straight line in the Cartesian plane and rises by one step every time it encounters a **prime**. The lack of a pattern in this function is what prevents mathematicians from understanding these numbers. Over the years, mathematicians tried to find a simple curve that could correspond to this function.

Around 1972, Gauss, while still a teenager, stated that the probability of a number **t** being prime is $\frac{1}{\log t}$. If we then add the contributions from the first prime, 2, up to x, we get

{{< definition id="função-Li" title="Gauss's Li function" >}}
$$
Li(x) = \int_{2}^{x} \frac{dt}{\log t}
$$
{{< /definition >}}

For Gauss, $Li(x) \approx \pi(x)$, that is, $\frac{\pi(x)}{Li(x)}\to 1$. However, not even the great genius Gauss managed to prove this, which became known as the **Prime Number Theorem**; it was only proved about 100 years after Gauss's teenage conjecture.

{{< definition id="teorema-numeros-primos" title="The Prime Number Theorem" >}}
$$
\lim_{x\to\infty} \frac{\pi(x)}{Li(x)} = 1
$$
{{< /definition >}}

The 1896 proof was obtained independently by **Hadamard** and **La Vallée Poussin**; knowing that the ratio between two functions tends to 1 does not mean that they are becoming equal. Instead of looking at the relative error of the ratio, what they did was look at the absolute error
$\pi(x) - Li(x)$. Now we are getting closer to the Riemann Hypothesis itself.

A curious fact is that in every table calculated so far, $\pi(x)$ is always smaller than $Li(x)$. So we might imagine that $\pi(x) - Li(x) < 0$, right? *Wrong!*

In 1914, John E. Littlewood proved that the inequality reverses infinitely many times. The most incredible thing is that, even today, we cannot find the first time this inequality reverses. It is suspected to be around $10^{316}$.

When Riemann published his famous 1859 paper, he was living in a time when the **Prime Number Theorem** had not yet been proved. Therefore, one of Riemann's goals was to make progress in understanding the distribution of primes. He arrived at an explicit expression for this difference, but it depended on the zeros of the Riemann **Zeta** function.

About a century before Riemann, Euler was studying the Zeta function. This function is defined by:

{{< definition id="função-zeta" title="Riemann Zeta Function" >}}
$$
\zeta(s) = \sum_{n=1}^{\infty} \frac{1}{n^s} \\\\
=1 + \frac{1}{2^s} + \frac{1}{3^s} + \frac{1}{4^s} + \cdots
$$
{{< /definition >}}

> **Simplest cases.**

* $n=1$ is the harmonic series $$\zeta(1) = 1 + \frac{1}{2} + \frac{1}{3} + \frac{1}{4} + \cdots $$ which we know diverges.
* $n=2$ is the sum of the reciprocals of the squares of the natural numbers $$\zeta(2) = 1 + \frac{1}{4} + \frac{1}{9} + \frac{1}{16} + \cdots = \frac{\pi^2}{6}$$ This was a result presented by **Euler**, and it would be the beginning of his career and fame.

### What does the function $\zeta(s)$ have to do with prime numbers?

**Euler** found a decomposition of the Zeta function as an infinite product

{{< definition id="função-zeta-primos" title="Riemann Zeta Function as a product" >}}
$$
\zeta(s) = \prod_{p\text{ primo}} \frac{1}{1-p^{-s}}, \qquad \Re(s)>1.
$$
{{< /definition >}}

It is not very difficult to see that $\frac{1}{1-p^{-s}} = 1+p^{-s}+p^{-2s}+p^{-3s}+\cdots$ is the sum of a **geometric progression** with ratio $p^{-s}$. When we multiply the expressions as *p* varies over all primes, then, by the **Fundamental Theorem of Arithmetic**, all primes will magically appear.

$$
\prod_{p\text{ primo}}\left(1+p^{-s}+p^{-2s}+\cdots\right)
= \sum_{n=1}^{\infty}\frac{1}{n^s}
= \zeta(s).
$$

With this, the Zeta function can encode information about prime numbers. Since working with products is slightly difficult and working with sums is slightly easier, using the logarithm comes naturally as a way to handle the function more effectively.

$$
\begin{aligned}
\log \zeta(s)
=\log \prod_{p} \frac{1}{1-p^{-s}} \\\\
=-\sum_{p}\log(1-p^{-s}).
\end{aligned}
$$

Taking the derivative of this expression, we get
$$
\frac{d}{ds}\log\zeta(s) \\\\
=\frac{\zeta'(s)}{\zeta(s)}.
$$

This derivative is called the **Logarithmic Derivative of the Zeta function**; it gives us a sum of logarithms of primes divided by powers of those primes raised to *s*.

$$
-\frac{\zeta'(s)}{\zeta(s)} = \sum_{p}\sum_{k=1}^{\infty}\frac{\log p}{(p^{ks}} \\\\
=\frac{\log 2}{2^s-1} + \frac{\log 3}{3^s-1} + \frac{\log 5}{5^s-1} + \cdots
$$

This sum is associated with a staircase function $\psi(x) = \sum_{p^k\le x} \log p$ which, in some way, counts prime powers: the **Chebyshev psi function** of Pafnuty Chebyshev from 1852, 7 years before Riemann's paper.
In a few words, every time it passes a power of *p*, psi adds a step of size $\log p$.
So, if the greatest power of a certain prime *p* smaller than *x* is $p^k$, it will appear *K* times in the count.

We must not forget that we want to determine the distribution of primes, determined by $\pi(x)$, which is slightly different from the function $\psi(x)$. The function $\pi(x)$ counts primes and rises by a step of size 1 when it encounters a number of that type. The function $\psi(x)$ rises in steps of size $\log p$ and counts, in addition to primes, prime powers, which makes the two slightly different.

These analogies may seem confusing at first, but later on, with more powerful and substantial tools, they may turn out to be very useful. In fact, exploring this psi function seems to have been the main strategy of the Alpöge-plus-Claude proof. An important detail is that exploring this relationship was not their idea; the person who had this idea was **von Mangoldt** in 1895, and it was of great help for the proof of the **Prime Number Theorem** a year later.

### Paths followed by Riemann.

Riemann extended the Zeta function to complex numbers with the **Prime Number Theorem** still unproved. Riemann was looking at the error $\pi(x) - Li(x)$, doing so by exploring the **Zeta** function.

By the definition of the function $\zeta(s) = \sum_{n=1}^{\infty} \frac{1}{n^s}$, for $s\in\mathbb{R}$ the expression only makes sense when $s>1$. With $s\in\mathbb{C}$ it makes sense throughout the complex half-plane with $Re(s)>1$. Emitting complex values in the **Zeta** function was one of Riemann's innovative ideas. However, a truly impactful result by Riemann was, using a technique called **analytic continuation**, to show that one could find a **meromorphic** extension of the **Zeta** function to the entire complex plane, except at the point $s=1$ (a simple pole).
This does not mean that the algebraic expression of the function is the same throughout the complex plane.

And in this extension, it was seen that, unlike what happened in the initial region, where $\zeta(x) \neq 0$, the function vanishes at the negative even integers (the trivial zeros). Consequently, all other zeros should lie in the **critical strip**; Riemann conjectured that they should have real part equal to one half, $Re(s)=\frac{1}{2}$.

And this is the **Riemann Hypothesis**. A conjecture about the location of the non-trivial zeros of the **Zeta** function.

$$
\begin{aligned}
\zeta(x) = 0, 0<Re(s)<1 \implies Re(s) = \frac{1}{2}
\end{aligned}
$$

## Two proofs on the same day?

**Alessandro Masullo**, a postdoctoral researcher at **Stanford University**, published an independent and entirely human proof of the Generalized Riemann Hypothesis. According to the author, he put his **940-page** proof, which is a lot but still much less than **250 thousand**, into Claude and, about **8 hours** later, **Alpöge** published his proof.

The president of the American Mathematical Society, **Ravi Vakil**, announced **Alessandro Masullo**'s 940-page manuscript as *"The Music of the Primes"*, describing it as **"all human, no AI"**.

This proof had been in the making for the last 12 years. Logical errors have already been found in it, but errors that are probably not entirely fatal to the proof as a whole.

## Paths that Mathematical Research May Take.

I don't know...

I am afraid of the future of pure and applied mathematics.

{{< bibliography >}}
