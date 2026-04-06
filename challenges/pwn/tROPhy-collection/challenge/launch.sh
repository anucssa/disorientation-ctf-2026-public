#!/bin/sh

# copy the initial state into a RW section, config.txt is symlinked here in the docker file
echo -n "zoowee blubberworth" > /tmp/config.txt
./vuln

