import os
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+psycopg2://postgres:Test105*@db:5432/product_db")
JWT_SECRET = os.getenv("JWT_SECRET", "VERY_SECRET_KEY")
JWT_ALGORITHM = os.getenv("JWT_ALGORITHM", "HS256")
PORT = int(os.getenv("PORT", 8002))
