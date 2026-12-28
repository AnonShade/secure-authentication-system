import hashlib
import secrets
import hmac

dummy_password = secrets.token_urlsafe(32)

def hash_password(password) :

     salt = secrets.token_bytes(16)
     pass_encoded = password.encode('utf-8')
     pass_hash = hashlib.pbkdf2_hmac(
          
          'sha256',
          pass_encoded,       
          salt,
          600000
          
          )
     
     return pass_hash , salt

dummy_hash , dummy_salt = hash_password(dummy_password)

def verify_password(password,salt,pass_hash) :
     new_pass_encoded = password.encode('utf-8')
     new_pass_hash = hashlib.pbkdf2_hmac(

          'sha256',
          new_pass_encoded,
          salt,
          600000
          
          )
     if hmac.compare_digest(new_pass_hash,pass_hash) :
          return True
     return False