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

{{< definition id="função-Li" title="Função Li de Gauss" >}}
$$
Li(x) = \int_{2}^{x} \frac{dt}{\log t}
$$
{{< /definition >}}

Para Gauss $Li(x) \approx \pi(x)$, ou seja $\frac{\pi(x)}{Li(x)}\to 1$. Porém, nem mesmo o grande gênio do Gauss conseguiu provar isso que ficou conhecido como **O Teorema dos Números Primos** que só foi provado cerca de 100 anos após a conjectura do Gauss adolescente.

{{< definition id="teorema-numeros-primos" title="O Teorema dos Números Primos" >}}
$$
\lim_{x\to\infty} \frac{\pi(x)}{Li(x)} = 1
$$
{{< /definition >}}

A prova de 1896 foi obtida de forma independente por **Hadamard** e **La Vallée Poussin**; saber que a razão entre duas funções tende a 1 não significa que elas estão se tornando iguais. O que eles fizeram foi ao invés de olhar pro erro relativo da razão, eles olharam pro erro absoluto
$\pi(x) - Li(x)$. Aí nós estamos se aproximando da Hipótese de Riemann propriamente dita.

Um fato curioso é que toda tabela calculada até agora $\pi(x)$ é sempre menor que $Li(x)$. Então podemos imaginar que $\pi(x) - Li(x) < 0$, correto? *Errado!*

Em 1914, John E. Littlewood provou que a desigualdade se inverte infinitas vezes. O mais incrível é que, mesmo hoje, não conseguimos achar a primeira vez em que essa desigualdade se inverte. As suspeitas é que está por volta $10^{316}$. 

Quando Riemann publicou o seu famoso paper de 1859, ele estava numa época onde o **Teorema dos Números Primos** ainda não havia sido provado. Portanto, um dos objetivos do Riemann era conseguir avançar no entendimento da distribuição dos primos. Ele chegou em uma expressão explícita para essa diferença, mas que dependia dos zeros da função **Zeta** de Riemann.

Cerca de um século antes de Riemann, Euler estudava a função Zeta. Essa função definida por: 

{{< definition id="função-zeta" title="Função Zeta de Riemann" >}}
$$
\zeta(s) = \sum_{n=1}^{\infty} \frac{1}{n^s} \\
=1 + \frac{1}{2^s} + \frac{1}{3^s} + \frac{1}{4^s} + \cdots
$$
{{< /definition >}}

> **Casos mais Simples.**

* $n=1$ é a série harmônica $$\zeta(1) = 1 + \frac{1}{2} + \frac{1}{3} + \frac{1}{4} + \cdots $$ que sabemos que diverge.
* $n=2$ é a soma dos inversos dos quadrados dos naturais $$\zeta(2) = 1 + \frac{1}{4} + \frac{1}{9} + \frac{1}{16} + \cdots = \frac{\pi^2}{6}$$ Onde esse foi um resultado apresentado pelo **Euler**, o que seria o começo da sua carreira e fama.

### O que a função $\zeta(s)$ tem a ver com os números primos?

O **Euler** encontrou uma decomposição da função Zeta como um produto infinito

{{< definition id="função-zeta-primos" title="Função Zeta de Riemann como produto" >}}
$$
\zeta(s) = \prod_{p\text{ primo}} \frac{1}{1-p^{-s}}, \qquad \Re(s)>1.
$$
{{< /definition >}}

Não é muito difícil de ver que $\frac{1}{1-p^{-s}} = 1+p^{-s}+p^{-2s}+p^{-3s}+\cdots$ é a soma de uma **progressão geométrica** de razão $p^{-s}$. Quando multiplicamos as expressões de *p* variando pra todos os primos, então, pelo **Teorema Fundamental da Aritmética**, todos os primos irão magicamente aparecer.

$$
\prod_{p\text{ primo}}\left(1+p^{-s}+p^{-2s}+\cdots\right)
= \sum_{n=1}^{\infty}\frac{1}{n^s}
= \zeta(s).
$$

Com isso, a função Zeta consegue codificar informações sobre os números primos. Pela ligeira dificuldade de trabalhar com produtos e ligeira facilidade de trabalhar com somas, o uso do logaritmo acaba vindo de maneira natural para conseguirmos tratar melhor com a função.

$$
\begin{aligned}
\log \zeta(s)
=\log \prod_{p} \frac{1}{1-p^{-s}} \\
=-\sum_{p}\log(1-p^{-s}).
\end{aligned}
$$

