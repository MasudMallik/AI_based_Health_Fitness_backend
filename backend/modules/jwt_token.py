from jwt import encode,decode
from dotenv import load_dotenv
import os
from datetime import datetime,timedelta

load_dotenv()

sk=(os.getenv("SECRET_KEY"))
alg=(os.getenv("ALGORITHM"))

def create_token(data:dict):
    user_data=data.copy()
    user_data["iat"]=datetime.utcnow()
    user_data["exp"]=datetime.utcnow()+timedelta(minutes=20)
    try:
        token=encode(user_data,key=sk,algorithm=alg)
    except Exception as e:
        return {"token":False,"reason":e}
    else:
        return {"token":True,"value":token}

def decode_token(token:str):
    try:
        data=decode(token,key=sk,algorithms=[alg])
    except Exception as e:
        return {"data":False,"reason":e}
    else:
        return {"data":True,"value":data}

