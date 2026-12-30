from datetime import date
import banco

valor = int(input('Valor (R$): ').replace(',', '.'))
categoria = input('Categoria: ').strip().lower()

banco.adicionar(round(float(valor) * 100), categoria, date.today().isoformat())
print('Gasto salvo!')

for gasto_id, centavos, categoria, data in banco.listar():
    print(f'{gasto_id}: R${centavos / 100:.2f} - {categoria} ({data})')