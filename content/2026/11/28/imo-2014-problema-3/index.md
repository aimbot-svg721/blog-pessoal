+++
title = "IMO 2014, Problema 3: uma tangência escondida nas coordenadas"
slug = "imo-2014-problema-3"
type = "posts"
date = "2026-11-28T17:00:00-03:00"
draft = false
translationKey = "imo-2014-problema-3"
description = "Uma solução coordenada para o terceiro problema da IMO 2014, com determinantes, relações algébricas e uma circunferência que revela a tangência."
categories = ["geometria"]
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
title = "Discussão de soluções para o Problema 3 da IMO 2014"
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

O terceiro problema da IMO 2014 é um daqueles enunciados em que a conclusão parece estar muito distante das hipóteses. Temos um quadrilátero convexo, duas condições envolvendo diferenças de ângulos e alguns pontos sobre os lados. O que precisamos provar, no fim, é uma tangência.

A ideia desta solução é escolher coordenadas que respeitem a configuração desde o começo. As condições angulares vão se transformar em duas equações quadráticas; uma combinação simples entre elas produzirá a identidade que procuramos.

## O problema

Seja $ABCD$ um quadrilátero convexo com
$$
\angle ABC=\angle CDA=90^\circ.
$$
Seja $H$ o pé da perpendicular traçada de $A$ à reta $BD$. Escolhem-se $S\in AB$ e $T\in AD$ de modo que $H$ esteja no interior do triângulo $SCT$ e
$$
\angle CHS-\angle CSB=90^\circ,
\qquad
\angle THC-\angle DTC=90^\circ.
$$
Prove que a reta $BD$ é tangente à circunferência circunscrita ao triângulo $TSH$.

