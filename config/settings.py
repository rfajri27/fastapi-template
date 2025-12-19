from jwt import algorithms
from pydantic_settings import BaseSettings, SettingsConfigDict
import logging

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

class Settings(BaseSettings):

    # App Info
    app_name: str
    app_env: str
    app_version: str
    app_port: str
    allowed_origins: str

    # Redis
    redis_host: str
    redis_port: int
    redis_username: str
    redis_password: str
    redis_ratelimit: int
    
    
    # Database
    db_user: str
    db_pass: str
    db_host: str
    db_port: int
    db_name: str
    db_ssl: bool


    # API Auth
    secret_key: str
    jwt_secret_key: str
    algorithm: str
    expires_delta: int

    model_config = SettingsConfigDict(env_file=".env")

    def __getitem__(self, item):
        return getattr(self, item)


env = Settings()
