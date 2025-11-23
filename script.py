import os
from dotenv import load_dotenv
load_dotenv()
print('Hello, World!')
print(os.getenv('SECRET_KEY'))


