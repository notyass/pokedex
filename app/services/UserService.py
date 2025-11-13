from app.models.UserDAO import *

class UserService:
    def __init__(self):
        self.udao = UserSqliteDAO()

    def getUsers(self):
        types = set()
        for user in self.udao.findAll():
            types.add(user)

        return list(types)
    
    def signin(self,username,password):
        return self.udao.createUser(username,password)
    
    def login(self,username,password):
        return self.udao.verifyUser(username,password)
    
    def getUserByUsername(self,username):
        res = self.udao.FindByUsername(username)

        if type(res) is not list:
            return [res]
        return res
    

