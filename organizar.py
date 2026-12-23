"""Transforma as pastas de fotos/ no catálogo do site.

Uma pasta por modelo. O nome da pasta é a ficha do sapato:

    Chinelo Bubble Rosa 35 36 38
    Tênis Shoot Branco PJ7538 37 R$90
    Sapatilha Laço Preta 36 vendido

Gera imagens/produtos/ e js/catalogo.js. Pode rodar quantas vezes quiser.
"""
import json
import re
import shutil
import sys
import unicodedata
from pathlib import Path

try:
    from PIL import Image, ImageOps
except ImportError:
    sys.exit("Falta a biblioteca Pillow. Rode: py -m pip install pillow")

try:  # Fotos .heic de iPhone, opcional: py -m pip install pillow-heif
    from pillow_heif import register_heif_opener
    register_heif_opener()
except ImportError:
    pass

RAIZ = Path(__file__).resolve().parent
FOTOS = RAIZ / "fotos"
PRODUTOS = RAIZ / "imagens" / "produtos"
CATALOGO = RAIZ / "js" / "catalogo.js"
EXTENSOES = {".jpg", ".jpeg", ".png", ".webp", ".heic", ".heif"}
LADO_MAIOR = 1600
TIPOS = ["Chinelo", "Slide", "Sapatilha", "Rasteira", "Tamanco", "Babuche", "Tênis",
         "Sandália", "Bota", "Mule", "Papete", "Loafer", "Mocassim", "Scarpin"]


def simples(texto):
    sem_acento = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", sem_acento.lower()).strip("-")


def ler_nome(pasta):
    """'Tênis Shoot Branco PJ7538 37 R$90' -> dicionário do produto."""
    texto = unicodedata.normalize("NFC", pasta).replace("_", " ")
    texto, vendido = re.subn(r"\bvendid[oa]\b", " ", texto, flags=re.I)

    preco = re.search(r"R\$\s*(\d+(?:[.,]\d{2})?)", texto, re.I)
    if preco:
        texto = texto.replace(preco[0], " ")
    ref = re.search(r"\bPJ\s?\d{3,6}\w?\b", texto, re.I)
    if ref:
        texto = texto.replace(ref[0], " ")

    tamanhos = sorted({int(n) for n in re.findall(r"(?<!\d)(3[0-9]|4[0-4])(?!\d)", texto)})
    texto = re.sub(r"(?<!\d)(3[0-9]|4[0-4])(?!\d)", " ", texto)
    nome = re.sub(r"\s+", " ", re.sub(r"[,;]|\s-+(?=\s|$)|(?<=\s)-+", " ", texto)).strip(" -")
    primeira = simples(nome.split(" ")[0]).rstrip("s") if nome else ""
    tipo = next((t for t in TIPOS if simples(t).rstrip("s") == primeira), "Outros")
    nome = nome[:1].upper() + nome[1:]
    codigo = ref[0].upper().replace(" ", "") if ref else ""
    return {  # o id não leva números nem preço, para o link do modelo não mudar quando um par é vendido
        "id": simples(f"{nome} {codigo}"), "nome": nome, "tipo": tipo, "tamanhos": tamanhos,
        "preco": f"R$ {preco[1].replace('.', ',')}" if preco else "",
        "ref": codigo,
        "vendido": bool(vendido), "fotos": [],
    }


def ordem_natural(arquivo):
    return [int(p) if p.isdigit() else p.lower() for p in re.split(r"(\d+)", arquivo.name)]


def exportar(origem, destino):
    """Endireita, reduz e salva sem os metadados (a foto do celular guarda o GPS)."""
    with Image.open(origem) as img:
        img = ImageOps.exif_transpose(img).convert("RGB")
        img.thumbnail((LADO_MAIOR, LADO_MAIOR))
        img.info.clear()
        img.save(destino, "WEBP", quality=82, method=5)


