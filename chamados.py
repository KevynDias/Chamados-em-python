#Lista
i = ["1","2", "3", "4"  , "abrir chamado" , "listar chamado" , "filtrar chamado" , "fechar chamado"]
chamados =[]
#menu principal

while True:   
    n = "4"
    u = "n"
    print("1 - Abrir Chamado")
    print("2 - listar Chamado")
    print("3 - Fechar Chamado")
    print("0 - Encerrar Programa")
    print()
    n = str(input("O que voce gostaria de fazer?: ")).strip()
    print()
    if n =="1":
            while True:
                print("Segue os itens necessarios para abrir um chamado: ")
                print()
                name = input("Qual o nome?: ").strip()
                id = input("Qual a id?: ").strip()
                priority = input("Qual a prioridade?: ").strip().lower()
                day = input("Qual o dia?: ").strip()
                chamado = [name, id, priority, day]
                u = input(f"Voce abriu um chamado com os seguintes dados {name}, {id}, {priority} e {day}, estao corretos?: ").lower().strip()
                if u in ("s" , "sim"):
                    chamado = {"Nome": name, "id": id, "Prioridade": priority, "Dia": day}
                    chamados.append(chamado)
                    print()
                    print("Chamado adicionado\n")    
                    break
                    
                else:
                       print("Insira os dados novamente: \n")
                       print()                      
    elif n =="2":
            print("Os seguintes chamados estao abertos: ")
            for item in chamados:
                 print(item)    
            print()
              
    elif n =="3":
            print("Os seguintes chamados estao abertos:")
            print()
            for chamado in chamados:
                print(chamado)
            fechar = input("Informe a ID do chamado que voce gostaria de fechar:")    
            for chamado in chamados:
                if chamado["id"] == fechar:
                   chamados.remove(chamado)
                   print("chamado fechado\n")
    elif n =="0":
        print("Programa finalizado")
        break       
   
    else:
        print("numero nao disponivel\n") 