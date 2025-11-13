import json
import sqlite3
from app import app
from app.models.Pokemon import Pokemon
from app.models.PokemonDAOInterface import PokemonDAOInterface

class PokemonJsonDAO(PokemonDAOInterface):
	"""
	Objet d'accès aux données (Data Access Object - DAO) dédié au fichier JSON
	"""

	def __init__(self):
		with open( app.static_folder + "/data/pokemons.json" ) as f:
			self.pokemons = json.load(f)
	
	def findAll(self):
		""" trouve tous les pokemons """
		pokemon_instances = list()
		for pokemon in self.pokemons:
			pokemon_instances.append(Pokemon(pokemon))
		return pokemon_instances

	def findByNumber(self, number):
		""" trouve un pokemon par son nombre dans la base de données (ici le JSON) """
		for pokemon in self.pokemons:
			if pokemon["Number"] == number:
				return Pokemon(pokemon)
		return []

	def findByType(self, ptype):
		""" trouve tous les pokemons ayant un type spécifique"""
		pokemon_instances = list()
		for pokemon in self.pokemons:
			if pokemon["Type_1"] == ptype:
				pokemon_instances.append(Pokemon(pokemon))
		return pokemon_instances


# ======================================================================================== #
# ======================================================================================== #
# ======================================================================================== #


class PokemonSqliteDAO(PokemonDAOInterface):
	def __init__(self, databasename=app.root_path + '/database.db'):
		self.databasename = databasename

	def connect(self):
		conn = sqlite3.connect(self.databasename)
		conn.row_factory = sqlite3.Row
		return conn

	def findAll(self):
		connection = self.connect()
		cursor = connection.execute("SELECT * FROM pokemons")
		rows = cursor.fetchall()
		return [Pokemon(dict(row)) for row in rows]

	def findByNumber(self, number):
		connection = self.connect()
		cursor = connection.execute("SELECT * FROM pokemons WHERE number = ?", (number,))
		row = cursor.fetchone()
		if row:
			return Pokemon(dict(row))
		return None

	def findByType(self, ptype):
		connection = self.connect()
		cursor = connection.execute("SELECT * FROM pokemons WHERE type_1 = ?", (ptype,))
		rows = cursor.fetchall()
		return [Pokemon(dict(row)) for row in rows]
	
	def findByName(self, name):
		connection = self.connect()
		cursor = connection.execute(f"SELECT * FROM pokemons WHERE Name like '{name}%'")
		rows = cursor.fetchall()
		row =[]
		for r in rows:
			row.append(Pokemon(dict(r)))

		return row
	
	def findLegendary(self):
		connection = self.connect()
		cursor = connection.execute("SELECT * FROM pokemons WHERE isLegendary = 1")
		
		rows = cursor.fetchall()
		return [Pokemon(dict(row)) for row in rows]