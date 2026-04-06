# Build
In this folder, include any files used for building the challenge, e.g. `Dockerfile`s, deployment scripts, config. 

**To build:**

docker build --no-cache -t java-brew-cafe .

**To run:**

docker run -p 3000:3000 java-brew-cafe
(The node server listens to port 3000, replace the second port with the port to be exposed to the player)

**To view admin password:**
docker logs [container id]
*This shouldn't be needed as the password is randomly generated each time when run.*
