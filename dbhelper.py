import mysql.connector
from mysql.connector import Error


class DBhelper:

  def __init__(self):
    try:
      self.conn = mysql.connector.connect(
          host="localhost",
          user="root",  # note: mysql.connector uses 'user' (or 'username')
          password="",
          database="hit-db-demo",
      )
      self.mycursor = self.conn.cursor()
    except Error as err:
      print(f"Some error occurred. Could not connect to database: {err}")
    else:
      print("Connected to Database")

  def register(self, name, email, password):
      try:
          query = """
              INSERT INTO `users` (`name`, `email`, `password`)
              VALUES (%s, %s, %s)
          """
          self.mycursor.execute(query, (name, email, password))
          self.conn.commit()
      except Exception as err:
          print("Register error:", err)
          return False
      else:
          return True

  def search(self, email, password):
      try:
          query = """
              SELECT * FROM `users`
              WHERE `email` = %s AND `password` = %s
          """
          self.mycursor.execute(query, (email, password))
          return self.mycursor.fetchall()
      except Exception as err:
          print("Search error:", err)
          return []