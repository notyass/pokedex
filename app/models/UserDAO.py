import sqlite3
from app import app
from app.models.User import User
from app.models.UserDAOInterface import UserDAOInterface
import bcrypt

class UserSqliteDAO(UserDAOInterface):

    def __init__(self):
        self.databasename = app.root_path + '/database.db'
        self._initTable()
              
    def connect(self):
        conn = sqlite3.connect(self.databasename)
        conn.row_factory = sqlite3.Row
        return conn
    
    def _initTable(self):
        conn = self.connect()
        conn.execute('''

            create table if not exists users (
            id integer primary key, 
            username text unique not null, 
            password text not null,
            role text not null default 'lecteur'
            );
        ''')
        conn.commit()
        conn.close()

    def hashPasswd(self,passwd):
        passwd_bytes = passwd.encode('utf-8')
        hash_code = bcrypt.hashpw(passwd_bytes, bcrypt.gensalt())
        passwd_fin = hash_code.decode('utf-8')
        return passwd_fin
    
    def createUser(self, username, password, role='lecteur'):
        conn = self.connect()
        pass_code = self.hashPasswd(password)
        try:
            conn.execute(
                "insert into users (username, password, role) values (:username, :password, :role)",
                {"username":username, "password":pass_code, "role":role}
            )
            conn.commit()
        except sqlite3.IntegrityError:
            return False
        finally:
            conn.close()
            return True
        
    def FindByUsername(self, username):
        conn = self.connect()
        
        user = conn.execute("Select * from users where username= :username",
                       {"username":username}).fetchone()
        conn.close()
        if user:
            return User(user)
        return None
    
    def verifyUser(self, username, password):
        conn = self.connect()
        user = conn.execute("Select * from users where username= :username",
                            {"username":username}).fetchone()
        conn.close()
        if user:
            passwd_code = password.encode("utf-8")
            dbpasswd_code = user["password"].encode("utf-8")
            if bcrypt.checkpw(passwd_code, dbpasswd_code):
                return User(user)
        return None
    
    def findAll(self):
        conn = self.connect()
        users = conn.execute("select * from users").fetchall()
        conn.close()
        if users:
            return [User(dict(user)) for user in users]
        return None
        
    



        