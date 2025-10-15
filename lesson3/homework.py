# 1-TOPSHIRIQ

# import psycopg2

# db_info = {
#     'database': 'people',
#     'user': 'postgres',
#     'password': 1256,
#     'host': 'localhost',
#     'port': 5432
# }

# conn = psycopg2.connect(**db_info)
# cur = conn.cursor()

# def commit(func):
#     def wrapper(*args, **kwargs):
#         result = func(*args, **kwargs)
#         conn.commit()  
#         return result
#     return wrapper

# @commit
# def add_person(first_name, last_name, age, email):
#     cur.execute("INSERT INTO people (first_name, last_name, age, email) VALUES (%s, %s, %s, %s)", (first_name, last_name, age, email))

# add_person("Ned", "Stark", 54, "nedstark54@gmail.com")
# print("Person succesfully added!")


###################################################################################


# 2-TOPSHIRIQ

# def permission_required(func):
#     def wrapper(user, *args, **kwargs):
#         if user.get('role') == 'admin':
#             return func(user, *args, **kwargs)
#         print("You are not Admin ❌ ")
#     return wrapper


# @permission_required
# def create_post(user, title):
#     print(f"Post '{title}' created by {user['username']}.")


# @permission_required
# def delete_post(user, post_id):
#     print(f"Post with id {post_id} deleted by {user['username']}.")


# admin = {'username': 'dx833cc', 'role': 'admin'}
# user = {'username': 'diaz.in', 'role': 'user'}

# create_post(admin, 'Winter is Coming!')
# delete_post(user, 1)
