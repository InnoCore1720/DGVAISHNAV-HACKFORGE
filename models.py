from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    phone = Column(String, unique=True)
    password = Column(String)

class Group(Base):
    __tablename__ = "groups"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    owner_id = Column(Integer, ForeignKey("users.id"))

class Contact(Base):
    __tablename__ = "contacts"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    name = Column(String)
    phone = Column(String)
    relationship = Column(String)  
    # roommate / friend / bestfriend / family / relative
from sqlalchemy import Column, Integer, String, ForeignKey, Float
from database import Base

class Expense(Base):
    __tablename__ = "expenses"

    id = Column(Integer, primary_key=True)
    group_id = Column(Integer)
    created_by = Column(Integer)
    title = Column(String)
    type = Column(String)  
    # food / equal
    total_amount = Column(Float)

class ExpenseItem(Base):
    __tablename__ = "expense_items"

    id = Column(Integer, primary_key=True)
    expense_id = Column(Integer)
    name = Column(String)
    price = Column(Float)

class ItemSelection(Base):
    __tablename__ = "item_selections"

    id = Column(Integer, primary_key=True)
    expense_item_id = Column(Integer)
    user_id = Column(Integer)

class Balance(Base):
    __tablename__ = "balances"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    group_id = Column(Integer)
    amount = Column(Float)  
from sqlalchemy import Boolean

class ReminderLog(Base):
    __tablename__ = "reminder_logs"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    balance_amount = Column(Float)
    sent = Column(Boolean, default=False)
class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True)
    from_user = Column(Integer)
    to_user = Column(Integer)
    amount = Column(Float)
    status = Column(String)  
    # initiated / completed / cancelled
    reference = Column(String)


