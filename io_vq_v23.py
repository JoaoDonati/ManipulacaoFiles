
arquivo = open('d:\\Python\\ManipulacaoFiles\\Files\\customers.csv', encoding='utf-8')
next(arquivo)  # pula a primeira linha (header)
digito=int(input("Digite um numero de 1 a 10: "))
valida=True
vad=False

while vad is not True: 
    try:
        if 0 < digito < 11:
            valida=True
            for arquivo_line in arquivo:
                while valida:
                    customer= arquivo_line.split(',')[0]
                    digito_teclado = numero = int(customer[1:])
                    if digito_teclado == digito:
                        colunas = arquivo_line.split(",")
                        print("\n".join(colunas))
#                        for item in arquivo_line.split(","):
#                            print(item)
                        exit()
                        valida=False
                    else:
                        valida=True
                        vad= True
                    break
        else:
           digito=int(input("Numero invalido! Digite um numero de 1 a 10: "))
    except ValueError:
        digito=int(input("Entrada invalida! Digite um numero de 1 a 10: "))
        vad=False
arquivo.close()

