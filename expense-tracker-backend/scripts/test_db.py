from app.database import engine
try: 
    with engine.connect() as conn:
          result = conn.execute("SELECT 1")
          print("DB Connection OK: ", result.scalar())
except Exception as e:
     print ("DB connection failed" , e)

     