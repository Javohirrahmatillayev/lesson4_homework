import psycopg2

# --- Bazaga ulanamiz ---
db_info = {
    'database': 'mybooks',
    'user': 'postgres',
    'password': '1256',   
    'host': 'localhost',
    'port': 5432
}

conn = psycopg2.connect(**db_info)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id SERIAL PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    author VARCHAR(255),
    description TEXT,
    genre VARCHAR(100),
    rating FLOAT
)
""")
conn.commit()


def add_book():
    title = input("📘 Book name: ")
    author = input("✍️ Author: ")
    description = input("📖 Description : ")
    genre = input("🏷️ Genre : ")
    rating = input("⭐ Rate (1-10): ")

    cursor.execute(
        "INSERT INTO books (title, author, description, genre, rating) VALUES (%s, %s, %s, %s, %s)",
        (title, author, description, genre, rating)
    )
    conn.commit()
    print("✅ Book succesfully added!\n")


def show_books():
    cursor.execute("SELECT * FROM books ORDER BY id")
    books = cursor.fetchall()
    if not books:
        print("📭 Unfortunately, no books.\n")
        return

    for book in books:
        print(f"{book[0]}. {book[1]} ({book[3]}) - {book[2]} | {book[4]} | ⭐ {book[5]}")
    print()


def delete_book():
    show_books()
    book_id = input("Enter book ID to delete: ")
    cursor.execute("DELETE FROM books WHERE id = %s", (book_id,))
    conn.commit()
    print("🗑️ Book succesfully deleted!\n")


def main():
    while True:
        print('''
              <--- My books --->
              [1] -> Add books
              [2] -> Show books list
              [3] -> Delete book
              [e] -> exit
              
              ''')

        choice = input("Choice : ")

        if choice == "1":
            add_book()
        elif choice == "2":
            show_books()
        elif choice == "3":
            delete_book()
        elif choice == "e":
            print("👋 .")
            break
        else:
            print("❌ Invalid choice!")

if __name__ == "__main__":
    main()

cursor.close()
conn.close()


