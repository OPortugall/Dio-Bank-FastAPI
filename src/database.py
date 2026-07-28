import databases
import sqlalchemy as sa

from src.config import settings

database = databases.Database(settings.database_url)
metadata = sa.MetaData()

connect_args = (
     {} if settings.environment == "production" else {"check_same_thread": False}
 )
 engine = sa.create_engine(settings.database_url, connect_args=connect_args)
