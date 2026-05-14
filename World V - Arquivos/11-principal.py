from agenda import add_contact, view_contact, delete_contact

def main():
    while True:
        print("\nAgenda de contatos:")
        print("1. Adicionar contatos")
        print("2. Listar contatos")
        print("3. Remover contatos")
        print("4. Sair")

        choice = input("Escolha a opção (1-4)\n")
        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contact()
        elif choice == "3":
            delete_contact()
        elif choice == "4":
            break
        else:
            print("Informe uma opção válida")

main()