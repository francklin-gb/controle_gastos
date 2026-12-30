from datetime import date
import banco


while True:
    print("\n1 - Adicionar / 2 - Listar / 0 - Sair")
    opcao = input("Escolha uma opção: ").strip()

    if opcao == '1':
        valor = input('Valor (R$): ').replace(",", ".")

        try:
            centavos = round(float(valor) * 100)
        except ValueError:
            print("Valor inválido. Tente novamente.")
            continue

        categoria = input('Categoria: ').strip().lower().capitalize()

        banco.adicionar(round(float(valor) * 100), categoria, date.today().isoformat())
        print('Gasto salvo!')

    elif opcao == '2':
        for gasto_id, centavos, categoria, data in banco.listar():
            print(f'{gasto_id}: {categoria} - R${centavos / 100:.2f} ({data})')

    elif opcao == '0':
        break

    else:
        print("Opção inválida. Tente novamente.")