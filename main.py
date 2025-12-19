from fastapi import FastAPI
from database import Base, engine
from routes import users, groups, contacts

Base.metadata.create_all(bind=engine)

app = FastAPI(title="SocialTab Backend")

app.include_router(users.router, prefix="/users")
app.include_router(groups.router, prefix="/groups")
app.include_router(contacts.router, prefix="/contacts")

@app.get("/")
def root():
    return {"status": "SocialTab backend running"}


from routes import expenses
app.include_router(expenses.router, prefix="/expenses")
from scheduler import start_scheduler
from routes import reminders

start_scheduler()
app.include_router(reminders.router, prefix="/reminders")
from routes import payments
app.include_router(payments.router, prefix="/payments")


