+++
title = "Math environments fixture"
slug = "math-demo"
type = "posts"
date = "2026-11-27T09:00:00-03:00"
draft = false
description = "Fixture for mathematical environments, cross-references, and bibliography."
categories = ["caderno"]
tags = ["testing"]

[[references]]
key = "euclid"
author = "Euclid"
title = "Elements"
year = "c. 300 BCE"
publisher = "Classical reference"
url = "https://www.perseus.tufts.edu/hopper/text?doc=Perseus:text:1999.01.0086"

[[references]]
key = "blocked"
title = "Unlinked source"
url = "data:text/plain,example"

+++

{{< definition id="natural-numbers" title="A basic object"  >}}
The natural numbers are the elements of the set $\mathbb{N}$.
{{< /definition  >}}

{{< theorem id="simple-theorem" title="A test statement"  >}}
For every integer $n$, we have $n+n=2n$.
{{< /theorem  >}}

{{< lemma id="simple-lemma"  >}}
The sum of two even integers is even.
{{< /lemma  >}}

{{< proposition id="simple-proposition"  >}}
If $a=b$, then $a+c=b+c$.
{{< /proposition  >}}

{{< corollary id="simple-corollary"  >}}
The sum of four even integers is even.
{{< /corollary  >}}

{{< proof  >}}
Write the even integers as $2a$ and $2b$. Their sum is $2(a+b)$.
{{< /proof  >}}

The statement above is {{< mathref id="simple-theorem" label="the theorem" >}}, and the basic object is {{< mathref id="natural-numbers" label="the definition" >}}. A source is cited here {{< cite "euclid" >}}.

{{< bibliography >}}

[Internal link](#simple-theorem), [external link](https://example.org/),
[email](mailto:contact@example.org), [blocked link](data:text/plain,example).

{{< figure src="images/cono-sur-1.svg" alt="Unlinked figure" link="https://%invalid.example/" >}}
