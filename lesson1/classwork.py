import psycopg2 


db_info = {
    "database":"instagram_clone",
    "user":"postgres",
    "password":"1256",
    "host":"localhost",
    "port":5432
}

conn = psycopg2.connect(**db_info)

cur = conn.cursor()

# create_table_query = '''
# CREATE TABLE IF NOT EXISTS musics (
#     id SERIAL PRIMARY KEY,
#     name VARCHAR(128)
# );
# '''

insert_musics_query = '''
INSERT INTO musics (name)
VALUES ('Sprinter'),
       ('Day in the life');
'''



cur.execute(insert_musics_query)
conn.commit()
cur.close()
conn.close()

