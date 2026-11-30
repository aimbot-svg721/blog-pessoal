---
title: "Entendendo a suposta prova da hipótese de Riemann"
date: '2026-11-26'
slug: entendendo-a-suposta-prova-da-hipotese-de-riemann
type: posts
translationKey: entendendo-a-suposta-prova-da-hipotese-de-riemann
description: "Levent Alpöge (Anthropic) anunciou uma prova da Hipótese de Riemann em 17 milhões de linhas de Lean feitas com Claude, fez piada com 250 mil páginas e gerou acusação de fraude por causa de outra solução aparecendo horas depois."
categories: ["off-topic"]
tags: ["Hipótese de Riemann"]
draft: false
---

Nessa última sexta-feira, dia 20 de novembro, o matemático **Levent Alpöge** (pesquisador da equipe técnica da Anthropic) publicou no seu [blog](https://alpo.ge/remark.pdf) uma suposta prova da **Hipótese de Riemann** com ajuda do **Claude**.

A parte que colocou a comunidade de matematicos a baixo foi que ele não enviou um artigo tradicional para uma revista ou publicou uma nota no [Internet Archive](https://archive.org/), ele publicou um arquivo em **Lean** com **17,4 milhões de linhas** espalhadas por **175.187**. Quando ele pediu ao Claude uma versão da prova que seja intelegível e como resultado o Claude devolveu um rascunho em texto que passou de **250 mil páginas**.

> *No, Claude flew, and danced,
and sparkled near that finish line.*

O pessoal de Teoria dos Números é bem dramático mesmo, eu sou muito analítico pra isso.

O Alpöge percebeu que tinha posto a internet em xeque com a imposição da **IA** com a matemática pura e aplicada, foi ao X (antigo Twitter) numa [thread chamada *"Stupid things I did"*](https://x.com/__alpoge__/status/2124987173439209561) e falou sem pestanejar: *"250 mil+ pages ws a joke guys!, I find big number extremely hilarious"*. Segundo o próprio autor, ele estava fazendo *lengthmaxxing* pela curiosidade e diversão. Admitiu que o próprio código em Lean estava desorganizado e depois rebateu que muitos entenderam mal e que a prova era válida.

## Do que se trata a Hipótese de Riemann?

Na teoria dos números, o objeto de mais estudo são os números primos. Um número primo **p** são aqueles que possuem apenas dois divisores **1** ou **p**. Os números primos são o que compõem os números naturais.

### Distribuição dos primos.

Quantos primos existem até *x*? Essa pergunta define a função $\pi(x)$, ela define uma linha reta no plano cartesiano e sobe um degrau toda vez que encontra com um **primo**. A falta de um padrão dessa função é o que faz os matemáticos não conseguirem entender esses números. Ao longo dos anos, os matemáticos tentaram encontrar uma curva simples que pudesse corresponder a essa função.

Em meados de 1972, Gaus, quando ainda adolescente, definiu que a chance de um números **t** ser primo é de $\frac{1}{\log t}$. Somando então as contribueções desde o primeiro primo 2 até x, temos 
$$
Li(x) = \int_{2}^{x} \frac{dt}{\log t}
$$

Para Gauss $Li(x) \approx \pi(x)$, ou seja $\frac{\pi(x)}{Li(x)}\to 1$. Porém, nem mesmo o grande gênio do Gauss conseguiu provar isso que ficou conhecido como **O Teorema dos Números Primos** que só foi provado cerca de 100 anos após a conjectura do Gauss adolescente. A prova de 1896 foi obtida de forma independente por **Hadamard** e **La Vallée Poussin**; saber que a razão entre duas funções tende a 1 não significa que elas estão se tornando iguais










 
