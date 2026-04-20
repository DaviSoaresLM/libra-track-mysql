from db import connect_db


# Adicionar livros no banco
def add_book(title, author):
    conn = connect_db()
    cursor = conn.cursor()

    query = "INSERT INTO book (title, author) VALUES (%s, %s)"
    values = (title, author)

    cursor.execute(query, values)
    conn.commit()

    print("Livro adicionado com sucesso")

    cursor.close()
    conn.close()


# Atualizar livros no banco
def update_book(book_id, title, author):
    conn = connect_db()
    cursor = conn.cursor()

    query = "UPDATE books SET title = %s, author = %s WHERE id = %s"
    values = (title, author, book_id)

    cursor.execute(query, values)
    conn.commit()

    print("Livro atualizado com sucesso")

    cursor.close()
    conn.close()


# Listar os livros do banco
def list_books():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM book")
    books = cursor.fetchall()

    for book in books:
        print(book)

    cursor.close()
    conn.close()


# Deletar livros do banco
def delete_book(book_id):
    conn = connect_db()
    cursor = conn.cursor()

    query = "DELETE FROM book WHERE id = %s"
    cursor.execute(query, (book_id,))
    conn.commit()

    print("Livro removido com sucesso")

    cursor.close()
    conn.close()
