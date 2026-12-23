# Vitrine Allariz

Site estático em português, sem instalação nem build. Leia o `README.md` para a estrutura.

## Quando houver fotos novas em `fotos/`

Quem cuida do site costuma soltar as fotos do celular sem renomear. Organize assim:

1. Abra e olhe cada foto que ainda tem nome de câmera (`IMG_1234.jpg`, `WhatsApp Image...`).
2. Junte as que mostram o mesmo sapato, na mesma cor.
3. Crie uma pasta por modelo dentro de `fotos/`, com tipo, nome e cor: `Chinelo Bubble Rosa 35 36 38`. Mova as fotos para lá e deixe como primeira, na ordem do nome, a que mostra melhor o par.
4. Use só o que dá para ler na foto, na sola ou na etiqueta. Número, preço e referência que não aparecem: pergunte. Nunca invente.
5. Rode `py organizar.py`, resolva os avisos e confira `index.html` no celular e no computador.

Não apague as fotos originais: elas não vão para o GitHub e podem ser a única cópia.

## Regras

- `js/catalogo.js` e `imagens/produtos/` são gerados. Mude o nome em `fotos/`, não esses arquivos.
- `main` é o que está no ar, em https://joaovyc.github.io/allariz/.
- O site não vende nada. Não inclua carrinho nem pagamento.
