import os
from dotenv import load_dotenv

load_dotenv()
host0 = os.getenv("GATEWAY0")
host1 = os.getenv("GATEWAY1")
host2 = os.getenv("GATEWAY2")
port0 = os.getenv("PORT0")
port1 = os.getenv("PORT1")
port2 = os.getenv("PORT2")
db_user = os.getenv("DB_USER")
db_password = os.getenv("DB_PASSWORD")

nodes = [
    {
        "host": host0,
        "port": port0,
        "dbname": "kamdb1",
        "user": db_user,
        "password": db_password
    },
    {
        "host": host0,
        "port": port0,
        "dbname": "kamdb2",
        "user": db_user,
        "password": db_password
    },
    {
        "host": host1,
        "port": port1,
        "dbname": "alidb1",
        "user": db_user,
        "password": db_password
    },
    {
        "host": host1,
        "port": port1,
        "dbname": "alidb2",
        "user": db_user,
        "password": db_password
    },
    {
        "host": host2,
        "port": port2,
        "dbname": "samdb1",
        "user": db_user,
        "password": db_password
    },
    {
        "host": host2,
        "port": port2,
        "dbname": "samdb2v1",
        "user": db_user,
        "password": db_password
    }
]
