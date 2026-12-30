import csv
import json
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
PAUTAS_TXT = BASE_DIR / "data" / "pautas.txt"
PAUTAS_JSON = BASE_DIR / "data" / "pautas.json"
TEMPLATE_HTML = BASE_DIR / "src" / "template.html"
OUTPUT_HTML = BASE_DIR / "dist" / "painel_pautas.html"


def main():
    pautas = []
    with PAUTAS_TXT.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f, delimiter=";")
        for row in reader:
            # Ignora linhas vazias
            if not any(row.values()):
                continue
            limpo = {k.strip(): (v.strip() if v is not None else "") for k, v in row.items()}
            pautas.append(limpo)

    # 1. Salva o JSON (que também fica disponível no link raw do GitHub)
    PAUTAS_JSON.parent.mkdir(parents=True, exist_ok=True)
    PAUTAS_JSON.write_text(
        json.dumps(pautas, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    # 2. Gera o HTML self-contained injetando o JSON e a data/hora do build
    template = TEMPLATE_HTML.read_text(encoding="utf-8")
    agora = datetime.now().strftime("%d/%m/%Y %H:%M")

    html_final = template.replace(
        "/*__DADOS_JSON__*/[]",
        json.dumps(pautas, ensure_ascii=False),
    ).replace(
        "/*__DATA_BUILD__*/",
        agora,
    )

    OUTPUT_HTML.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_HTML.write_text(html_final, encoding="utf-8")

    print(f"OK! {len(pautas)} pautas processadas.")
    print(f"- JSON: {PAUTAS_JSON}")
    print(f"- HTML: {OUTPUT_HTML}")


if __name__ == "__main__":
    main()