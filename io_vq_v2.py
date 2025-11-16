
arquivo = open('d:\\Python\\ManipulacaoFiles\\Files\\customers.csv', encoding='utf-8')
next(arquivo)  # pula a primeira linha (header)


for registro in arquivo:
    digito=int(input("Digite um numero de 1 a 10: "))
    customer= registro.split(',')[0]
    customers=customer.endswith(str(digito))
    if customers == digito:
        name=registro.split(',')[1]
        print(customer, name)
    else:
        exit()    
arquivo.Sclose()

