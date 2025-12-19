from apscheduler.schedulers.background import BackgroundScheduler
from sqlalchemy.orm import Session
from database import SessionLocal
from models import Balance, Contact, ReminderLog
from notifications import generate_message
import datetime

def run_daily_reminders():
    db: Session = SessionLocal()

    balances = db.query(Balance).filter(Balance.amount > 0).all()

    for bal in balances:
        contact = db.query(Contact).filter(Contact.user_id == bal.user_id).first()
        if not contact:
            continue

        message = generate_message(
            contact.name,
            contact.relationship,
            bal.amount
        )

        print(f"[8PM REMINDER] → {message}")

        db.add(ReminderLog(
            user_id=bal.user_id,
            balance_amount=bal.amount,
            sent=True
        ))

    db.commit()
    db.close()

def start_scheduler():
    scheduler = BackgroundScheduler()
    scheduler.add_job(
        run_daily_reminders,
        trigger="cron",
        hour=20,
        minute=0
    )
    scheduler.start()
