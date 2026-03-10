def main(): #Predio Monolito 
    elevadores = {'A': 0, 'B': 0, 'C': 0} #Elevadores do prédio
    periodos = {'M': 0,'V': 0, 'N': 0} #Períodos do dia

    while True:
        sair = False
        for elev in sorted(elevadores):  # registrador de uso dos elevadores
            while True:
                try:
                    utilizacao = int(input(f"Coloque o número de vezes que o elevador {elev} foi utilizado (0 para sair): "))
                    break
                except ValueError:
                    print("Inválido! Digite um número.")
            if utilizacao == 0:
                sair = True
                break
            elevadores[elev] += utilizacao

        if sair:
            break  # quando for 0 saira do programa

        while True:
            periodo = input("Período(M/V/N ou S para sair): ").upper()
            if periodo == 'S':
                sair = True
                break
            elif periodo in periodos:
                periodos[periodo] += 1  # registrador de fluxo por periodo
                break
            else:
                print("Período inválido! use M, V, N ou S para sair.")
        
        if sair:
            break
    total_uso = sum(elevadores.values()) #total de uso dos elevadores
    if total_uso > 0:
        mais_utilizado = max(elevadores, key=elevadores.get) #elevador mais utilizado
        
        perio_maximo = max(periodos, key=periodos.get) #periodo mais e menos utilizado
        periodo_minimo = min(periodos, key=periodos.get) 
        
        valor_maximo = periodos[perio_maximo]
        valor_minimo = periodos[periodo_minimo]
        
        print(f"\nO elevador mais utilizado foi o {mais_utilizado}")
        print(f"O período mais utilizado foi o {perio_maximo}")
        
        if valor_maximo > 0:
            diff = ((valor_maximo - valor_minimo) / valor_maximo) * 100
            print(f"A diferença percentual entre o período mais utilizado e o menos utilizado é de {diff:.2f}%")
        else:
            print("Não há dados suficientes para calcular a diferença percentual.")
if __name__ == '__main__':
    main()



