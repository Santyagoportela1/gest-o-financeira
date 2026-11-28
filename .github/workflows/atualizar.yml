import json
import os
import time
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ARQUIVO_SAIDA = Path("data/indicadores.json")

SERIES_BCB = [
    {
        "id": "selic",
        "codigo": 432,
        "nome": "Selic (meta)",
        "unidade": "% a.a.",
        "fonte": "Banco Central do Brasil (SGS 432)",
        "frequencia": "diária",
        "casas": 2,
    },
    {
        "id": "ipca12m",
        "codigo": 13522,
        "nome": "IPCA acumulado em 12 meses",
        "unidade": "%",
        "fonte": "IBGE / BCB (SGS 13522)",
        "frequencia": "mensal",
        "casas": 2,
    },
    {
        "id": "ipcamensal",
        "codigo": 433,
        "nome": "IPCA mensal",
        "unidade": "%",
        "fonte": "IBGE / BCB (SGS 433)",
        "frequencia": "mensal",
        "casas": 2,
    },
    {
        "id": "dolar",
        "codigo": 1,
        "nome": "Dólar PTAX (venda)",
        "unidade": "R$",
        "fonte": "Banco Central do Brasil (SGS 1)",
        "frequencia": "diária",
        "casas": 4,
    },
    {
        "id": "desemprego",
        "codigo": 24369,
        "nome": "Taxa de desocupação",
        "unidade": "%",
        "fonte": "IBGE / PNAD Contínua (SGS 24369)",
        "frequencia": "trimestre móvel",
        "casas": 1,
    },
    {
        "id": "reservas",
        "codigo": 13621,
        "nome": "Reservas Internacionais (US$ milhões)",
        "unidade": "US$",
        "fonte": "Banco Central do Brasil (SGS 13621)",
        "frequencia": "diária",
        "casas": 0,
    },
    {
        "id": "pib12m",
        "codigo": 4382,
        "nome": "PIB acumulado 12m (R$ milhões)",
        "unidade": "R$",
        "fonte": "Banco Central do Brasil (SGS 4382)",
        "frequencia": "mensal",
        "casas": 0,
    },
    {
        "id": "pib_var",
        "codigo": 7326,
        "nome": "PIB (variação real anual)",
        "unidade": "%",
        "fonte": "IBGE / BCB (SGS 7326)",
        "frequencia": "anual",
        "casas": 2,
    },
    {
        "id": "pib_per_capita",
        "codigo": 21774,
        "nome": "PIB per capita (R$ correntes)",
        "unidade": "R$",
        "fonte": "IBGE / BCB (SGS 21774)",
        "frequencia": "anual",
        "casas": 2,
    },
]

ATIVOS_COINGECKO = [
    {
        "id": "bitcoin",
        "coin_id": "bitcoin",
        "nome": "Bitcoin (BTC)",
        "unidade": "R$",
        "fonte": "CoinGecko",
        "frequencia": "diária",
        "casas": 2,
        "categoria": "cripto",
    },
    {
        "id": "ethereum",
        "coin_id": "ethereum",
        "nome": "Ethereum (ETH)",
        "unidade": "R$",
        "fonte": "CoinGecko",
        "frequencia": "diária",
        "casas": 2,
        "categoria": "cripto",
    },
]


def requisitar_json(url, headers=None, tentativas=3):
    cabecalhos = {"User-Agent": "CulturaEconomicaPainel/1.0"}
    if headers:
        cabecalhos.update(headers)

    for tentativa in range(tentativas):
        try:
            req = urllib.request.Request(url, headers=cabecalhos)
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code == 429 and tentativa < tentativas - 1:
                time.sleep(15 * (tentativa + 1))
                continue
            raise
        except Exception:
            if tentativa < tentativas - 1:
                time.sleep(5 * (tentativa + 1))
                continue
            raise


def buscar_bcb(codigo):
    hoje = datetime.now(timezone.utc)
    inicio = hoje - timedelta(days=3652)
    dt_ini = inicio.strftime("%d/%m/%Y")
    dt_fim = hoje.strftime("%d/%m/%Y")
    url = (
        f"https://api.bcb.gov.br/dados/serie/bcdata.sgs.{codigo}/dados"
        f"?formato=json&dataInicial={dt_ini}&dataFinal={dt_fim}"
    )
    dados = requisitar_json(url)
    pontos = []
    for item in dados:
        dia, mes, ano = item["data"].split("/")
        iso = f"{ano}-{mes}-{dia}"
        valor = float(item["valor"].replace(",", "."))
        pontos.append([iso, valor])
    return pontos


def buscar_coingecko(coin_id):
    api_key = os.environ.get("COINGECKO_API_KEY", "").strip()
    headers = {"x-cg-demo-api-key": api_key} if api_key else {}
    url = (
        f"https://api.coingecko.com/api/v3/coins/{coin_id}/market_chart"
        "?vs_currency=brl&days=365&interval=daily"
    )
    dados = requisitar_json(url, headers=headers)
    por_dia = {}
    for ts_ms, preco in dados.get("prices", []):
        dt = datetime.fromtimestamp(ts_ms / 1000, tz=timezone.utc).strftime("%Y-%m-%d")
        por_dia[dt] = round(float(preco), 2)
    return [[data, valor] for data, valor in sorted(por_dia.items())]


def carregar_anterior():
    if ARQUIVO_SAIDA.exists():
        try:
            with ARQUIVO_SAIDA.open("r", encoding="utf-8") as f:
                dados = json.load(f)
                return {s["id"]: s for s in dados.get("series", [])}
        except Exception:
            return {}
    return {}


def main():
    anteriores = carregar_anterior()
    series_finais = []
    falhas = []

    for cfg in SERIES_BCB:
        serie = {k: v for k, v in cfg.items() if k != "codigo"}
        try:
            pontos = buscar_bcb(cfg["codigo"])
            if not pontos:
                raise ValueError("Série vazia")
            serie["pontos"] = pontos
            series_finais.append(serie)
        except Exception as e:
            print(f"[ERRO BCB] {cfg['nome']}: {e}")
            falhas.append(cfg["nome"])
            if cfg["id"] in anteriores:
                series_finais.append(anteriores[cfg["id"]])

    for idx, cfg in enumerate(ATIVOS_COINGECKO):
        if idx > 0:
            time.sleep(3)
        serie = {k: v for k, v in cfg.items() if k != "coin_id"}
        try:
            pontos = buscar_coingecko(cfg["coin_id"])
            if not pontos:
                raise ValueError("Série vazia")
            serie["pontos"] = pontos
            series_finais.append(serie)
        except Exception as e:
            print(f"[ERRO CoinGecko] {cfg['nome']}: {e}")
            falhas.append(cfg["nome"])
            if cfg["id"] in anteriores:
                series_finais.append(anteriores[cfg["id"]])

    ARQUIVO_SAIDA.parent.mkdir(parents=True, exist_ok=True)
    resultado = {
        "atualizado_em": datetime.now(timezone.utc).isoformat(),
        "falhas": falhas,
        "series": series_finais,
    }

    with ARQUIVO_SAIDA.open("w", encoding="utf-8") as f:
        json.dump(resultado, f, ensure_ascii=False, separators=(",", ":"))

    print(f"Concluído. Séries salvas: {len(series_finais)} | Falhas: {len(falhas)}")


if __name__ == "__main__":
    main()
