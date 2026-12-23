# Vitrine Allariz

Site de exposição dos calçados Petite Jolie que ficaram da loja Allariz. Não tem venda nem pagamento: a pessoa escolhe o número, vê os modelos e chama no WhatsApp ou no Instagram.

Para ver, abra `index.html` no navegador. Não precisa instalar nada.

## Colocar os sapatos

1. Em `fotos/`, crie uma pasta por modelo, com o nome neste formato: `Chinelo Bubble Rosa 35 36 38`.
2. Coloque as fotos dentro. A primeira, na ordem do nome do arquivo, é a capa.
3. Dê dois cliques em `Organizar fotos.bat` (precisa de Python).
4. Confira em `index.html` e faça o commit no GitHub Desktop.

Os exemplos somem quando entra o primeiro modelo real.

| Para | Escreva no nome da pasta |
|---|---|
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

Fontes: Schibsted Grotesk e Fondamento, ambas com licença SIL Open Font.
