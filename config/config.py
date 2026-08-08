import os

class Config:
    BASE_URL = os.getenv("BASE_URL", "https://www.saucedemo.com")
    
    # Massas de Teste
    USER_STANDARD = "standard_user"
    USER_LOCKED = "locked_out_user"
    PASSWORD_ALL = "secret_sauce"