import psycopg2
from typing import List, Dict, Any
from connection import nodes

# -------------------------
# STUDENT CRUD
# -------------------------

def create_student(name_: str):
    success_nodes = 0
    for node in nodes:
        try:
            conn = psycopg2.connect(
                host = node["host"],
                port = node["port"],
                dbname = node["dbname"],
                user = node["user"],
                password = node["password"]
            )
            cur = conn.cursor()
            cur.execute("INSERT INTO student (name_) VALUES (%s) RETURNING *", (name_,))
            conn.commit()
            cur.close()
            conn.close()
            success_nodes += 1
        except Exception as e:
            print(f"Create Student failed on {node['host']} → {e}")
    if success_nodes == 0:
        raise Exception("All nodes failed to create student")
    return f"Student created on {success_nodes} node(s)"


def get_all_students() -> List[Dict[str, Any]]:
    all_students = []
    for node in nodes:
        try:
            conn = psycopg2.connect(
                host = node["host"],
                port = node["port"],
                dbname = node["dbname"],
                user = node["user"],
                password = node["password"]
            )
            cur = conn.cursor()
            cur.execute("SELECT * FROM student")
            rows = cur.fetchall()
            DB = f"{node['host']}:{node['port']}/{node['dbname']}"
            for row in rows:
                all_students.append({"DB": DB, "student_id": row[0], "name_": row[1]})
            cur.close()
            conn.close()
        except Exception as e:
            print(f"Get Students failed on {node['host']} → {e}")
    if not all_students:
        raise Exception("No students found on any node")
    return all_students


def update_student(student_id: int, name_: str):
    updated = False
    for node in nodes:
        try:
            conn = psycopg2.connect(
                host = node["host"],
                port = node["port"],
                dbname = node["dbname"],
                user = node["user"],
                password = node["password"]
            )
            cur = conn.cursor()
            cur.execute("UPDATE student SET name_=%s WHERE student_id=%s RETURNING *", (name_, student_id))
            conn.commit()
            if cur.rowcount > 0:
                updated = True
            cur.close()
            conn.close()
        except Exception as e:
            print(f"Update Student failed on {node['host']} → {e}")
    if not updated:
        raise Exception("Update failed on all nodes")
    return {"message": "Student updated on all available nodes"}


def delete_student(student_id: int):
    deleted = False
    for node in nodes:
        try:
            conn = psycopg2.connect(
                host = node["host"],
                port = node["port"],
                dbname = node["dbname"],
                user = node["user"],
                password = node["password"]
            )
            cur = conn.cursor()
            cur.execute("DELETE FROM student WHERE student_id=%s", (student_id,))
            conn.commit()
            if cur.rowcount > 0:
                deleted = True
            cur.close()
            conn.close()
        except Exception as e:
            print(f"Delete Student failed on {node['host']} → {e}")
    if not deleted:
        raise Exception("Delete failed on all nodes")
    return {"message": "Student deleted from all available nodes"}


# -------------------------
# PERSONINFO CRUD
# -------------------------

def create_personinfo(person_name: str, person_email: str):
    success_nodes = 0
    for node in nodes:
        try:
            conn = psycopg2.connect(
                host = node["host"],
                port = node["port"],
                dbname = node["dbname"],
                user = node["user"],
                password = node["password"]
            )
            cur = conn.cursor()
            cur.execute(
                "INSERT INTO person_info (person_name, person_email) VALUES (%s, %s) RETURNING *",
                (person_name, person_email)
            )
            conn.commit()
            cur.close()
            conn.close()
            success_nodes += 1
        except Exception as e:
            print(f"Create PersonInfo failed on {node['host']} → {e}")
    if success_nodes == 0:
        raise Exception("All nodes failed to create PersonInfo")
    return f"PersonInfo created on {success_nodes} node(s)"


def get_all_personinfo() -> List[Dict[str, Any]]:
    all_results = []
    for node in nodes:
        try:
            conn = psycopg2.connect(
                host = node["host"],
                port = node["port"],
                dbname = node["dbname"],
                user = node["user"],
                password = node["password"]
            )
            cur = conn.cursor()
            cur.execute("SELECT * FROM person_info")
            rows = cur.fetchall()
            DB = f"{node['host']}:{node['port']}/{node['dbname']}"
            for row in rows:
                all_results.append({
                    "DB": DB,
                    "id_pk": row[0],
                    "person_name": row[1],
                    "person_email": row[2]
                })
            cur.close()
            conn.close()
        except Exception as e:
            print(f"Get PersonInfo failed on {node['host']} → {e}")
    if not all_results:
        raise Exception("No PersonInfo records found")
    return all_results


