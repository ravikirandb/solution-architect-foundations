import time

primary_db = {"name": "Primary DB", "latency": 0.20}
replica_db = {"name": "Replica DB", "latency": 0.05}

def write(data):
    print(f"[WRITE] → {primary_db['name']} : {data}")
    time.sleep(primary_db["latency"])
    print("Write done ✅\n")

def read(query):
    print(f"[READ] → {replica_db['name']} : {query}")
    time.sleep(replica_db["latency"])
    print("Read done ✅\n")

def db_router(request_type, payload):
    if request_type.lower() == "write":
        write(payload)
    elif request_type.lower() == "read":
        read(payload)
    else:
        print("❌ Invalid request type\n")

# Test Requests
db_router("write", "INSERT ORDER #2001")
db_router("read", "SELECT * FROM orders WHERE order_id=2001")
db_router("read", "SELECT COUNT(*) FROM orders")
db_router("write", "UPDATE ORDER #2001 STATUS='Shipped'")
