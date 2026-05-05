tarefas = []

while True:
    print("\no que você quer fazer?")
    print("1 - adicionar tarefa")
    print("2 - ver tarefas")
    print("3 - sair")

    escolha = input("escolha uma opção: ")

    if escolha == "1":
        tarefa = input("digite a tarefa: ")
        tarefas.append(tarefa)
        print("tarefa adicionada")

    elif escolha == "2":
        print("\nsuas tarefas:")
        for i, tarefa in enumerate(tarefas, start=1):
            print(f"{i} - {tarefa}")

    elif escolha == "3":
        print("tchau")
        break

    else:
        print("opção inválida")