Extraindo a derivada dessa expressão, temos 
$$
\frac{d}{ds}\log\zeta(s) \\
=\frac{\zeta'(s)}{\zeta(s)}.
$$

Essa derivada é chamada de **Derivada Logarítmica da função Zeta** que dá pra gente uma soma de logaritmos de primos divididas por potências desses primos elevadas a *s*.

$$
-\frac{\zeta'(s)}{\zeta(s)} = \sum_{p}\sum_{k=1}^{\infty}\frac{\log p}{(p^{ks}} \\
=\frac{\log 2}{2^s-1} + \frac{\log 3}{3^s-1} + \frac{\log 5}{5^s-1} + \cdots
$$

Essa soma está associada a uma função escada $\psi(x) = \sum_{p^k\le x} \log p$ que de alguma forma, conta potências de primos, a **função psi de Pafnuty Chebyshev** de 1852, 7 anos antes do paper de Riemann. 
Em poucas palavras, a cada vez que passa por uma potência de *p*, a psi acrescenta um degrau de tamanho $\log p$.
Então, se a maior potência de um certo primo *p* menor do que *x* for $p^k$, vão aparecer *K* vezes na contagem. 

Não podemos esquecer que queremos saber determinar a distribuição dos primos, determinada por $\pi(x)$, que é levemente diferente da função $\psi(x)$. A função $\pi(x)$ conta os primos e sobe um degrau de tamanho 1 quando encontra com algum número do tipo. A função $\psi(x)$ sobe degraus de tamanho $\log p$ e conta, além dos primos, potências de primos, o que faz das duas levemente diferentes.

Essas analogias podem parecer complicadoras de primeiro momento, porém, lá na frente, com ferramentas mais poderosas e de peso, pode acabar sendo muito útil. Inclusive, explorar essa psi parece ter sido a principal estratégia da prova do Alpöge mais Claude. Um detalhe importante é que explorar essa relação não foi uma ideia deles, quem teve essa ideia foi **von Mangoldt** de 1895, tendo sido de grande ajuda para a prova do **Teorema dos Números Primos** um ano depois.

### Caminhos seguidos por Riemann.

O Riemann estendeu a função Zeta para o números complexos com o que ainda não provado **Teorema dos Números Primos**. O Riemann estava olhando para o erro $\pi(x) - Li(x)$, fazendo isso explorando a função **Zeta**.

Pela definição da função $\zeta(s) = \sum_{n=1}^{\infty} \frac{1}{n^s}$, para $s\in\mathbb{R}$ a expressão só faz sentido quando $s>1$. Com $s\in\mathbb{C}$ ela faz sentido em todo semiplano complexo com $Re(s)>1$.Emitir valores complexos na função **Zeta** foi uma das ideia inovadores do Riemann. Porém, um resultado realmente impactante do Riemann foi, usando uma técnica chamada **continuação analítica**, mostrar que dava pra encontrar um expansão **meromorfa** da função **Zeta** para todo o plano complexo, exceto no ponto $s=1$ (polo simples).
Isso não significa que a expressão algébrica da função é a mesma em todo plano complexo.

E nessa expansão, foi visto que, diferentemente do que acontecia na região inicial, onde $\zeta(x) \neq 0$, a função se anula nos inteiros pares negativos (os zeros triviais). Por consequência, todos os outros zeros deveriam estar na **faixa crítica**, Riemann conjecturou que eles deveriam ter parte real igual a um meio, $Re(s)=\frac{1}{2}$.

E essa, é a **Hipótese de Riemann**. Uma conjectura em relação a localização dos zeros não triviais da função **Zeta**.

$$
\begin{aligned}
\zeta(x) = 0, 0<Re(s)<1 \implies Re(s) = \frac{1}{2}
\end{aligned}
$$

## Duas provas no mesmo dia?

**Alessandro Masullo**, pós-doutorando da **Universidade Stanford**, publicou uma prova independente e totalmente humana da Hipótese Generalizada de Riemann. Segundo o autor, ele colocou a sua prova de **940** páginas, que são muitas mas, muito menos que **250 mil**, no Claude e, em cerca de **8 horas** depois o **Alpöge** publicou a sua prova.

O presidente da Sociedade Americana de Matemática, **Ravi Vakil**, anunciou o manuscrito de 940 páginas do **Alessandro Masullo** como *"The Music of the Primes"*, caracterizando-o como **"todo humano, sem IA"**.

Essa prova foi algo que ficou sendo programada pelos últimos 12 anos. Já foi encontrado erros lógicos na sua prova, porém, erros que provavelmente não são completamente fatais contra a prova por completa.


## Caminhos que a Pesquisa Matemática pode seguir.

Eu não sei...

Tenho medo do futuro da matemática pura e aplicada.




 

{{< bibliography >}}
