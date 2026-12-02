+++
title = "O início do meu blog"
slug = "meu-primeiro-artigo"
type = "posts"
date = 2026-11-09
draft = false
translationKey = "meu-primeiro-artigo"
description = "Uma primeira exploração de geometria olímpica a partir do Problema 1 do Cono Sur 2025."
categories = ["geometria"]
tags = ["Cone-Sul"]
+++

Em 9 de novembro de 2026, começo a construir este blog. Quero que ele seja um espaço para escrever sobre problemas de olimpíada, ideias que aparecem durante uma solução e caminhos que nem sempre cabem em uma resposta curta.

Ainda estou no começo dessa jornada. Estou no segundo ano do ensino médio e pretendo estudar Matemática na universidade. Talvez, no futuro, apareça por aqui uma seção chamada **Cálculo** — rsrs.

Para inaugurar o blog, escolhi um problema de geometria do Cono Sur 2025. Gosto de problemas assim porque uma configuração aparentemente complicada pode esconder uma sequência de ideias bastante naturais: reconhecer ângulos retos, encontrar circunferências e perceber quando dois triângulos precisam ser congruentes.

<!--more-->

## Um problema para começar

> **Problema (Cono Sur 2025/P1).** Dado um quadrado $ABCD$, seja $P$ um ponto do segmento $BC$, e seja $G$ o ponto de interseção de $AP$ com a diagonal $DB$. A reta perpendicular ao segmento $AP$ que passa por $G$ intersecta o lado $CD$ no ponto $E$. Seja $K$ um ponto do segmento $GE$ tal que $AK=PE$. Seja $Q$ o ponto de interseção da diagonal $AC$ com o segmento $KP$. Prove que os pontos $E,K,Q$ e $C$ são concíclicos.

A construção reúne várias retas e pontos auxiliares, mas a meta é simples: provar que quatro pontos pertencem a uma mesma circunferência.

{{< theme-figure light="images/cono-sur-1.svg" dark="images/cono-sur-1-dark.svg" alt="Construção do problema: o quadrado ABCD, os pontos P, G, E, K e Q e as retas auxiliares." >}}

## Ferramentas teóricas

Antes da demonstração, vale reunir os fatos que fazem o problema funcionar. Eles são bastante recorrentes em geometria olímpica.

{{< definition id="quadrilatero-ciclico" title="Quadrilátero cíclico" >}}
Um quadrilátero é **cíclico** quando seus quatro vértices pertencem a uma mesma circunferência.
{{< /definition >}}

{{< theorem id="criterio-ciclico" title="Critério dos ângulos opostos" >}}
Um quadrilátero convexo $ABCD$ é cíclico se, e somente se, um par de ângulos opostos é suplementar:
$$
\angle ABC+\angle ADC=180^\circ.
$$
{{< /theorem >}}

Há também uma propriedade que usaremos várias vezes: ângulos inscritos que enxergam a mesma corda, no mesmo segmento da circunferência, são iguais. Em particular, se dois desses ângulos são iguais, as cordas correspondentes também são iguais.

Por fim, lembraremos de dois fatos sobre triângulos:

- **Caso LAL de congruência:** se dois lados e o ângulo compreendido de um triângulo são iguais aos elementos correspondentes de outro, os triângulos são congruentes.
- **Altura em um triângulo isósceles:** a altura traçada do vértice principal à base também é mediana; portanto, divide a base em dois segmentos iguais.

Essas ferramentas explicam por que a solução não precisa de cálculos longos. O trabalho está em reconhecer onde cada uma delas aparece.

## Solução

Sejam $S=PK\cap AD$ e $R=EG\cap AB$. Esses pontos auxiliares não fazem parte do enunciado, mas ajudam a enxergar as relações de ângulos e comprimentos.

### Afirmação 1

$$
\angle GBP=\angle ERP=\angle GRP=45^\circ.
$$

Como $G$ pertence a $AP$ e $R,G,E$ são colineares, temos $PG\perp GR$. Além disso, como $AB\perp BC$, também $BR\perp BP$. Logo,
$$
\angle PGR=\angle RBP=90^\circ,
$$
e, pelo critério dos ângulos opostos, o quadrilátero $GRBP$ é cíclico.

Como $BD$ é diagonal do quadrado, ela bissecta o ângulo reto em $B$. Portanto,
$$
\angle GBP=\angle RBG=45^\circ.
$$
Os ângulos $GRP$ e $GBP$ são inscritos e enxergam a mesma corda $GP$, então são iguais. Como $R,G,E$ estão na mesma reta e $G$ fica entre $R$ e $E$, também temos $\angle ERP=\angle GRP$. A afirmação está provada.

