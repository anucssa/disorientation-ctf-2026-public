# Build

A simple dockerised TCP server must be setup. 

## Build Instructions 

I've written scripts to do it, make sure Docker daemon is running, then 
simply run `./build.sh` to build the docker container, and `./run.sh` to
run it. If you want to run several containers, the specific command in each
shellscript may need to be modified. 

## Implementation Details

`server.py` sets up a TCP server, which handles a single client connection
and runs `./app` on each `LOAD` call (where `app` is the compiled binary
of `load.c`). Since the server is not multi-threaded, to handle multiple
users, we may need to create multiple containers on the infra. 