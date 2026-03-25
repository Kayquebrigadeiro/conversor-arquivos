"""
main.py — Conversor de Arquivos
=================================
Autor: Kayque Moura Gregorio
Uso  : python main.py
"""

import os
import logging
from conversor import (
    excel_para_csv,
    csv_para_excel,
    json_para_csv,
    csv_para_json,
    excel_para_json,
    json_para_excel,
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)s  %(message)s",
    datefmt="%H:%M:%S",
)

CONVERSOES = {
    "1": ("Excel  → CSV",  excel_para_csv),
    "2": ("CSV    → Excel",csv_para_excel),
    "3": ("JSON   → CSV",  json_para_csv),
    "4": ("CSV    → JSON", csv_para_json),
    "5": ("Excel  → JSON", excel_para_json),
    "6": ("JSON   → Excel",json_para_excel),
}


def menu() -> None:
    print("\n" + "=" * 48)
    print("  📊 CONVERSOR DE ARQUIVOS — Kayque Gregorio")
    print("=" * 48)
    print("\n  Conversões disponíveis:\n")
    for k, (nome, _) in CONVERSOES.items():
        print(f"    [{k}] {nome}")
    print("\n    [0] Sair")

    while True:
        op = input("\n  Escolha uma opção: ").strip()
        if op == "0":
            print("\n  Até logo! 👋\n")
            exit(0)
        if op in CONVERSOES:
            break
        print("  Opção inválida. Tente novamente.")

    nome_conversao, funcao = CONVERSOES[op]
    print(f"\n  ✅ Modo: {nome_conversao}")

    # Caminho do arquivo de entrada
    while True:
        entrada = input("  Caminho do arquivo de entrada: ").strip().strip('"')
        if os.path.exists(entrada):
            break
        print(f"  ❌ Arquivo não encontrado: '{entrada}'. Tente novamente.")

    # Pasta de saída
    saida_dir = input("  Pasta de saída (Enter = mesma pasta do arquivo): ").strip() or os.path.dirname(entrada) or "."
    os.makedirs(saida_dir, exist_ok=True)

    # Executar conversão
    print()
    resultado = funcao(entrada, saida_dir)

    if resultado:
        print(f"\n  ✅ Arquivo gerado: {resultado}")
    else:
        print("\n  ❌ Falha na conversão. Verifique o arquivo e tente novamente.")

    # Converter outro?
    outro = input("\n  Deseja converter outro arquivo? (s/n): ").strip().lower()
    if outro == "s":
        menu()


if __name__ == "__main__":
    menu()
