from Backend.connection import Connection
import sys


class UserRepository():

    def Login(user):

        sql = """SELECT * FROM Users WHERE username=%s AND password=%s"""
        values = (user.getUsername(), user.getPassword())
        result = None
        con = Connection()
        con = con.Conn()
        try:
            cursor = con.cursor()
            cursor.execute(sql, values)
            result = cursor.fetchone()
            cursor.close()
            con.close()

        except:
            print('Error', sys.exc_info())

        finally:
            del values, sql, con
            return result

    def Register(user):

        sql = """INSERT INTO Users (name, username, address, age, gender, type, password) 
                 VALUES (%s, %s, %s, %s, %s, %s, %s)"""

        values = (
            user.getName(),
            user.getUsername(),
            user.getAddress(),
            user.getAge(),
            user.getGender(),
            user.getType(),
            user.getPassword()
        )

        result = False
        con = Connection()
        con = con.Conn()
        try:
            cursor = con.cursor()
            cursor.execute(sql, values)
            con.commit()
            result = True
            cursor.close()
            con.close()

        except:
            print('Error', sys.exc_info())
            result = False
        finally:
            del values, sql, con
            return result

    def GetUsers():

        sql = """SELECT * FROM Users"""
        result = None
        con = Connection()
        con = con.Conn()
        try:
            cursor = con.cursor()
            cursor.execute(sql)
            result = cursor.fetchall()
            cursor.close()
            con.close()

        except:
            print('Error', sys.exc_info())

        finally:
            del sql, con
            return result
