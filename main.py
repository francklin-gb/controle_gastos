from datetime import date
import banco
import exportar

while True:
    print("\n1 - Adicionar / 2 - Listar / 3 - Apagar / 4 - Apagar Todos / 5 - Total do Mês / 6 - Exportar para Excell / 0 - Sair")
    opcao = input("Escolha uma opção: ").strip()

    if opcao == '1':
        valor = input('Valor (R$): ').replace(",", ".")

        try:
            centavos = round(float(valor) * 100)
        except ValueError:
            print("Valor inválido. Tente novamente.")
            continue

        if centavos < 0:
            print("Valor não pode ser negativo. Tente novamente.")
            continue

        categoria = input('Categoria: ').strip().lower().capitalize()

        banco.adicionar(round(float(valor) * 100), categoria, date.today().isoformat())
        print('Gasto salvo!')

    elif opcao == '2':
        for gasto_id, centavos, categoria, data in banco.listar():
            print(f'{gasto_id}: {categoria} - R${centavos / 100:.2f} ({data})')

        if not banco.listar():
            print("Nenhum gasto registrado.")

    elif opcao == '3':
        gasto_id = input('ID do gasto a apagar: ').strip()

        if not gasto_id.isdigit():
            print("ID inválido. Tente novamente.")
            continue

        apagados = banco.apagar(int(gasto_id))

        if apagados:
            print(f'Gasto {gasto_id} apagado!')
        else:
            print(f'Gasto {gasto_id} não encontrado.')

    elif opcao == '4':
        confirmacao = input("Tem certeza que deseja apagar todos os gastos? (s/n): ").strip().lower()

        if confirmacao == 's':
            apagados = banco.apagar_todos()
            print(f'Todos os gastos foram apagados! Total de gastos apagados: {apagados}')
        else:
            print("Operação cancelada.")

    elif opcao == '5':
        mes = date.today().isoformat()[:7]
        resultados = banco.total_por_categoria(mes)

        if not resultados:
            print('Nenhum gasto neste mês.')
            continue

        total = 0
        for categoria, centavos in resultados:
            print(f'{categoria}: R${centavos / 100:.2f}')
            total += centavos

        print(f'Total do mês: R${total / 100:.2f}')

    elif opcao == '6':
        try:
            exportar.exportar_xlsx(banco.listar())
            print('Planilha gastos.xlsx criada!')
        except PermissionError:
            print("Erro: Não foi possível criar o arquivo. Feche a planilha se estiver aberto e tente novamente.")

    elif opcao == '0':
        break

    else:
        print("Opção inválida. Tente novamente.")