### Afirmação 2

$$
GP=GR.
$$

Os ângulos $RBG$ e $GBP$ são ambos iguais a $45^\circ$. No círculo que passa por $G,R,B,P$, eles são ângulos inscritos que correspondem, respectivamente, às cordas $RG$ e $GP$. Como os ângulos são iguais, as cordas também são iguais:
$$
\boxed{GP=GR.}
$$

### Afirmação 3

$$
GA=GE.
$$

Observe que $GA\perp GE$, pois $GA$ está sobre $AP$ e $GE$ é perpendicular a $AP$. Também $DE\perp DA$, porque $DE$ está sobre o lado $DC$ do quadrado. Assim,
$$
\angle EGA=\angle EDA=90^\circ,
$$
e o quadrilátero $EDAG$ é cíclico.

A diagonal $DB$ bissecta o ângulo reto em $D$, de modo que
$$
\angle EDG=\angle GDA=45^\circ.
$$
Como ângulos inscritos que enxergam a mesma corda são iguais, obtemos
$$
\angle EAG=\angle EDG=45^\circ
$$
e
$$
\angle GEA=\angle GDA=45^\circ.
$$
Logo, o triângulo $AGE$ é isósceles, e concluímos que
$$
\boxed{GA=GE.}
$$

### Afirmação 4

$$
GK=GR.
$$

Considere os triângulos $AGR$ e $EGP$. Pelas Afirmações 2 e 3,
$$
GA=GE\qquad\text{e}\qquad GR=GP.
$$
Além disso, $\angle AGR=\angle EGP$, pois são ângulos opostos pelo vértice. Portanto, os triângulos são congruentes pelo caso LAL, e
$$
AR=EP.
$$

Mas o enunciado nos dá $AK=PE$. Assim,
$$
AR=EP=AK,
$$
e o triângulo $KAR$ é isósceles, com $AR=AK$.

Como $R,G,K$ são colineares e $AG\perp GE$, a reta $AG$ é a altura traçada do vértice $A$ à base $KR$. Em um triângulo isósceles, essa altura também é mediana. Portanto, $G$ é o ponto médio de $KR$, e
$$
\boxed{GK=GR.}
$$

## Conclusão

Pelas Afirmações 2 e 4,
$$
GP=GR=GK.
$$
Como $GP\perp GK$, o triângulo $KGP$ é retângulo isósceles. Consequentemente,
$$
\angle PKG=45^\circ.
$$

Agora, $Q$ pertence ao segmento $KP$, enquanto $E,G,K$ são colineares e $K$ fica entre $G$ e $E$. Portanto, os raios $KQ$ e $KP$ coincidem, mas $KE$ e $KG$ são opostos. Assim,
$$
\angle EKQ=180^\circ-45^\circ=135^\circ.
$$

Por outro lado, $Q$ pertence à diagonal $AC$ e $E$ pertence ao lado $CD$. Como a diagonal de um quadrado bissecta seus ângulos retos,
$$
\angle QCE=\angle ACD=45^\circ.
$$

Logo,
$$
\angle EKQ+\angle QCE=135^\circ+45^\circ=180^\circ.
$$
Pelo critério dos ângulos opostos, o quadrilátero $EKQC$ é cíclico. Isso conclui a demonstração. $\square$

## O que vale guardar

A solução é uma boa amostra de como a geometria olímpica costuma funcionar: uma construção auxiliar pode revelar uma circunferência; essa circunferência transforma ângulos em igualdades de segmentos; e essas igualdades permitem reconhecer triângulos congruentes e isósceles.

O ponto mais importante não é decorar a sequência de afirmações, mas entender o papel de cada ferramenta:

1. Os ângulos retos permitem reconhecer os círculos $GRBP$ e $EDAG$.
2. Os ângulos inscritos fornecem $GP=GR$ e $GA=GE$.
3. A congruência de $AGR$ e $EGP$ fornece $AR=EP$.
4. A condição $AK=PE$ transforma essa igualdade em $AR=AK$, e o triângulo isósceles entrega $GK=GR$.
5. Por fim, dois ângulos suplementares mostram que $E,K,Q,C$ pertencem à mesma circunferência.

É esse encadeamento — e não uma fórmula isolada — que faz a prova funcionar.

Este é o primeiro texto do blog. Espero que seja o primeiro de muitos problemas, ideias e soluções que eu possa registrar por aqui.
