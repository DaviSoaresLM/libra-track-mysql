from book_manager import add_book, list_books, update_book, delete_book


def menu():
    while True:
        print("\n === LIBRATRACK ===")
        print("1 - Adicionar Livro")
        print("2 - Listar Livros")
        print("3 - Atualizar Livros")
        print("4 - Deletar Livro")
        print("0 - Sair")

        choice = input("Escolha: ")

        if choice == "1":
            title = input("Titulo: ")
            author = input("Autor: ")
            add_book(title, author)

        elif choice == "2":
            list_books()

        elif choice == "3":
            book_id = int(input("ID do livro: "))
            status = input("Novo status (available/borrowed: ")
            update_book(book_id, status)

        elif choice == "4":
            book_id = int(input("ID do livro: "))
            delete_book(book_id)

        elif choice == "0":
            break

        else:
            print("Opção Inválida")


menu()
