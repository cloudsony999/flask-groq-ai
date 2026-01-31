from dotenv import *
import os


 
def myinfo():
    load_dotenv()
    key=os.getenv('GROQ_API_KEY')
    return key
