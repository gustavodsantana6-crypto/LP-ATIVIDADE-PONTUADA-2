forma_de_pagamento_escolhida = []
valor_acumulado = 0
vetor_exames = []
vetor_valores = []
vetor_nomes_exames = []
vetor_codigos = []
while True:
    import os
    os.system("Cls")

    print("""
       CÓDIGO - EXAME -  VALOR
       0 - Encerra a consulta
       1 - Hemograma Completo -R$ 50,00
       2 - Raio-X - R$ 10,00
       3 - Ultrassonografia - R$ 15,00
       4 - Electrogardiograma - R$ 20,00
       5 - Tomografia - R$ 25,00
       6 - Ressonância Magnética - R$ 30,00
       7 - Exame de Glicose - R$ 40,00
                                        
       """)
    
    solicitação = int(input("DIgite o código do exame que deseja solicitar: "))

    match solicitação:
        case 1:
            vetor_nomes_exames.append("Hemograma Completo")
            vetor_exames.append(50.00)
            valor_acumulado += 50.00
            vetor_codigos.append(1)
        case 2:
            vetor_nomes_exames.append("Raio-X")
            vetor_valores.append(10.00)
            valor_acumulado += 10.00
            vetor_codigos.append(2)
        case 3:
            vetor_nomes_exames.append("Ultrassonografia")
            vetor_valores.append(15.00)
            valor_acumulado += 15.00
            vetor_codigos.append(3)
        case 4:
            vetor_nomes_exames.append("Eletrocardiograma")
            vetor_valores.append(20.00)
            valor_acumulado += 20.00
            vetor_codigos.append(4)
        case 5:
            vetor_nomes_exames.append("Tomografia")
            vetor_valores.append(25.00)
            valor_acumulado += 25.00
            vetor_codigos.append(5)
        case 6:
            vetor_nomes_exames.append("Ressonância Magnética")
            vetor_valores.append(30.00)
            valor_acumulado += 30.00
            vetor_codigos.append(6)
        case 7:
            vetor_nomes_exames.append("Exame de Glicose")
            vetor_valores.append(40.00)
            valor_acumulado += 40.00
            vetor_codigos.append(7)
        case 0:
            break
        case _:
            print("Opção inválida.")
            
    agenda_mais = input("Deseja solicitar mais exames? (s/n): ").lower()

    if agenda_mais == 'n':
        break

forma_de_pagamento = input("Escolha a forma de pagamento (Convenio/Particular/Cartão de crédito): ").lower()

if forma_de_pagamento == "convenio":
    valor_final = valor_acumulado - (valor_acumulado * 0.15)
    desconto = (valor_acumulado * 0.15)
    forma_de_pagamento_escolhida.append(forma_de_pagamento)

elif forma_de_pagamento == "particular":
    valor_final = valor_acumulado
    forma_de_pagamento_escolhida.append(forma_de_pagamento)
else:
    valor_final = valor_acumulado + (valor_acumulado * 0.08)
    acrescimo = (valor_acumulado * 0.08)
    forma_de_pagamento_escolhida.append(forma_de_pagamento)

print(f"Os Codigos dos Exames escolhidos foram: {"  ".join(map(str,vetor_codigos))}")
print(f"Os Exames escolhidos foram: {" , ".join(vetor_nomes_exames)}")
print(f"O valor total dos exames é: R$ {valor_acumulado:.2f}")
print(f"A forma de pagamento escolhida foi: {" ".join(forma_de_pagamento_escolhida)}")
if forma_de_pagamento == "convenio":
    print(f"O valor do desconto foi: R$ {desconto:.2f}")
elif forma_de_pagamento == "particular":
    print(f"O valor do desconto ou acréscimo foi: R$ 0.00")
else:
    print(f"O valor do acréscimo foi: R$ {acrescimo:.2f}")
print(f"O valor final a ser pago é: R$ {valor_final:.2f}")


    