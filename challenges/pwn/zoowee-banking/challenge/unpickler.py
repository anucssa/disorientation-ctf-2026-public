import pickle
import sys
import base64

while True:
    try:
        print("Waiting for b64")
        data_in = input()
        unpickled = pickle.loads(base64.b64decode(data_in.encode('utf-8')))
        print(f"Loaded {unpickled}. Storing in database...")
    except EOFError:
        break
    except Exception as error:
        print("Error:", error)
        exit(1)
