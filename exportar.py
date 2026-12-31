from datetime import date
from openpyxl import Workbook
from openpyxl.styles import Font

FORMATO_REAL = '"R$" #,##0.00'

def exportar_xlsx(gastos, caminho="gastos.xlsx"):
    planilha = Workbook()
    aba = planilha.active
    aba.title = "Gastos"
    aba.append(["ID", "Valor", "Categoria", "Data"])

    # 1º: os gastos
    for gasto_id, centavos, categoria, data in gastos:
        aba.append([gasto_id, centavos / 100, categoria, date.fromisoformat(data)])
        aba.cell(aba.max_row, 2).number_format = FORMATO_REAL
        aba.cell(aba.max_row, 4).number_format = "DD/MM/YYYY"

    # 2º: o total, depois de todos os gastos
    if gastos:
        ultima = aba.max_row
        aba.append(["Total", f"=SUM(B2:B{ultima})"])
        aba.cell(aba.max_row, 1).font = Font(bold=True)
        aba.cell(aba.max_row, 2).font = Font(bold=True)
        aba.cell(aba.max_row, 2).number_format = FORMATO_REAL

    # 3º: larguras e cabeçalho
    for coluna, largura in {"A": 8, "B": 15, "C": 20, "D": 14}.items():
        aba.column_dimensions[coluna].width = largura
        aba[f"{coluna}1"].font = Font(bold=True)

    planilha.save(caminho)