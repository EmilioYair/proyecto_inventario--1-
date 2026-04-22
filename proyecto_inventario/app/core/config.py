from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field 

class Config(BaseSettings):
    # PRUEBA1 = "hola"
    supabase_url:str = Field(default="", alias="SUPABASE_URL")
    supabase_key:str = Field(default="", alias="SUPABASE_KEY") 
    supabase_schema:str = Field(default="public", alias="SUPABASE_SCHEMA")
    supabase_table:str = Field(default="product", alias="SUPABASE_TABLE")
    allowed_origins:list[str] = Field(default=[], alias="ALLOWED_ORIGINS")

    model_config = SettingsConfigDict(
        env_file = ".env",
        env_file_encoding = "utf-8",
        extra = "ignore" # EL valor por default es: forbid 
    )

config = Config()
print(config.allowed_origins)