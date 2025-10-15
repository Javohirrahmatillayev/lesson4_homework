# 1 - TOPSHIRIQ
# import psycopg2

# db_info = {
#     "database": "people",
#     "user": "postgres",
#     "password": "1256",
#     "host": "localhost",
#     "port": 5432
# }

# conn = psycopg2.connect(**db_info)
# cur = conn.cursor()

# create_table_query = """
# CREATE TABLE IF NOT EXISTS people (
#     id SERIAL PRIMARY KEY,
#     first_name VARCHAR(50),
#     last_name VARCHAR(50),
#     age INT,
#     email VARCHAR(50)
# );
# """
# cur.execute(create_table_query)
# conn.commit()


# class Person:
#     def __init__(self, first_name, last_name, age, email):
#         self.first_name = first_name
#         self.last_name = last_name
#         self.age = age
#         self.email = email

#     def save(self):
#         insert_person_query = """
#         INSERT INTO people (first_name, last_name, age, email)
#         VALUES (%s, %s, %s, %s)
#         """
#         cur.execute(insert_person_query, (self.first_name, self.last_name, self.age, self.email))
#         conn.commit()
#         print("✅ Person added!")

#     @staticmethod
#     def get_all_person():
#         cur.execute("SELECT * FROM people")
#         rows = cur.fetchall()
#         for row in rows:
#             print(row)

#     @staticmethod
#     def get_person(person_id):
#         cur.execute("SELECT * FROM people WHERE id = %s", (person_id,))
#         person = cur.fetchone()
#         if person:
#             print(person)
#         else:
#             print("❌ There is no one in the ID.")

# def menu():
#     print('''
#           [1] -> Add person
#           [2] -> Get all people
#           [3] -> Get one person
#           [e] -> exit
#           ''')
#     return input("Enter your choice -> ")

# def run():
#     while True:
#         choice = menu()
#         if choice == '1':
#             first = input("First name: ")
#             last = input("Last name: ")
#             age = int(input("Age: "))
#             email = input("Email: ")

#             p1 = Person(first, last, age, email)
#             p1.save()
        
#         elif choice == '2':
#             Person.get_all_person()
            
#         elif choice == '3':
#             finding_id = int(input("\nEnter person's ID: "))
#             Person.get_person(finding_id)
            
#         elif choice == 'e':
#             print("👋")
#             break
        
#         else:
#             print("⚠️ Invalid choice ")
            
# if __name__ == "__main__":
#     run()
    
# cur.close()
# conn.close()




##############################################################################3

# 2 - TOPSHIRIQ


# from decimal import Decimal

# def usd_to_uzs(amount):
#     return Decimal(amount * 12080)

# def uzs_to_usd(amount):
#     return Decimal(amount / 12080)

# def menu():
#     print('''
#           [1] -> USD TO UZS
#           [2] -> UZS TO USD
#           [e] -> Exit
#           ''')
#     return input("Enter your choice -> ")
    
# def run():
#     while True:
#         choice = menu()
#         if choice == '1':
#             amount = Decimal(input("Enter amount to (USD TO UZS) -> "))
#             result = usd_to_uzs(amount)
#             print(f"{amount} $ = {result} UZS")
            
#         elif choice == '2':
#             amount = Decimal(input("Enter amount to (UZS TO USD) -> "))
#             result = uzs_to_usd(amount)
#             print(f"{amount} UZS = {result} $")

#         elif choice == 'e':
#             print('👋')
#             break
        
#         else:
#             print("Invalid choice ❌")
            
# if __name__ == "__main__":
#     run()
