"""Transforma o que está em fotos/ no catálogo do site.

O nome é a ficha do sapato, seja de uma pasta com várias fotos ou de uma foto solta:

    Chinelo Bubble Rosa 35 36 38
    Tênis Shoot Branco PJ7538 35 ao 38 R$90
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
    register_heif_opener = None

RAIZ = Path(__file__).resolve().parent
FOTOS = RAIZ / "fotos"
PRODUTOS = RAIZ / "imagens" / "produtos"
CATALOGO = RAIZ / "js" / "catalogo.js"
EXTENSOES = {".jpg", ".jpeg", ".png", ".webp", ".heic", ".heif"}
LADO_MAIOR = 1600
TIPOS = ["Chinelo", "Slide", "Sapatilha", "Rasteira", "Tamanco", "Babuche", "Tênis",
         "Sandália", "Bota", "Mule", "Papete", "Loafer", "Mocassim", "Scarpin"]

NUM = r"(?:3[0-9]|4[0-4])"
FAIXA = r"\s*(?:ao?|até)\s*"
# Um trecho de numeração: "35 36 38", "tam 35/36", "nº 34 e 35", "35 ao 38".
NUMERACAO = re.compile(
    rf"(?:(?<!\w)(?:tam(?:anho)?s?|n[uú]m(?:ero)?s?|numeração|n[ºo°]?)[\s.:]*)?"
    rf"(?<!\d){NUM}(?:(?:{FAIXA}|\s*[,;/e-]\s*|\s+){NUM})*(?!\d)", re.I)
# Nome que a câmera ou o WhatsApp dão sozinhos: não diz qual é o sapato.
NOME_DE_CAMERA = re.compile(r"img|dsc|pxl|whatsapp|image|foto|photo|screenshot|captura|\d{8}|[\d\W_]+$", re.I)


def simples(texto):
    sem_acento = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", sem_acento.lower()).strip("-")


def ler_nome(pasta):
    """'Tênis Shoot Branco PJ7538 35 ao 38 R$90' -> dicionário do produto."""
    texto = unicodedata.normalize("NFC", pasta).replace("_", " ")
    texto, vendido = re.subn(r"\bvendid[oa]\b", " ", texto, flags=re.I)

    preco = re.search(r"R\$\s*(\d+(?:[.,]\d{2})?)(?:\s*reais\b)?|(?<!\d)(\d+(?:[.,]\d{2})?)\s*reais\b", texto, re.I)
    valor = (preco[1] or preco[2]).replace(".", ",") if preco else ""
    if preco:
        texto = texto.replace(preco[0], " ")
    ref = re.search(r"\bPJ\s?\d{3,6}\w?\b", texto, re.I)
    if ref:
        texto = texto.replace(ref[0], " ")

    tamanhos = set()
    for trecho in NUMERACAO.findall(texto):
        tamanhos.update(int(n) for n in re.findall(NUM, trecho))
        for de, ate in re.findall(rf"({NUM}){FAIXA}({NUM})", trecho, re.I):
            tamanhos.update(range(int(de), int(ate) + 1))
    texto = NUMERACAO.sub(" ", texto)
    nome = re.sub(r"\s+", " ", re.sub(r"[,;]|\s-+(?=\s|$)|(?<=\s)-+", " ", texto)).strip(" -")
    primeira = simples(nome.split(" ")[0]).rstrip("s") if nome else ""
    tipo = next((t for t in TIPOS if simples(t).rstrip("s") == primeira), "Outros")
    if tipo != "Outros" and simples(nome.split(" ")[0]) == simples(tipo):
        nome = " ".join([tipo, *nome.split(" ")[1:]])  # "tenis" vira "Tênis"
    nome = nome[:1].upper() + nome[1:]
    codigo = ref[0].upper().replace(" ", "") if ref else ""
    return {  # o id não leva números nem preço, para o link do modelo não mudar quando um par é vendido
        "id": simples(f"{nome} {codigo}"), "nome": nome, "tipo": tipo, "tamanhos": sorted(tamanhos),
        "preco": f"R$ {valor}" if valor else "",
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


def separar():
    """Lista (nome da ficha, fotos) de cada modelo e as fotos que ninguém nomeou."""
    fotos = lambda onde: sorted((a for a in onde.iterdir() if a.is_file() and a.suffix.lower() in EXTENSOES), key=ordem_natural)
    modelos = [(p.name, fotos(p)) for p in FOTOS.iterdir() if p.is_dir()]
    soltas, sem_nome = {}, []
    for foto in fotos(FOTOS):
        # O Windows renomeia várias de uma vez como "Chinelo Rosa 35 (1)", "(2)"...
        nome = re.sub(r"\s*\(\d+\)$", "", foto.stem).strip()
        if NOME_DE_CAMERA.match(nome):
            sem_nome.append(foto.name)
        else:
            soltas.setdefault(nome, []).append(foto)
    modelos += soltas.items()
    return sorted(modelos, key=lambda m: simples(m[0])), sem_nome


def main():
    FOTOS.mkdir(exist_ok=True)
    produtos, avisos, usados = [], [], set()
    modelos, sem_nome = separar()
    if not any(fotos for _, fotos in modelos) and CATALOGO.exists() and "imagens/produtos/" in CATALOGO.read_text(encoding="utf-8"):
        sys.exit("A pasta fotos/ não tem foto de nenhum modelo, mas o site já tem sapatos. Não mudei nada.\n"
                 "As fotos originais não vão para o GitHub: copie de volta para fotos/ e rode de novo.")
    novo = PRODUTOS.with_name("produtos_novo")
    shutil.rmtree(novo, ignore_errors=True)
    novo.mkdir(parents=True)

    if sem_nome:
        avisos.append(f"{len(sem_nome)} foto(s) ainda com o nome da câmera ficaram de fora ({', '.join(sem_nome[:3])}"
                      f"{'...' if len(sem_nome) > 3 else ''}). Renomeie com o nome e os números do sapato.")

    for ficha, arquivos in modelos:
        produto = ler_nome(ficha)
        if not produto["nome"]:
            avisos.append(f'"{ficha}": falta o nome do modelo.')
            continue
        if not produto["tamanhos"] and not produto["vendido"]:
            avisos.append(f'"{ficha}": sem número. Ele só aparece quando ninguém escolheu um número.')
        raiz_id, copia = produto["id"], 2
        while produto["id"] in usados:
            produto["id"] = f"{raiz_id}-{copia}"
            copia += 1
        usados.add(produto["id"])

        for arquivo in arquivos:
            nome = f'{produto["id"]}-{len(produto["fotos"]) + 1}.webp'
            try:
                exportar(arquivo, novo / nome)
                produto["fotos"].append(f"imagens/produtos/{nome}")
            except Exception as erro:
                (novo / nome).unlink(missing_ok=True)
                dica = "falta o pillow-heif" if arquivo.suffix.lower() in {".heic", ".heif"} and not register_heif_opener else erro
                avisos.append(f'"{ficha}", foto {arquivo.name}: não consegui abrir ({dica}).')
        if produto["fotos"]:
            produtos.append(produto)
        else:
            avisos.append(f'"{ficha}": sem foto, ficou fora do site.')

    shutil.rmtree(PRODUTOS, ignore_errors=True)
    novo.rename(PRODUTOS)
    lista = produtos or exemplos()
    CATALOGO.write_text("// Gerado por organizar.py. Não edite à mão.\nconst CATALOGO = "
                        + json.dumps(lista, ensure_ascii=False, indent=2) + ";\n", encoding="utf-8")

    if produtos:
        for p in produtos:
            situacao = "vendido" if p["vendido"] else ", ".join(map(str, p["tamanhos"])) or "sem número"
            print(f"  {p['nome']}: {situacao}{', ' + p['preco'] if p['preco'] else ''} ({len(p['fotos'])} foto(s))")
        print(f"\nPronto: {len(produtos)} modelo(s), {sum(len(p['fotos']) for p in produtos)} foto(s).")
    else:
        print("Nenhuma foto ainda. O site continua com os modelos de exemplo.")
    for aviso in avisos:
        print("Atenção:", aviso)


if __name__ == "__main__":
    main()
