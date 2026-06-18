possibilidade = [True, False]
for nomeDeVariavelGenericaECurtoApenasParaFicarAquiIterandoNoFor in range(3):
    resultadosFormulas = [[], []]
    print('--==--==--' * 10)
    for numeroFormula in range(2):
        print()
        formula = str(input(f"Digite a Formúla {numeroFormula + 1} (use apenas 3 variavéis (a , b , c))>  "))

        totalLinhas = 0
        totalTrue = 0
        totalFalse = 0

        iguais = True

        for a in possibilidade:
            for b in possibilidade:
                for c in possibilidade:
                    respostaFormula = ''
                    if eval(formula):
                        respostaFormula = "Verdadeiro"
                        totalTrue += 1
                    else:
                        respostaFormula = "False"
                        totalFalse += 1

                    print(f"A = {a} \t B = {b} \t C = {c} \t Fórmula=\033[33m{respostaFormula}\033[m")
                    resultadosFormulas[numeroFormula].append(respostaFormula)
                    totalLinhas += 1

        print(f"Total de linhas: {totalLinhas}")
        print(f"Total de linhas VERDADEIRAS: {totalTrue}")
        print(f"Total de linhas FALSAS: {totalFalse}")

        #PROPRIEDADE SEMÂNTICA

        if totalLinhas == totalFalse:
            print("Fórmula \033[31mContraditoria\033[m")
        elif totalLinhas == totalTrue:
            print("Fórmula \033[33mTautologica\033[m")
        else:
            print("Fórmula \033[32mSatisfatória\033[m")
    
    for indice in range(len(resultadosFormulas[0])):
        if resultadosFormulas[0][indice] != resultadosFormulas[1][indice]:
            iguais = False
            break
    print()
    print('FAZENDO ANÁLISE DE EQUIVALENCIA ENTRE AS FORMAS')

    if iguais == True:
        print('\033[32mSÃO IGUAIS EBAAAA :)\033[m')
    else:
        print('\033[31mNÃO SÃO IGUAIS AAAAAAAAAAAAA :(\033[m')


#Fórmula 1 - ((a or b) and (not c)) == (b and c) 
#Fórmula 2 - ((a == (not b)) or c) == ( (not c) and (not b)) 

#Fórmula 3 - (a == (not c)) and ((not a) and b)
#Fórmula 4 - (not a) and b and c

#Fórmula 5 - (a and b) or (a and c) or ((not a) and b)
#Fórmula 6 - (a and (b or c)) or ((not a) and b)