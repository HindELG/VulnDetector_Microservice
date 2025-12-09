from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import yaml

# 1. Charger la configuration
try:
    with open("config.yaml", 'r') as f:
        config = yaml.safe_load(f)
except FileNotFoundError:
    raise FileNotFoundError("config.yaml non trouvé.")

SQLALCHEMY_DATABASE_URL = config["database"]["uri"]

# 2. Créer l'Engine (Moteur de connexion)
engine = create_engine(
    SQLALCHEMY_DATABASE_URL
)

# 3. Créer une session locale
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 4. Base pour les modèles
Base = declarative_base()

# Fonction pour obtenir une session de DB
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()