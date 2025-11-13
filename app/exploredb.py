import sqlite3
connection = sqlite3.connect('TD6/app/database.db')
connection.row_factory = sqlite3.Row
pokemons = connection.execute("SELECT * FROM pokemons").fetchall()
connection.close()

for i in pokemons:
    print(i['Name'])