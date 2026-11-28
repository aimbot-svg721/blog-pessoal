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
