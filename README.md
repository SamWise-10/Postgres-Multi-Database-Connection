# Multi-Node PostgreSQL REST API

**ITE101 Project — Ali, Sam, Kam**

A REST API built with FastAPI that syncs data across 6 PostgreSQL database nodes. Every write (create, update, delete) is replicated to all active nodes. Reads return results from all nodes labeled by their source database.

---

## Node Layout

| Node | Host | Port | Databases |
|------|------|------|-----------|
| Kam | GATEWAY0 | PORT0 | kamdb1, kamdb2 |
| Ali | GATEWAY1 | PORT1 | alidb1, alidb2 |
| Sam | GATEWAY2 | PORT2 | samdb1, samdb2v1 |

Node IPs and ports are set in `.env` (not committed to git).

---

## Setup

**1. Clone and enter the project**
```powershell
git clone <your-repo-url>
cd postgres_vs
```

**2. Create a virtual environment**
```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

**3. Create your `.env` file**

Copy `.env.example` to `.env` and fill in the actual values:
```
GATEWAY0 = <kam_ip>
GATEWAY1 = <ali_ip>
GATEWAY2 = <sam_ip>
PORT0    = <kam_port>
PORT1    = <ali_port>
PORT2    = <sam_port>
DB_USER     = postgres
DB_PASSWORD = <shared_db_password>
```

**4. Start the server**
```powershell
uvicorn manage:app --host 0.0.0.0 --port 8000
```

> On startup, tables are automatically created on all reachable nodes. Nodes that are offline are skipped with a warning — the server still starts.

---

## API

Interactive docs available at `http://localhost:8000/docs` once the server is running.

### Student
| Method | Route | Body / Params |
|--------|-------|---------------|
| POST | `/student/` | `{ "name_": "string" }` |
| GET | `/student/` | — |
| PUT | `/student/` | `{ "student_id": int, "name_": "string" }` |
| DELETE | `/student/?student_id=1` | — |

### Person Info
| Method | Route | Body / Params |
|--------|-------|---------------|
| POST | `/person_info/` | `{ "person_name": "string", "person_email": "string" }` |
| GET | `/person_info/` | — |
| PUT | `/person_info/` | `{ "person_id": int, "person_name": "string", "person_email": "string" }` |
| DELETE | `/person_info/?person_id=1` | — |

### Bank Info
| Method | Route | Body / Params |
|--------|-------|---------------|
| POST | `/bank_info/` | `{ "money_amount": float, "type_mode": "string" }` |
| GET | `/bank_info/` | — |
| PUT | `/bank_info/` | `{ "bank_id": int, "money_amount": float, "type_mode": "string" }` |
| DELETE | `/bank_info/?bank_id=1` | — |

### Person Account
| Method | Route | Body / Params |
|--------|-------|---------------|
| POST | `/person_acc/` | `{ "account_id": "string", "password": "string", "person_info_id": int, "bank_info_id": int }` |
| GET | `/person_acc/` | — |
| PUT | `/person_acc/` | `{ "acc_id": int, "account_id": "string", "password": "string", "person_info_id": int, "bank_info_id": int }` |
| DELETE | `/person_acc/?acc_id=1` | — |

---

## Project Structure

```
postgres_vs/
├── manage.py               # App entry point
├── end_points.py           # Routes and request/response models
├── controllers.py          # CRUD logic (runs on all nodes)
├── connection.py           # Node list (reads from .env)
├── database_initializer.py # Creates tables on startup
├── requirements.txt        # Dependencies
├── .env.example            # Environment variable template
└── .gitignore
```
