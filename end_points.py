from fastapi import APIRouter, HTTPException
from fastapi.concurrency import run_in_threadpool
from typing import List, Dict, Any
from pydantic import BaseModel
from controllers import *

# -------------------------
# Pydantic Models
# -------------------------

# STUDENT
class CreateStudentModel(BaseModel):
    name_: str

class UpdateStudentModel(BaseModel):
    student_id: int
    name_: str

# PERSONINFO
class CreatePersonInfoModel(BaseModel):
    person_name: str
    person_email: str

class UpdatePersonInfoModel(BaseModel):
    person_id: int
    person_name: str
    person_email: str

# BANKINFO
class CreateBankInfoModel(BaseModel):
    money_amount: float
    type_mode: str

class UpdateBankInfoModel(BaseModel):
    bank_id: int
    money_amount: float
    type_mode: str

# PERSONACC
class CreatePersonAccModel(BaseModel):
    account_id: str
    password: str
    person_info_id: int
    bank_info_id: int

class UpdatePersonAccModel(BaseModel):
    acc_id: int
    account_id: str
    password: str
    person_info_id: int
    bank_info_id: int

# -------------------------
# Routers
# -------------------------

StudentRouter = APIRouter(prefix="/student", tags=["Student"])
PersonInfoRouter = APIRouter(prefix="/person_info", tags=["Person Information"])
BankInfoRouter = APIRouter(prefix="/bank_info", tags=["Bank Information"])
PersonAccRouter = APIRouter(prefix="/person_acc", tags=["Person Account"])


# -------------------------
# STUDENT ENDPOINTS
# -------------------------

@StudentRouter.post("/")
async def create_student_endpoint(student: CreateStudentModel):
    try:
        result = await run_in_threadpool(create_student, student.name_)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@StudentRouter.get("/")
async def read_student_endpoint():
    try:
        result = await run_in_threadpool(get_all_students)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@StudentRouter.put("/")
async def update_student_endpoint(student: UpdateStudentModel):
    try:
        result = await run_in_threadpool(update_student, student.student_id, student.name_)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@StudentRouter.delete("/")
async def delete_student_endpoint(student_id: int):
    try:
        result = await run_in_threadpool(delete_student, student_id)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# -------------------------
# PERSONINFO ENDPOINTS
# -------------------------

@PersonInfoRouter.post("/")
async def create_person_info_endpoint(person_info: CreatePersonInfoModel):
    try:
        result = await run_in_threadpool(
            create_personinfo,
            person_info.person_name,
            person_info.person_email
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@PersonInfoRouter.get("/")
async def read_person_info_endpoint():
    try:
        result = await run_in_threadpool(get_all_personinfo)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@PersonInfoRouter.put("/")
async def update_person_info_endpoint(person_info: UpdatePersonInfoModel):
    try:
        result = await run_in_threadpool(
            update_personinfo,
            person_info.person_id,
            person_info.person_name,
            person_info.person_email
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@PersonInfoRouter.delete("/")
async def delete_person_info_endpoint(person_id: int):
    try:
        result = await run_in_threadpool(delete_personinfo, person_id)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# -------------------------
# BANKINFO ENDPOINTS
# -------------------------

@BankInfoRouter.post("/")
async def create_bank_info_endpoint(bank_info: CreateBankInfoModel):
    try:
        result = await run_in_threadpool(create_bankinfo, bank_info.money_amount, bank_info.type_mode)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@BankInfoRouter.get("/")
async def read_bank_info_endpoint():
    try:
        result = await run_in_threadpool(get_all_bankinfo)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@BankInfoRouter.put("/")
async def update_bank_info_endpoint(bank_info: UpdateBankInfoModel):
    try:
        result = await run_in_threadpool(update_bankinfo, bank_info.bank_id, bank_info.money_amount, bank_info.type_mode)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@BankInfoRouter.delete("/")
async def delete_bank_info_endpoint(bank_id: int):
    try:
        result = await run_in_threadpool(delete_bankinfo, bank_id)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# -------------------------
# PERSONACC ENDPOINTS
# -------------------------

@PersonAccRouter.post("/")
async def create_person_acc_endpoint(acc: CreatePersonAccModel):
    try:
        result = await run_in_threadpool(
            create_personacc,
            acc.account_id,
            acc.password,
            acc.person_info_id,
            acc.bank_info_id
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@PersonAccRouter.get("/")
async def read_person_acc_endpoint():
    try:
        result = await run_in_threadpool(get_all_personacc)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@PersonAccRouter.put("/")
async def update_person_acc_endpoint(acc: UpdatePersonAccModel):
    try:
        result = await run_in_threadpool(
            update_personacc,
            acc.acc_id,
            acc.account_id,
            acc.password,
            acc.person_info_id,
            acc.bank_info_id
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    

@PersonAccRouter.delete("/")
async def delete_person_acc_endpoint(acc_id: int):
    try:
        result = await run_in_threadpool(delete_personacc, acc_id)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# -------------------------
# Return all routers
# -------------------------

def get_all_routers():
    return [StudentRouter, PersonInfoRouter, BankInfoRouter, PersonAccRouter]