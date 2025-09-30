import os
from datetime import timedelta
from dotenv import load_dotenv

load_dotenv()

class JWTConfig:
    
    # JWT Secret Key - should be in your .env file
    JWT_SECRET_KEY = os.getenv('JWT_SECRET_KEY', 'de3a21c32dd61b24e6d3784f9b4626a')
    
    # Token expiration times
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=1)  # Access token expires in 1 hour
    JWT_REFRESH_TOKEN_EXPIRES = timedelta(days=30)  # Refresh token expires in 30 days
    
    # JWT Algorithm
    JWT_ALGORITHM = 'HS256'
    
    # JWT Token location (where to look for tokens in requests)
    JWT_TOKEN_LOCATION = ['headers']
    
    # JWT Header configuration
    JWT_HEADER_NAME = 'Authorization'
    JWT_HEADER_TYPE = 'Bearer'