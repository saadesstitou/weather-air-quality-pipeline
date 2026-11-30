from sqlalchemy import create_engine #set connection to database مسؤول على إنشاء الاتصال
from src.utils import config
engine = create_engine(f"postgresql://{config.DB_USER}:{config.DB_PASSWORD}@{config.DB_HOST}:{config.DB_PORT}/{config.DB_NAME}")