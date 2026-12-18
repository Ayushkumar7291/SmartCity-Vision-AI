from sqlalchemy import create_engine, Column, Integer, String, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime
from pathlib import Path

DATABASE_DIR = Path("data")
DATABASE_DIR.mkdir(exist_ok=True)

DATABASE_URL = "sqlite:///data/traffic.db"

engine = create_engine(DATABASE_URL)
Base = declarative_base()


class TrafficRecord(Base):
    __tablename__ = "traffic_records"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, default=datetime.now)
    total_vehicles = Column(Integer, default=0)
    cars = Column(Integer, default=0)
    motorcycles = Column(Integer, default=0)
    buses = Column(Integer, default=0)
    trucks = Column(Integer, default=0)
    density = Column(String)
    congestion = Column(String)


Base.metadata.create_all(bind=engine)

SessionLocal = sessionmaker(bind=engine)


def save_record(data):
    session = SessionLocal()

    try:
        record = TrafficRecord(**data)
        session.add(record)
        session.commit()
    finally:
        session.close()


def get_records():
    session = SessionLocal()

    try:
        return session.query(TrafficRecord).order_by(
            TrafficRecord.timestamp.desc()
        ).all()
    finally:
        session.close()
