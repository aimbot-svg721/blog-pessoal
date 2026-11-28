# Escrevendo e mantendo o GuiOnMaths

## Criar um artigo

```bash
ruby scripts/new_post.rb "Título em português"
```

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

```bash
ruby scripts/tag_catalog.rb --check
ruby tests/tag_catalog.test.rb
ruby tests/new_post.test.rb
hugo --gc --minify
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
