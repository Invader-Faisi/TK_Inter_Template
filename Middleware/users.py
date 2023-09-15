class User():
    def __init__(self, id=0, name=None, username=None, address=None, age=0, gender=None, type=None, password=None):
        self.id = id
        self.name = name
        self.username = username
        self.address = address
        self.age = age
        self.gender = gender
        self.type = type
        self.password = password

    def getId(self):
        return self.id

    def getName(self):
        return self.name

    def getUsername(self):
        return self.username

    def getAddress(self):
        return self.address

    def getAge(self):
        return self.age

    def getGender(self):
        return self.gender

    def getType(self):
        return self.type

    def getPassword(self):
        return self.password

    def setId(self, id):
        self.id = id

    def setName(self, name):
        self.name = name

    def setUsername(self, username):
        self.username = username

    def setAddress(self, address):
        self.address = address

    def setAge(self, age):
        self.age = age

    def setGender(self, gender):
        self.gender = gender

    def setType(self, type):
        self.type = type

    def setPassword(self, password):
        self.password = password

    def __str__(self):
        return ('{},{}'.format(self.name, self.username))
