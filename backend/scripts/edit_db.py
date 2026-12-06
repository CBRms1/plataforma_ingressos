from app.database import SessionLocal
from app.models.user import User

with SessionLocal() as db:
    user = db.query(User).filter(User.id==1).first()
    if user is None:
        print("Usuário não encontrado")
    else:
        db.delete(user)
        db.commit()
        print(f"Usuário {user.id} removido")
        
# rodar na raiz (backend)
# python3 -m scripts.edit_db