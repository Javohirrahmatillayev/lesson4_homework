# __enter__
# __exit__


# with open('lesson3/data.txt') as f:
#     print(f.read())

from dataclasses import dataclass


# @dataclass
# class MyManager:
#     def __init__(self): # 1
#         print('Init method called')
    
#     def __enter__(self):
#         print('Enter method called') # 2
    
#     def __exit__(self,exc_type, exc_value, tb):
#         print('Exit method called') # 4
        

# with MyManager() as obj:
#     print('Body logic called') # 3


# @dataclass 
# class FileManager:
#     file_path : str
#     mode : str = 'r'
#     file : str | None = None
    
    
#     def __enter__(self):
#         self.file = open(self.file_path,self.mode)
#         return self.file
    
    
#     def __exit__(self,exc_type, exc_value, tb):
#         if self.file:
#             if not self.file.closed:
#                 self.file.close()
               
               
               
# with FileManager('lesson3/data.txt','w') as file:
#     file.write('Tom\n')  
#     file.write('John')


# class MyContextManager:
#     def __init__(self, file_path, mode = 'r', filee = None):
#         self.file_path = file_path
#         self.mode = mode 
#         self.file = filee 
        
#     def __enter__(self):
#         self.filee = open(self.file_path, self.mode)
#         return self.filee 
    
#     def __exit__(self,exc_type, exc_value, tb):
#         if self.filee:
#             if not self.filee.closed:
#                 self.filee.close()
                
# with MyContextManager('lesson3/data.txt', 'r') as file:
#     print(file.read())

import psycopg2    

db_info = {
    'database' : 'people',
    'user' : 'postgres', 
    'password' : 1256, 
    'host' : 'localhost',
    'port' : 5432
}


@dataclass
class People:
    first_name : str
    last_name : str
    age : int
    email :  str | None = None
  
    def save(self):
        with psycopg2.connect(**db_info) as conn:
            with conn.cursor() as cur:
                insert_data_query = '''
                    insert into person(first_name,last_name,age,email) 
                    values (%s,%s,%s,%s);
                '''
                cur.execute(insert_data_query,(self.first_name,self.last_name,self.age,self.email))
                conn.commit()
                print('INSERT 0 1')
    
    @staticmethod
    def load():
        with psycopg2.connect(**db_info) as conn:
            with conn.cursor() as cur:
                person_list_query = '''select * from person;'''
                cur.execute(person_list_query)
                person_data = cur.fetchall()
                for person in person_data:
                    print(person)
         
def commit():
    pass

           
@commit 
def insert_person():
    pass 
