import mysql.connector


def get_connection():

    connection = mysql.connector.connect(
        host="localhost",
        port=3307,
        user="root",
        password="narayananmysql@2006",
        database="ai_chatbot"
    )

    return connection