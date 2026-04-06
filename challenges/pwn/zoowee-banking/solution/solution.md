# Solution

`phisher.py` tells us the port is `1571` and that it is expecting base64 encoded
data which will be deserialized by `pickle`. The python `pickle` module is known
to be unsafe and you can achieve remote code execution by overriding the `__reduce__`
method of a class then encoding it. Python will run the function with args
encoded in the return value of `__reduce__`.

`solution.py` makes a payload that will immediately run `pty.spawn("/bin/sh")`.
Copy the base64 string and send it through using netcat and you will get a shell.

Use `cat flag.txt` to get the flag.