with open('d:/Python/ManipulacaoFiles/customers.csv', encoding='utf-8') as arquivo:
    next(arquivo)  # pula o header
    for linha in arquivo:
        campos = linha.strip().split(',')  # quebra a linha em colunas
        customer_name = campos[1]          
        segmento = campos[3]          
        estado = campos[5]          
        cidade = campos[6]          
        print(customer_name + ' ==> '+ segmento  + ' ==> '+ estado   + ' ==> '+ cidade )
