# 📊 Conversor de Arquivos

Sistema em Python para converter arquivos entre os formatos **Excel, CSV e JSON** de forma simples e interativa pelo terminal.

Desenvolvido por **Kayque Moura Gregorio**.

---

## 🚀 Conversões suportadas

| De       | Para     |
|----------|----------|
| Excel    | CSV      |
| CSV      | Excel    |
| JSON     | CSV      |
| CSV      | JSON     |
| Excel    | JSON     |
| JSON     | Excel    |

---

## 🛠️ Tecnologias

| Biblioteca  | Uso                                         |
|-------------|---------------------------------------------|
| `pandas`    | Leitura, manipulação e escrita dos arquivos |
| `openpyxl`  | Leitura e geração de arquivos Excel (.xlsx) |

---

## ⚙️ Instalação e uso

```bash
# 1. Clone o repositório
git clone https://github.com/kayque-gregorio/conversor-arquivos.git
cd conversor-arquivos

# 2. Crie e ative um ambiente virtual
python -m venv venv
source venv/bin/activate      # Linux/Mac
venv\Scripts\activate         # Windows

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Execute
python main.py
```

---

## 🖥️ Exemplo de uso

```
================================================
  📊 CONVERSOR DE ARQUIVOS — Kayque Gregorio
================================================

  Conversões disponíveis:

    [1] Excel  → CSV
    [2] CSV    → Excel
    [3] JSON   → CSV
    [4] CSV    → JSON
    [5] Excel  → JSON
    [6] JSON   → Excel

    [0] Sair

  Escolha uma opção: 1
  ✅ Modo: Excel → CSV
  Caminho do arquivo de entrada: dados.xlsx
  Pasta de saída (Enter = mesma pasta): 

  ✅ Arquivo gerado: dados_20260325_103210.csv
```

---

## 📁 Estrutura do projeto

```
conversor_arquivos/
│
├── main.py          # Menu interativo e fluxo principal
├── conversor.py     # Funções de conversão com pandas
├── requirements.txt
└── README.md
```

---

## ✨ Destaques

- ✅ Detecta automaticamente abas em arquivos Excel com múltiplas planilhas
- ✅ Aceita JSON em formato de lista ou objeto único
- ✅ Ajusta colunas do Excel automaticamente
- ✅ Salva arquivos com timestamp para não sobrescrever originais
- ✅ Tratamento de erros com mensagens claras no terminal
- ✅ Permite converter vários arquivos em sequência sem reiniciar

---

## 👨‍💻 Autor

**Kayque Moura Gregorio**
[LinkedIn](https://www.linkedin.com/in/kayque-gregorio-b8a1133a4/)
