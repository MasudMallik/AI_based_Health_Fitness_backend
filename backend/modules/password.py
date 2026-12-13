from bcrypt import checkpw,hashpw,gensalt
from fastapi import APIRouter

router=APIRouter(
    prefix="/password",
    tags=["password_gen"]
)

def hashed_password(old_password:str)->bytes:
    try:
        new_password=hashpw(old_password.encode("UTF-8"),gensalt(18))
    except Exception as e:
        return {"password":False,"reason":e}
    else:
        return{"password":True,"hashed_password":new_password}

def decode_password(hashed:bytes,password:str)->bool:
    return checkpw(password.encode("UTF-8"),hashed)


@router.post("/hash")
def hash(password:str):
    return {"password":hashed_password(password)}

@router.post("/decode")
def dec(old:str,hash:str):
    return {"check":decode_password(hash,old)}