def exemplos():
    base = [
        ("chinelo-rosa", "Chinelo Rosa", "Chinelo", [34, 35, 37]),
        ("sapatilha-preta", "Sapatilha Laço Preta", "Sapatilha", [35, 36, 38]),
        ("flatform-jeans", "Chinelo Flatform Jeans", "Chinelo", [36, 37]),
        ("slide-lilas", "Slide Lilás", "Slide", [34, 36, 39]),
        ("babuche-menta", "Babuche Menta", "Babuche", [35, 37, 38]),
        ("tenis-branco", "Tênis Branco", "Tênis", [36, 37, 38, 39]),
        ("cruzado-vermelho", "Slide Cruzado Vermelho", "Slide", [35, 36]),
        ("rasteira-caramelo", "Rasteira Caramelo", "Rasteira", [33, 34, 37]),
        ("flatform-preto", "Chinelo Flatform Preto", "Chinelo", [35, 38, 39]),
        ("sapatilha-nude", "Sapatilha Laço Nude", "Sapatilha", [33, 36, 37]),
    ]
    return [{"id": i, "nome": n, "tipo": t, "tamanhos": s, "preco": "", "ref": "", "vendido": False,
             "exemplo": True, "fotos": [f"imagens/exemplos/{i}.svg"]} for i, n, t, s in base]


def main():
    FOTOS.mkdir(exist_ok=True)
    produtos, avisos, usados = [], [], set()
    novo = PRODUTOS.with_name("produtos_novo")
    shutil.rmtree(novo, ignore_errors=True)
    novo.mkdir(parents=True)

    soltas = [a.name for a in FOTOS.iterdir() if a.is_file() and a.suffix.lower() in EXTENSOES]
    if soltas:
        avisos.append(f"{len(soltas)} foto(s) fora de pasta foram ignoradas. Crie uma pasta por modelo.")

    for pasta in sorted((p for p in FOTOS.iterdir() if p.is_dir()), key=ordem_natural):
        produto = ler_nome(pasta.name)
        if not produto["nome"]:
            avisos.append(f'"{pasta.name}": falta o nome do modelo.')
            continue
        if not produto["tamanhos"] and not produto["vendido"]:
            avisos.append(f'"{pasta.name}": sem número. Ele só aparece em "Todos".')
        raiz_id, copia = produto["id"], 2
        while produto["id"] in usados:
            produto["id"] = f"{raiz_id}-{copia}"
            copia += 1
        usados.add(produto["id"])

        arquivos = sorted((a for a in pasta.iterdir() if a.suffix.lower() in EXTENSOES), key=ordem_natural)
        for arquivo in arquivos:
            nome = f'{produto["id"]}-{len(produto["fotos"]) + 1}.webp'
            try:
                exportar(arquivo, novo / nome)
                produto["fotos"].append(f"imagens/produtos/{nome}")
            except Exception as erro:
                (novo / nome).unlink(missing_ok=True)
                avisos.append(f'"{pasta.name}/{arquivo.name}": não consegui abrir ({erro}).')
        if produto["fotos"]:
            produtos.append(produto)
        else:
            avisos.append(f'"{pasta.name}": sem foto, ficou fora do site.')

    shutil.rmtree(PRODUTOS, ignore_errors=True)
    novo.rename(PRODUTOS)
    lista = produtos or exemplos()
    CATALOGO.write_text("// Gerado por organizar.py. Não edite à mão.\nconst CATALOGO = "
                        + json.dumps(lista, ensure_ascii=False, indent=2) + ";\n", encoding="utf-8")

    if produtos:
        print(f"Pronto: {len(produtos)} modelo(s), {sum(len(p['fotos']) for p in produtos)} foto(s).")
    else:
        print("Nenhuma foto ainda. O site continua com os modelos de exemplo.")
    for aviso in avisos:
        print("Atenção:", aviso)


if __name__ == "__main__":
    main()
