# Controle de Gastos

Gerenciador de gastos pessoais feito em Python com SQLite, com interface gráfica, menu no terminal e exportação para Excel.

![Programa em execução](demo.png)

## Funcionalidades
- Cadastrar e apagar gastos pela janela ou pelo terminal
- Listar gastos e ver o total do mês por categoria (terminal)
- Exportar para Excel (.xlsx) com o total dos gastos

## Tecnologias
Python, SQLite, Tkinter, openpyxl e unittest

## Como rodar
Requer Python 3 no Windows.

```
git clone https://github.com/francklin-gb/controle_gastos.git
cd controle_gastos
python -m pip install -r requirements.txt
python "Controle de Gastos.pyw"
```

Para usar o menu no terminal: `python main.py`

## Testes
```
python -m unittest
```

## Decisões técnicas
- Valores salvos em centavos, para evitar erros de arredondamento
- Consultas com parâmetros (`?`), contra SQL injection
- Testes em um banco temporário, sem afetar os dados reais