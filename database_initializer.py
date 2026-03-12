from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from connection import nodes
from sqlalchemy import *

def create_tables():
    for node in nodes:
        try:
            engine = create_engine(f"postgresql://{node['user']}:{node['password']}@{node['host']}:{node['port']}/{node['dbname']}")
            Base = declarative_base()
            
            class Student(Base):
                __tablename__ = "student"
                student_id = Column(Integer, primary_key=True, autoincrement=True)
                name_ = Column(TEXT)

            class PersonInfo(Base):
                __tablename__ = "person_info"
                id_pk = Column(Integer, primary_key=True, autoincrement=True)
                person_name = Column(Text)
                person_email = Column(Text, unique=True)
                accounts = relationship("PersonAcc", back_populates="person_info")

            class BankInfo(Base):
                __tablename__ = "bank_info"
                id_pk = Column(Integer, primary_key=True, autoincrement=True)
                money_amount = Column(Float)
                type_mode = Column(Text)
                accounts = relationship("PersonAcc", back_populates="bank_info")
            
            class PersonAcc(Base):
                __tablename__ = "person_account"
                id_pk = Column(Integer, primary_key=True, autoincrement=True)
                account_id = Column(Text, unique=True)
                password = Column(Text)
                person_info_id = Column(Integer, ForeignKey("person_info.id_pk"))
                bank_info_id = Column(Integer, ForeignKey("bank_info.id_pk"))
                person_info = relationship("PersonInfo", back_populates="accounts")
                bank_info = relationship("BankInfo", back_populates="accounts")
                
            Base.metadata.create_all(engine)
        except Exception as e:
            print(f"Failed on {node['host']}:{node['port']}/{node['dbname']} → {e}")