def update_personinfo(person_id: int, person_name: str, person_email: str):
    updated = False
    for node in nodes:
        try:
            conn = psycopg2.connect(
                host = node["host"],
                port = node["port"],
                dbname = node["dbname"],
                user = node["user"],
                password = node["password"]
            )
            cur = conn.cursor()
            cur.execute(
                "UPDATE person_info SET person_name=%s, person_email=%s WHERE id_pk=%s",
                (person_name, person_email, person_id)
            )
            conn.commit()
            if cur.rowcount > 0:
                updated = True
            cur.close()
            conn.close()
        except Exception as e:
            print(f"Update PersonInfo failed on {node['host']} → {e}")
    if not updated:
        raise Exception("Update failed on all nodes")
    return {"message": "PersonInfo updated on all available nodes"}


def delete_personinfo(person_id: int):
    deleted = False
    for node in nodes:
        try:
            conn = psycopg2.connect(
                host = node["host"],
                port = node["port"],
                dbname = node["dbname"],
                user = node["user"],
                password = node["password"]
            )
            cur = conn.cursor()
            cur.execute("DELETE FROM person_info WHERE id_pk=%s", (person_id,))
            conn.commit()
            if cur.rowcount > 0:
                deleted = True
            cur.close()
            conn.close()
        except Exception as e:
            print(f"Delete PersonInfo failed on {node['host']} → {e}")
    if not deleted:
        raise Exception("Delete failed on all nodes")
    return {"message": "PersonInfo deleted from all available nodes"}


# -------------------------
# BANKINFO CRUD
# -------------------------

def create_bankinfo(money_amount: float, type_mode: str):
    success_nodes = 0
    for node in nodes:
        try:
            conn = psycopg2.connect(
                host = node["host"],
                port = node["port"],
                dbname = node["dbname"],
                user = node["user"],
                password = node["password"]
            )
            cur = conn.cursor()
            cur.execute(
                "INSERT INTO bank_info (money_amount, type_mode) VALUES (%s, %s) RETURNING *",
                (money_amount, type_mode)
            )
            conn.commit()
            cur.close()
            conn.close()
            success_nodes += 1
        except Exception as e:
            print(f"Create BankInfo failed on {node['host']} → {e}")
    if success_nodes == 0:
        raise Exception("All nodes failed to create BankInfo")
    return f"BankInfo created on {success_nodes} node(s)"


def get_all_bankinfo() -> List[Dict[str, Any]]:
    all_results = []
    for node in nodes:
        try:
            conn = psycopg2.connect(
                host = node["host"],
                port = node["port"],
                dbname = node["dbname"],
                user = node["user"],
                password = node["password"]
            )
            cur = conn.cursor()
            cur.execute("SELECT * FROM bank_info")
            rows = cur.fetchall()
            DB = f"{node['host']}:{node['port']}/{node['dbname']}"
            for row in rows:
                all_results.append({
                    "DB": DB,
                    "id_pk": row[0],
                    "money_amount": row[1],
                    "type_mode": row[2]
                })
            cur.close()
            conn.close()
        except Exception as e:
            print(f"Get BankInfo failed on {node['host']} → {e}")
    if not all_results:
        raise Exception("No BankInfo records found")
    return all_results


def update_bankinfo(bank_id: int, money_amount: float, type_mode: str):
    updated = False
    for node in nodes:
        try:
            conn = psycopg2.connect(
                host = node["host"],
                port = node["port"],
                dbname = node["dbname"],
                user = node["user"],
                password = node["password"]
            )
            cur = conn.cursor()
            cur.execute(
                "UPDATE bank_info SET money_amount=%s, type_mode=%s WHERE id_pk=%s",
                (money_amount, type_mode, bank_id)
            )
            conn.commit()
            if cur.rowcount > 0:
                updated = True
            cur.close()
            conn.close()
        except Exception as e:
            print(f"Update BankInfo failed on {node['host']} → {e}")
    if not updated:
        raise Exception("Update failed on all nodes")
    return {"message": "BankInfo updated on all available nodes"}


