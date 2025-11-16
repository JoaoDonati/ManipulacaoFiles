
arquivo = open('d:\\Python\\ManipulacaoFiles\\Files\\customers.csv', encoding='utf-8')
next(arquivo)  # pula a primeira linha (header)

for arquivo_line in arquivo:
    valida=True
    while valida:
        customer= arquivo_line.split(',')[0]
        digito=int(input("Digite um numero de 1 a 10: "))

        if customer.endswith(str(digito)):
            name=arquivo_line.split(',')[1]
            valida=False
            print(customer, name)

        else:
            novamente=str(input(" poderia digitar novamente? s/n: "))
            if novamente == 's':
                valida=True
            else:
                exit()
arquivo.close()

