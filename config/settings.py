import yaml

from pydantic_settings import BaseSettings
from pydantic import ConfigDict



def load_yaml(file_path):
    with open(file_path, 'r') as f:
        return yaml.safe_load(f)

yaml_config = load_yaml('config/config.yaml')


db = yaml_config["database"]
log = yaml_config["logging"]

class DatabaseSettings(BaseSettings):
    host: str = db["host"]
    port: int = db["port"]
    db_user: str = db["db_user"]
    db_password: str = db["db_password"]
    db_name: str = db["db_name"]
    driver: str = db["driver"]
    pool_size: int = db["pool_size"]
    max_overflow: int = db["max_overflow"]
    pool_timeout: int = db["pool_timeout"]
    pool_recycle: int = db["pool_recycle"]

    model_config = ConfigDict(
        env_prefix="DB_",
        env_file=".env",
        extra="ignore"  
    )#type: ignore


class LoggingSettings(BaseSettings):
    LOG_LEVEL: str = log["LOG_LEVEL"]
    FORMAT: str = log["FORMAT"]
    FILE: str = log["FILE"]
    MAX_BYTES: int = log["MAX_BYTES"]
    BACKUP_COUNT: int = log["BACKUP_COUNT"]

    model_config = ConfigDict(
        env_prefix="LOG_",
        env_file=".env",
        extra="ignore"
    )#type: ignore

database_settings = DatabaseSettings()
logging_settings = LoggingSettings()