def delete_bankinfo(bank_id: int):
    deleted = False
    for node in nodes:
        try:
            conn = psycopg2.connect(
                host = node["host"],
                port = node["port"],
                dbname = node["dbname"],
                user = node["user"],
                password = node["password"]
            )
            cur = conn.cursor()
            cur.execute("DELETE FROM bank_info WHERE id_pk=%s", (bank_id,))
            conn.commit()
            if cur.rowcount > 0:
                deleted = True
            cur.close()
            conn.close()
        except Exception as e:
            print(f"Delete BankInfo failed on {node['host']} → {e}")
    if not deleted:
        raise Exception("Delete failed on all nodes")
    return {"message": "BankInfo deleted from all available nodes"}


# -------------------------
# PERSONACC CRUD
# -------------------------

def create_personacc(account_id: str, password: str, person_info_id: int, bank_info_id: int):
    success_nodes = 0
    for node in nodes:
        try:
            conn = psycopg2.connect(
                host = node["host"],
                port = node["port"],
                dbname = node["dbname"],
                user = node["user"],
                password = node["password"]
            )
            cur = conn.cursor()
            cur.execute(
                "INSERT INTO person_account (account_id, password, person_info_id, bank_info_id) VALUES (%s, %s, %s, %s) RETURNING *",
                (account_id, password, person_info_id, bank_info_id)
            )
            conn.commit()
            cur.close()
            conn.close()
            success_nodes += 1
        except Exception as e:
            print(f"Create PersonAcc failed on {node['host']} → {e}")
    if success_nodes == 0:
        raise Exception("All nodes failed to create PersonAcc")
    return f"PersonAcc created on {success_nodes} node(s)"


def get_all_personacc() -> List[Dict[str, Any]]:
    all_results = []
    for node in nodes:
        try:
            conn = psycopg2.connect(
                host = node["host"],
                port = node["port"],
                dbname = node["dbname"],
                user = node["user"],
                password = node["password"]
            )
            cur = conn.cursor()
            cur.execute("SELECT * FROM person_account")
            rows = cur.fetchall()
            DB = f"{node['host']}:{node['port']}/{node['dbname']}"
            for row in rows:
                all_results.append({
                    "DB": DB,
                    "id_pk": row[0],
                    "account_id": row[1],
                    "password": row[2],
                    "person_info_id": row[3],
                    "bank_info_id": row[4]
                })
            cur.close()
            conn.close()
        except Exception as e:
            print(f"Get PersonAcc failed on {node['host']} → {e}")
    if not all_results:
        raise Exception("No PersonAcc records found")
    return all_results


def update_personacc(acc_id: int, account_id: str, password: str, person_info_id: int, bank_info_id: int):
    updated = False
    for node in nodes:
        try:
            conn = psycopg2.connect(
                host = node["host"],
                port = node["port"],
                dbname = node["dbname"],
                user = node["user"],
                password = node["password"]
            )
            cur = conn.cursor()
            cur.execute(
                "UPDATE person_account SET account_id=%s, password=%s, person_info_id=%s, bank_info_id=%s WHERE id_pk=%s",
                (account_id, password, person_info_id, bank_info_id, acc_id)
            )
            conn.commit()
            if cur.rowcount > 0:
                updated = True
            cur.close()
            conn.close()
        except Exception as e:
            print(f"Update PersonAcc failed on {node['host']} → {e}")
    if not updated:
        raise Exception("Update failed on all nodes")
    return {"message": "PersonAcc updated on all available nodes"}


def delete_personacc(acc_id: int):
    deleted = False
    for node in nodes:
        try:
            conn = psycopg2.connect(
                host = node["host"],
                port = node["port"],
                dbname = node["dbname"],
                user = node["user"],
                password = node["password"]
            )
            cur = conn.cursor()
            cur.execute("DELETE FROM person_account WHERE id_pk=%s", (acc_id,))
            conn.commit()
            if cur.rowcount > 0:
                deleted = True
            cur.close()
            conn.close()
        except Exception as e:
            print(f"Delete PersonAcc failed on {node['host']} → {e}")
    if not deleted:
        raise Exception("Delete failed on all nodes")
    return {"message": "PersonAcc deleted from all available nodes"}
