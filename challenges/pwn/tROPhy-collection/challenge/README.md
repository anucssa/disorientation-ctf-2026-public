# Build
In this folder, include any files used for building the challenge, e.g. `Dockerfile`s, deployment scripts, config. 

Please list any build instructions in this file.

> Build and run from Dockerfile:
```bash
docker build --platform=linux/386 -t trophies .
docker run -d -p 1346:1346 --name trophies trophies
```
