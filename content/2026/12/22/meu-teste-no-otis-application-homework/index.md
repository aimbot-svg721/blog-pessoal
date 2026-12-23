+++
title = "Meu teste no OTIS Application Homework"
slug = "meu-teste-no-otis-application-homework"
type = "posts"
date = 2026-12-22
draft = false
translationKey = "meu-teste-no-otis-application-homework"
description = "Como destravei a equação funcional do C.2 e por que ainda estou contando casos no problema das palavras."
categories = ["off-topic"]
tags = ["OTIS", "TST"]

[[references]]
key = "otis"
author = "Evan Chen"
year = "2026"
title = "OTIS Application Homework — Year XII (2026–2027)"
publisher = "Seções A a C, pp. 4–5"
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
publisher = "Problemas 2.28, 2.35 e 3.25"
url = "https://web.evanchen.cc/geombook.html"

[[references]]
key = "imo2012"
author = "International Mathematical Olympiad"
year = "2012"
title = "53ª Olimpíada Internacional de Matemática, problema 5"
publisher = "Segundo dia, p. 2"
url = "https://www.imo-official.org/assets/documents/problems/2012/2012_eng.pdf#page=2"

[[references]]
key = "lin"
author = "Andrew Lin"
year = "2026"
title = "Enough Python to solve N = p² + q³"
publisher = "Guia indicado no problema C.1"
url = "https://web.evanchen.cc/handouts/C1Python/C1Python.pdf"

[[references]]
key = "functions"
author = "Evan Chen"
year = "2026"
title = "The OTIS Excerpts, §3.4.4, “Isolated parts”"
publisher = "Injetividade e sobrejetividade, p. 60"
url = "https://web.evanchen.cc/textbooks/OTIS-Excerpts.pdf#page=68"
+++

Até agora eu consegui resolver os problemas A.1, A.3, C.1, C.2 e um pouco do C.3.
Quase todo, na verdade {{< cite "otis" >}}.

Os problemas **B** são bem chatos. Não consigo resolver nenhum deles. Ainda não estou muito familiarizado com homogeneização {{< cite "homogenization" >}}.

## Problemas **A**

Os três problemas vêm do livro de geometria do Evan Chen {{< cite "egmo" >}}.

Diria que não foram difíceis. Sinto que passei um certo tempo estudando
geometria por gosto. Em compensação, acabei ficando ruim em álgebra, mas acredito
que já estou melhorando nesse quesito.

### A.1

Esse problema foi realmente tranquilo. O último problema em que fiquei pensando
foi o problema 5 da IMO de 2012 {{< cite "imo2012" >}}. O que achei parecido foi a forma como
usamos a semelhança de triângulos para conseguir ângulos iguais.

### A.2

Acho que fiquei inspirado pelo último problema e consegui provar basicamente a
mesma coisa nos triângulos formados pela potência de ponto. Não me levou muito
longe.

Também percebi que os lados do triângulo **ABC** são paralelos aos lados
correspondentes do triângulo pequeno. Talvez tenha como usar uma homotetia de alguma forma.
Vou testar esse tipo de coisa!

### A.3

Nesse eu não sei explicar muito bem a minha linha de raciocínio. Saiu meio
naturalmente depois de mais ou menos uma hora pensando. Sinto que já devo ter
visto problemas parecidos com este em algum momento da minha vida, mas não tenho
certeza.

## Problemas **B**

Fracasso total. Por enquanto é isso que posso dizer. Vou passar boa parte da
madrugada de hoje no problema de combinatória e amanhã volto para esses
problemas.

## Problemas **C**

### C.1

Esse provavelmente foi um dos problemas que mais me irritaram. Eu vi algumas
coisas de Python antes, por hobby, mas isso foi muito difícil.

A lista indica um guia do Andrew Lin para o C.1 {{< cite "lin" >}}.

### C.2

Meu problema favorito até agora. Sinto que aprendi muito com esse problema e
fiquei ainda mais feliz quando consegui chegar em uma solução.

No começo, eu queria provar que $f(0) = 0$, mas isso parecia muito difícil,
mesmo chegando à conclusão de que $f(f(0)) = f(0)^2$. Tentei chamar $f(0) = u$ e
fiz todo tipo de substituição possível. Não foi.

Uma coisa boa que saiu disso foi que usei $f(0) = 0$ como um lema só para ver
se dava certo. E deu.

$$
f(x) = \pm x
$$

É solução.

Cheguei à conclusão de que não precisava que $f(0) = 0$. Bastava que $f$
assumisse o valor $0$ em algum ponto. Acabou que tentei

$$
y = -f(x)^2
$$

Foi fácil perceber que $f$ tem que ser uma função $f:\CC\rightarrow\CC$.

No fim, percebi que conseguia usar argumentos de injetividade e sobrejetividade {{< cite "functions" >}}.
A função sendo bijetiva, eu sei que existe uma correspondência um a um para todos
os elementos do domínio e contradomínio. Logo existe $t\in\RR$ tal que

$$
f(t) = 0
$$

Isso resolve o problema depois de muitos cálculos feitos previamente.

### C.3

Tô fazendo esse agora. Por enquanto, não me parece muito difícil. Mas
ele tem casos demais e acho que preciso organizar melhor esses casos. Cheguei a um
resultado mais simples para uma palavra no formato $x_1 - x_2 - x_3$ com
$x_1\neq x_2\neq x_3$.

Agora eu percebi que uma palavra da forma $x_1 - \cdots - x_1 - x_2 - x_3 -
\cdots - x_3$ também funciona. Acho. Ainda não tenho certeza. Vou passar o resto da
madrugada nesse problema.

Quero entregar antes do Natal, então tenho até o dia 24 à meia-noite. Vou mandar
para o Evan Chen mesmo que certos problemas não estejam finalizados. Estou há
muito tempo estudando esses problemas.

Amanhã quero “finalizar” o problema de combinatória e fazer algo com os
problemas de inequações.

Meu aniversário é no dia 25/12. Acredito que vai ser legal terminar por aí. Os
problemas me ensinaram muito. Passar os últimos dias pensando nos problemas foi
muito legal. Eles me fizeram evoluir.

---

*Nota sobre os enunciados.* Na página 5 da lista do OTIS {{< cite "otis" >}}, a função do C.2 vai de ℝ em ℝ. O problema das palavras, chamado de C.3 neste relato, aparece como C.4.

{{< bibliography >}}