O enunciado é o IMO 2014/3; a página oficial reúne os problemas daquela edição {{< cite "imo-2014" >}}. Também deixo a [discussão da comunidade do AoPS](https://artofproblemsolving.com/community/c6h596927p3542092) indicada entre as referências {{< cite "aops-discussion" >}}, pois comparar abordagens é uma parte valiosa do estudo de um problema olímpico.

## 1. Escolha de coordenadas

Como $H$ está no interior de $SCT$, e esse triângulo está contido no quadrilátero, $H$ está no interior de $ABCD$. Em particular, $H$ fica entre $B$ e $D$.

Podemos aplicar uma semelhança para tomar $AH=1$ e escolher os eixos de modo que $BD$ seja o eixo horizontal. Assim, escrevemos
$$
H=(0,0),\qquad A=(0,1),\qquad
B=(-b,0),\qquad D=(d,0),
$$
com $b,d>0$.

As duas perpendicularidades do enunciado determinam $C$. De fato, as retas $BC$ e $DC$ têm equações
$$
y=-b(x+b),\qquad y=d(x-d),
$$
respectivamente. Sua interseção é
$$
C=(d-b,-bd).
$$

Agora parametrizamos os pontos $S$ e $T$ nos lados:
$$
S=(-bu,1-u),\qquad T=(dv,1-v),
$$
onde $0\leq u,v<1$. Os extremos $S=B$ e $T=D$ não podem ocorrer, pois tornariam indefinidos ângulos do enunciado. É possível que $S=A$ ou $T=A$, mas não ambos: nesse último caso o triângulo $SCT$ seria degenerado.

## 2. Traduzindo as condições angulares

Para escrever as contas de maneira compacta, usaremos o determinante orientado.

{{< definition id="determinante-orientado" title="Determinante de dois vetores do plano" >}}
Se $X=(x_1,y_1)$ e $Y=(x_2,y_2)$, definimos
$$
[X,Y]=x_1y_2-y_1x_2.
$$
Também escreveremos $X\cdot Y=x_1x_2+y_1y_2$ para o produto escalar.
{{< /definition >}}

O determinante registra a orientação e a área orientada do paralelogramo formado pelos vetores. Em particular, quando o ângulo entre $X$ e $Y$ está no intervalo adequado, a razão
$$
\frac{X\cdot Y}{[X,Y]}
$$
é a cotangente desse ângulo. O fato de $H$ estar estritamente no interior de $SCT$ garante os sinais necessários nas razões que aparecerão abaixo. Usaremos essa notação na demonstração do {{< mathref id="determinante-orientado" >}}.

Defina
$$
L=b^2+d^2+b^2d^2.
$$

{{< lemma id="relacoes-uv" title="As duas equações dos parâmetros" >}}
As condições angulares do problema implicam
$$
b^2u^2-Lu+d^2=0, \tag{1}
$$
e
$$
d^2v^2-Lv+b^2=0. \tag{2}
$$
{{< /lemma >}}

{{< proof >}}
Comecemos pelo triângulo retângulo $SBC$. Como $BC\perp AB$,
$$
\tan\angle CSB=\frac{BC}{BS}
=\frac{d\sqrt{1+b^2}}{(1-u)\sqrt{1+b^2}}
=\frac{d}{1-u}.
$$
Por outro lado, usando as coordenadas,
$$
C\cdot S=b^2u-bd,
\qquad
[S,C]=b^2du-(d-b)(1-u).
$$
Como $H$ está no interior de $SCT$, temos $[S,C]>0$. A primeira condição angular dá
$$
\frac{C\cdot S}{[S,C]}
=\cot\angle CHS
=-\tan\angle CSB
=-\frac{d}{1-u}.
$$
Substituindo as expressões do produto escalar e do determinante e simplificando, obtemos
$$
(b^2u-d^2)(1-u)+b^2d^2u=0,
$$
que é exatamente (1).

O segundo ângulo é tratado da mesma maneira. No triângulo retângulo $TDC$,
$$
\tan\angle DTC=\frac{DC}{DT}
=\frac{b}{1-v}.
$$
As coordenadas fornecem
$$
C\cdot T=d^2v-bd,
\qquad
[C,T]=bd^2v+(d-b)(1-v).
$$
A segunda condição angular, portanto, resulta em
$$
\frac{C\cdot T}{[C,T]}
=-\tan\angle DTC
=-\frac{b}{1-v}.
$$
Após simplificar, chegamos a
$$
d^2v^2-Lv+b^2=0,
$$
isto é, (2).
{{< /proof >}}

## 3. A identidade que conecta os parâmetros

As equações do {{< mathref id="relacoes-uv" >}} parecem quase simétricas. O ponto decisivo é combiná-las de modo que os termos com $L$ desapareçam.

Multiplicando (1) por $v$ e (2) por $u$, e subtraindo uma da outra, encontramos
$$
(uv-1)(b^2u-d^2v)=0.
$$
Como $0\leq u,v<1$, temos $uv<1$. Logo,
$$
b^2u=d^2v. \tag{3}
$$

Substituindo essa relação em (1), obtemos
$$
\begin{aligned}
d^2(1-u)(1-v)
&=d^2-(b^2+d^2)u+b^2u^2\\
&=b^2d^2u.
\end{aligned}
$$
Dividindo por $d^2>0$ e usando (3), concluímos:

{{< proposition id="identidade-chave" title="Identidade fundamental" >}}
$$
(1-u)(1-v)=b^2u=d^2v.
$$
{{< /proposition >}}

Essa é a passagem que torna a escolha de coordenadas realmente útil. Até aqui, as hipóteses angulares produziram equações; agora elas nos dão uma relação direta entre as distâncias de $S$ e $T$ a $H$.

## 4. Encontrando a circunferência

A {{< mathref id="identidade-chave" >}} permite calcular diretamente os quadrados das distâncias de $S$ e $T$ à origem. Vamos calcular os quadrados das distâncias de $S$ e $T$ à origem. Pela identidade anterior,
$$
\begin{aligned}
HS^2
&=b^2u^2+(1-u)^2\\
&=u(1-u)(1-v)+(1-u)^2\\
&=(1-u)(1-uv).
\end{aligned}
$$
Analogamente,
$$
HT^2=(1-v)(1-uv).
$$

Como as coordenadas verticais de $S$ e $T$ são, respectivamente, $1-u$ e $1-v$, as duas igualdades podem ser reunidas em uma única equação.

{{< theorem id="equacao-circunferencia" title="Equação da circunferência de H, S e T" >}}
Os três pontos $H,S,T$ pertencem à circunferência
$$
x^2+y^2=(1-uv)y.
$$
Seu centro é
$$
O=\left(0,\frac{1-uv}{2}\right).
$$
{{< /theorem >}}

{{< proof >}}
Para $S$, a igualdade $HS^2=(1-u)(1-uv)$ significa exatamente que
$$
x_S^2+y_S^2=(1-uv)y_S.
$$
O mesmo vale para $T$, pois $HT^2=(1-v)(1-uv)$ e $y_T=1-v$. A origem $H=(0,0)$ também satisfaz a equação.

Completando o quadrado,
$$
x^2+\left(y-\frac{1-uv}{2}\right)^2
=\left(\frac{1-uv}{2}\right)^2.
$$
Como $uv<1$, o raio é positivo. Portanto, essa equação representa uma circunferência não degenerada. Além disso, $H,S,T$ não são colineares, pois $H$ está no interior de $SCT$; assim, ela é precisamente a circunferência circunscrita a $TSH$.
{{< /proof >}}

## 5. A tangência

A equação obtida no {{< mathref id="equacao-circunferencia" >}} já determina a posição do centro. Podemos, então, concluir:

{{< corollary id="tangencia-bd" title="A reta BD é tangente em H" >}}
A reta $BD$ é tangente à circunferência circunscrita ao triângulo $TSH$ no ponto $H$.
{{< /corollary >}}

{{< proof >}}
O centro $O$ da circunferência tem coordenadas
$$
O=\left(0,\frac{1-uv}{2}\right).
$$
Logo, o raio $OH$ é vertical. Já $BD$ é o eixo horizontal, pois $B=(-b,0)$, $D=(d,0)$ e $H=(0,0)$. Portanto, $OH\perp BD$.

Uma reta perpendicular ao raio no ponto da circunferência é a tangente nesse ponto. Concluímos que $BD$ é tangente à circunferência em $H$.
{{< /proof >}}

A conclusão estava escondida na posição do centro: depois de encontrar a circunferência, a tangência deixa de ser uma conta adicional. Ela é consequência imediata de o centro estar sobre a perpendicular a $BD$ que passa por $H$.

## Observações sobre a solução

O aspecto mais delicado não é a expansão algébrica, mas a escolha de parâmetros e o controle dos sinais nas relações trigonométricas. Em problemas com diferenças de ângulos, trocar uma cotangente por uma tangente sem justificar a orientação pode produzir uma equação com sinal errado.

Também vale observar o papel da hipótese $H\in\operatorname{int}(SCT)$. Ela não é decorativa: garante que $H$ está entre $B$ e $D$, impede a degeneração de $S,H,T$ e fixa os sinais dos determinantes usados na demonstração.

Para comparar esta abordagem com outras, consulte a discussão indicada no AoPS {{< cite "aops-discussion" >}} e a solução coordenada do EulerSolve {{< cite "eulersolve" >}}. Esta última informa que sua solução foi conferida com as soluções oficiais da shortlist. A página oficial da IMO disponibiliza os problemas e os arquivos da edição de 2014 {{< cite "imo-2014" >}}.

Por fim, uma nota sobre a escrita: *The OTIS Excerpts*, de Evan Chen, dedica seu primeiro capítulo a observações sobre demonstrações e estilo matemático. Não é uma referência de geometria — o próprio livro deixa claro que esse assunto fica fora de seu escopo —, mas é uma boa referência para pensar sobre o nível de detalhe que uma solução deve apresentar {{< cite "otis-excerpts" >}}. Neste texto, tentei deixar explícitas as passagens em que as hipóteses geométricas entram nas contas, em vez de esconder tudo sob a expressão “após simplificar”.

{{< bibliography >}}
