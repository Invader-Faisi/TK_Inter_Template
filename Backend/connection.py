import mysql.connector as conn
import sys


class Connection():
    def Conn(self):
        con = None
        try:
            con = conn.connect(
                host='localhost', user='root', password='', database='drowsiness')
        except:
            print('Error', sys.exc_info())
        finally:
            return con
