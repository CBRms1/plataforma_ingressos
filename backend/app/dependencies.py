# dependencias do projeto como get_db e verify_token
from app.database import SessionLocal

def get_session() -> object:
    with SessionLocal() as session:
            yield session