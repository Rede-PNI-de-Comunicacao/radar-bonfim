#!/usr/bin/env python3
"""Verifica se a Câmara de Senhor do Bonfim publicou pauta/resumo novo.

Consulta a API pública do WordPress da Câmara procurando publicações
recentes de Expediente/Ordem do Dia e resumos de sessões. Imprime, uma
por linha, as URLs encontradas nos últimos dias. Não altera o site:
quem decide incorporar é a revisão humana/editorial.
"""
import json
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone

BASE = "https://www.camarasenhordobonfim.ba.gov.br/wp-json/wp/v2/posts"
TERMOS = ["expediente e ordem do dia", "sessão ordinária", "resumo das sessões"]


def buscar(termo, desde):
    params = urllib.parse.urlencode(
        {
            "search": termo,
            "after": desde.isoformat(),
            "per_page": 20,
            "_fields": "date,link,title",
        }
    )
    req = urllib.request.Request(
        f"{BASE}?{params}",
        headers={"User-Agent": "RadarBonfim/1.0 (+https://github.com/Rede-PNI-de-Comunicacao/radar-bonfim)"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main():
    desde = datetime.now(timezone.utc) - timedelta(days=3)
    encontrados = {}
    for termo in TERMOS:
        try:
            for post in buscar(termo, desde):
                encontrados[post["link"]] = post
        except Exception as exc:  # coleta falhou: não inventa novidade
            print(f"erro ao buscar '{termo}': {exc}", file=sys.stderr)
    for link in sorted(encontrados):
        post = encontrados[link]
        titulo = post.get("title", {}).get("rendered", "").strip()
        print(f"{post.get('date', '')} | {titulo} | {link}")


if __name__ == "__main__":
    main()
