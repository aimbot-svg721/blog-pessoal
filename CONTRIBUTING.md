# Escrevendo e mantendo o GuiOnMaths

## Criar um artigo

```bash
ruby scripts/new_post.rb "Título em português"
```

Para anexar uma lista ou solução já escrita em PDF, use o mesmo gerador na raiz do projeto. Ele cria a pasta por data, copia o arquivo e inclui o link no rascunho.

```bash
ruby scripts/new_post.rb "Lista de geometria" --pdf "/caminho/lista.pdf"
```

Preencha a descrição, a categoria e as tags no arquivo criado, substitua o texto de exemplo e marque `draft = false` quando quiser publicar. Ao integrar o artigo à branch `main`, o GitHub Pages atualiza o site.

Para criar também o arquivo de tradução:

```bash
ruby scripts/new_post.rb "Título em português" --english-title "English title"
```

Use `--date YYYY-MM-DD` para definir a data. O gerador cria `content/AAAA/MM/DD/slug/index.md` e, quando solicitado, `index.en.md`. Ambos compartilham o mesmo `translationKey`. Os arquivos começam com `draft = true` para evitar publicação acidental.

## Descrição, categorias e tags

Preencha uma descrição concreta em cada idioma, escolha uma categoria existente e consulte a taxonomia antes de adicionar tags:

```bash
ruby scripts/tag_catalog.rb --search "assunto do artigo"
ruby scripts/tag_catalog.rb --check
```

A taxonomia PT/EN fica em `data/tag_taxonomy.yml`; `TAGGING.md` é o catálogo legível. Ao alterar a taxonomia, atualize o catálogo e valide os artigos.

## Checklist editorial

- [ ] O argumento e os cálculos foram revisados.
- [ ] A descrição resume o artigo final em cada idioma.
- [ ] Traduções foram revisadas, não apenas geradas.
- [ ] Categorias e tags são precisas e não redundantes.
- [ ] Fórmulas, imagens e links foram conferidos.
- [ ] `translationKey` coincide entre traduções.
- [ ] `draft = false` somente após a revisão.
- [ ] Build e testes passam.

## Testes locais

Na raiz do projeto, use a mesma versão do Hugo Extended configurada no workflow, Ruby, Python 3.11 ou superior e Node.js.

```bash
ruby scripts/tag_catalog.rb --check
ruby tests/tag_catalog.test.rb
ruby tests/new_post.test.rb
hugo --gc --minify
python3 scripts/content_integrity.py
python3 scripts/math_content_integrity.py
python3 scripts/math_content_integrity.py tests/fixtures/math-content
python3 scripts/verify_site.py
node --check assets/js/search.js
node --test tests/search.test.js
```

## Figuras, código e demonstrações

### Figuras com legenda

Coloque imagens publicadas em `static/images/` e use o shortcode:

```text
{{</* figure src="images/diagrama.png" alt="Triângulo ABC com suas medianas" caption="Construção auxiliar usada na demonstração." credit="Figura do autor" */>}}
```

- Escreva um texto alternativo que descreva a informação visual.
- Use a legenda para explicar o papel da figura, não apenas repetir o nome do arquivo.
- Informe a origem quando a figura não for sua.
- Para diagramas Asymptote, exporte SVG ou PDF rasterizado de boa qualidade e teste no tema claro e escuro. Se precisar de versões diferentes por tema, continue usando `theme-figure`.

### Blocos de código

Use cercas Markdown com o nome da linguagem para ativar realce e o botão de cópia:

````markdown
```python
def divisores(n):
    return [d for d in range(1, n + 1) if n % d == 0]
```
````

Prefira exemplos curtos que ajudem a reproduzir um cálculo ou experimento. Explique no texto o que o código demonstra e quais são suas limitações.

### Fórmulas e demonstrações

- Use `$...$` para fórmulas em linha e `$$...$$` para fórmulas destacadas.
- Evite colocar uma demonstração inteira em uma única fórmula: quebre os passos e explique as transições.
- Use títulos descritivos para seções; o índice também renderiza expressões matemáticas quando elas aparecem nos títulos.


## Ambientes matemáticos, referências e referências cruzadas

Use os shortcodes em sintaxe de bloco (com sinais angulares) e o conteúdo interno é convertido em Markdown pelo próprio shortcode:

```text
{{< definition id="natural-numbers" title="Objeto básico"  >}}
Uma definição pode conter texto, listas e fórmulas como $\mathbb{N}$.
{{< /definition  >}}

{{< theorem id="sum-even" title="Soma de pares"  >}}
A soma de dois números pares é par.
{{< /theorem  >}}

{{< proof  >}}
Escreva os números como $2a$ e $2b$. A soma é $2(a+b)$.
{{< /proof  >}}
```

Os ambientes disponíveis são definition, theorem, lemma, proposition, corollary e proof. Os cinco primeiros recebem numeração independente por artigo e aceitam id e title; a demonstração não é numerada. Dê um id curto, único e estável sempre que quiser apontar para um ambiente.

Para ligar uma passagem a um resultado, use:

```text
Como vemos em {{< mathref id="sum-even" label="Teorema da soma de pares" >}}, ...
```

Quando o resultado já apareceu antes, o rótulo é recuperado automaticamente. Para referências a um resultado que aparece depois, informe label explicitamente; o destino continua sendo validado no CI.

### Bibliografia

Cadastre as fontes no front matter TOML do artigo, com uma chave estável por referência:

```toml
[[references]]
key = "euclid-elements"
author = "Euclid"
title = "Elements"
year = "c. 300 BCE"
publisher = "Nome da edição consultada"
url = "https://example.org/..."
```

Cite a chave no corpo e coloque o shortcode da bibliografia no ponto em que a lista deve aparecer:

```text
A fonte é discutida em {{< cite "euclid-elements" >}}.

{{< bibliography >}}
```

A numeração é gerada pela ordem das entradas em references. O CI verifica chaves repetidas, citações sem fonte, ausência da lista bibliográfica e destinos internos inexistentes. Registre a edição efetivamente consultada e prefira URLs estáveis; não invente dados editoriais para completar uma referência.
