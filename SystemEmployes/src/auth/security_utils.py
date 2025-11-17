from utils.common import bc

def hash_password(password: str) -> str:
    salt = bc.gensalt(rounds=12)

    pw_hash = bc.hashpw(password.encode('utf-8'), salt)

    return pw_hash.decode('utf-8')

def verify_password(password: str, hashed: str) -> bool:
    try:
        return bc.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))
    except:
        return False