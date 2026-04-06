# You won't be able to actually build the binary as we haven't provided some files.
# This file is given so that you can see how the binary was built on our server :)

gcc -DDISALLOW_ADMIN -no-pie -O0 vuln.c debuglib.c -o vuln
