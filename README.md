# Vitrine Allariz

Site de exposição dos calçados Petite Jolie que ficaram da loja Allariz. Não tem venda nem pagamento: a pessoa escolhe o número, vê os modelos e chama no WhatsApp ou no Instagram.

Para ver, abra `index.html` no navegador. Não precisa instalar nada.

## Colocar os sapatos

1. Jogue as fotos de um sapato em `fotos/`.
2. Selecione todas, aperte F2, escreva o nome e os números e dê Enter: `Chinelo Bubble Rosa 35 36 38`. O Windows numera as fotos sozinho e o organizador entende que são do mesmo sapato.
3. Repita com os outros e dê dois cliques em `Organizar fotos.bat` (precisa de Python). Ele mostra o que entendeu e abre o site.
4. Faça o commit e o push no GitHub Desktop.

Também funciona com uma pasta por sapato, com o mesmo nome. A primeira foto é a capa. Os exemplos somem quando entra o primeiro modelo real.

Não quer renomear? Jogue as fotos em `fotos/`, abra este projeto no Antigravity e peça: "organize as fotos novas". As instruções para a IA estão em `AGENTS.md`.

| Para | Escreva no nome |
|---|---|
| Vários números | `35 36 38` ou `35 ao 38` |
| Mostrar preço | `R$90` |
| Mostrar referência | `PJ7538` |
| Marcar como vendido | `vendido` |
| Tirar um número | apague o número |

As fotos originais não vão para o GitHub, porque guardam o GPS de onde foram tiradas. Mantenha uma cópia delas. O organizador gera versões leves e sem esses dados em `imagens/produtos/`.

## Contato

Coloque o WhatsApp em `js/config.js`. Sem ele, os botões abrem o Instagram.

## Arquivos

| Arquivo | Função |
|---|---|
| `index.html`, `css/`, `js/site.js` | o site |
| `js/config.js` | WhatsApp e Instagram |
| `js/catalogo.js` | lista de modelos, gerada pelo organizador |
| `organizar.py` | lê `fotos/` e monta o catálogo |
| `ferramentas/desenhar_exemplos.py` | desenha as ilustrações de exemplo |
| `imagens/compartilhar.png` | imagem que aparece ao mandar o link no WhatsApp |
| `AGENTS.md` | instruções para a IA que cuidar do projeto |

Fontes: Schibsted Grotesk e Fondamento, ambas com licença SIL Open Font.
