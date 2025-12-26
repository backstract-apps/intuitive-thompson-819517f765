

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-5579d2428acb4fc394da6f1299865413-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY3Mzc0NTMsInAiOnsicm9hIjp7Im5zIjpbIjdiM2VkMmYxLTAyMTEtNDY0Yi04YWU1LWVkNDRhYmMzYmIxMiJdfSwicnciOnsibnMiOlsiN2IzZWQyZjEtMDIxMS00NjRiLThhZTUtZWQ0NGFiYzNiYjEyIl19fSwicmlkIjoiZTIwOWVlY2EtNjI1Yy00MTg1LTkzYmYtODY3NTEzOTViOTBmIn0.2Mc3pSPAZTg9iSkj0s-Ai9FfQTBOO87IUe3njN7ZEe7QS02sbUwWqoWF6FL7XAP0NSRc9bQPQMN2sbD-HtgIAQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

