import json
import sqlite3

# Charger les données JSON
with open('app/static/data/pokemons.json') as f:
    pokemons = json.load(f)

# Connexion à la DB
connection = sqlite3.connect('database.db')

# Exécuter le schema SQL
with open('app/schema.sql', 'r') as s:
    connection.executescript(s.read())

cur = connection.cursor()

# Insérer les pokemons
for p in pokemons:
    cur.execute('''
        INSERT INTO pokemons
        (Name, Type_1, Type_2, Total, HP, Attack, Defense, Sp_Atk, Sp_Def, Speed,
         Generation, isLegendary, Color, hasGender, Pr_Male,
         Egg_Group_1, Egg_Group_2, hasMegaEvolution, Height_m, Weight_kg,
         Catch_Rate, Body_Style)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (
        p['Name'],
        p['Type_1'],
        p['Type_2'],
        p['Total'],
        p['HP'],
        p['Attack'],
        p['Defense'],
        p['Sp_Atk'],
        p['Sp_Def'],
        p['Speed'],
        p['Generation'],
        int(p['isLegendary']),
        p['Color'],
        int(p['hasGender']),
        p['Pr_Male'],
        p['Egg_Group_1'],
        p['Egg_Group_2'],
        int(p['hasMegaEvolution']),
        p['Height_m'],
        p['Weight_kg'],
        p['Catch_Rate'],
        p['Body_Style']
    ))

# Valider et fermer
connection.commit()
connection.close()

print("Base de données SQLite créée et remplie avec succès !")
