import mysql.connector

def get_database_connection():
    
    Connection=mysql.connector.connect(       
        host ="gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        user="2G16bioyfiwUePy.root",
        password="DEpe1NrN1K7cb51M",
        database ="student_task_manager",
        port="4000"
    )
    return Connection    