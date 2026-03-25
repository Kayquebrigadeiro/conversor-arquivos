"""
conversor.py — Funções de conversão entre formatos
====================================================
Formatos suportados: Excel (.xlsx), CSV, JSON
"""

import os
import json
import logging
import pandas as pd
from datetime import datetime

log = logging.getLogger(__name__)


def _nome_saida(entrada: str, nova_ext: str, saida_dir: str) -> str:
    """Gera o nome do arquivo de saída com timestamp."""
    base = os.path.splitext(os.path.basename(entrada))[0]
    ts   = datetime.now().strftime("%Y%m%d_%H%M%S")
    return os.path.join(saida_dir, f"{base}_{ts}{nova_ext}")


# ── Excel → CSV ───────────────────────────────────────────────────────────────

def excel_para_csv(entrada: str, saida_dir: str) -> str | None:
    try:
        log.info(f"Lendo Excel: {entrada}")
        xl = pd.ExcelFile(entrada)

        # Se tiver múltiplas abas, pergunta qual usar
        if len(xl.sheet_names) > 1:
            print(f"\n  Abas encontradas: {xl.sheet_names}")
            aba = input("  Qual aba converter? (Enter = primeira): ").strip() or xl.sheet_names[0]
        else:
            aba = xl.sheet_names[0]

        df     = pd.read_excel(entrada, sheet_name=aba)
        saida  = _nome_saida(entrada, ".csv", saida_dir)
        df.to_csv(saida, index=False, encoding="utf-8-sig")
        log.info(f"{len(df)} linhas convertidas.")
        return saida
    except Exception as e:
        log.error(f"Erro ao converter Excel → CSV: {e}")
        return None


# ── CSV → Excel ───────────────────────────────────────────────────────────────

def csv_para_excel(entrada: str, saida_dir: str) -> str | None:
    try:
        log.info(f"Lendo CSV: {entrada}")
        df    = pd.read_csv(entrada, encoding="utf-8-sig")
        saida = _nome_saida(entrada, ".xlsx", saida_dir)

        with pd.ExcelWriter(saida, engine="openpyxl") as writer:
            df.to_excel(writer, index=False, sheet_name="Dados")
            ws = writer.sheets["Dados"]

            # Ajusta largura das colunas automaticamente
            for col in ws.columns:
                max_len = max(len(str(c.value or "")) for c in col) + 2
                ws.column_dimensions[col[0].column_letter].width = min(max_len, 50)

        log.info(f"{len(df)} linhas convertidas.")
        return saida
    except Exception as e:
        log.error(f"Erro ao converter CSV → Excel: {e}")
        return None


# ── JSON → CSV ────────────────────────────────────────────────────────────────

def json_para_csv(entrada: str, saida_dir: str) -> str | None:
    try:
        log.info(f"Lendo JSON: {entrada}")
        with open(entrada, encoding="utf-8") as f:
            dados = json.load(f)

        # Aceita lista de objetos ou objeto único
        if isinstance(dados, dict):
            dados = [dados]

        df    = pd.json_normalize(dados)
        saida = _nome_saida(entrada, ".csv", saida_dir)
        df.to_csv(saida, index=False, encoding="utf-8-sig")
        log.info(f"{len(df)} registros convertidos.")
        return saida
    except Exception as e:
        log.error(f"Erro ao converter JSON → CSV: {e}")
        return None


# ── CSV → JSON ────────────────────────────────────────────────────────────────

def csv_para_json(entrada: str, saida_dir: str) -> str | None:
    try:
        log.info(f"Lendo CSV: {entrada}")
        df    = pd.read_csv(entrada, encoding="utf-8-sig")
        saida = _nome_saida(entrada, ".json", saida_dir)

        with open(saida, "w", encoding="utf-8") as f:
            json.dump(df.to_dict(orient="records"), f, ensure_ascii=False, indent=2)

        log.info(f"{len(df)} registros convertidos.")
        return saida
    except Exception as e:
        log.error(f"Erro ao converter CSV → JSON: {e}")
        return None


# ── Excel → JSON ──────────────────────────────────────────────────────────────

def excel_para_json(entrada: str, saida_dir: str) -> str | None:
    try:
        log.info(f"Lendo Excel: {entrada}")
        df    = pd.read_excel(entrada)
        saida = _nome_saida(entrada, ".json", saida_dir)

        with open(saida, "w", encoding="utf-8") as f:
            json.dump(df.to_dict(orient="records"), f, ensure_ascii=False, indent=2)

        log.info(f"{len(df)} registros convertidos.")
        return saida
    except Exception as e:
        log.error(f"Erro ao converter Excel → JSON: {e}")
        return None


# ── JSON → Excel ──────────────────────────────────────────────────────────────

def json_para_excel(entrada: str, saida_dir: str) -> str | None:
    try:
        log.info(f"Lendo JSON: {entrada}")
        with open(entrada, encoding="utf-8") as f:
            dados = json.load(f)

        if isinstance(dados, dict):
            dados = [dados]

        df    = pd.json_normalize(dados)
        saida = _nome_saida(entrada, ".xlsx", saida_dir)

        with pd.ExcelWriter(saida, engine="openpyxl") as writer:
            df.to_excel(writer, index=False, sheet_name="Dados")
            ws = writer.sheets["Dados"]
            for col in ws.columns:
                max_len = max(len(str(c.value or "")) for c in col) + 2
                ws.column_dimensions[col[0].column_letter].width = min(max_len, 50)

        log.info(f"{len(df)} registros convertidos.")
        return saida
    except Exception as e:
        log.error(f"Erro ao converter JSON → Excel: {e}")
        return None
