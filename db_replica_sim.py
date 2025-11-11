import time
import random

primary_db={"name":"Primary DB","latency":0.20}
replica_db={"name":"Replica DB","latency":0.05}

def write_to_db(data):
    print(f"Writing '{data}' to {primary_db['name']}...")
    time.sleep(primary_db['latency'])
    print("Write complete \n")

def read_from_db(use_replica=True):
    if use_replica:
        print(f"Reading from {replica_db['name']}...")    
        time.sleep(replica_db['latency'])
    else:
        print(f"Reading from {primary_db['name']}...")
        time.sleep(primary_db['latency'])

    print("Read complete \n")

#Simulate workload
write_to_db("Order #1001")
read_from_db(use_replica=True)
read_from_db(use_replica=False)