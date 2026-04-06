# Solution

The hint given in the description is that maybe the 'robots' have the key, which corresponds to the robots.txt file accessible to external users.

The robots.txt file contains a disallowed address, which links to an audit.log file. The said file contains the contents:


note to self - upgrade ASAP
n multiplier 2, x509

npm audit report

json-web-token  <=3.1.1
Severity: high
json-web-token library is vulnerable to a JWT algorithm confusion attack - https://github.com/advisories/GHSA-4xw9-cx39-r355
fix available via `npm audit fix`
node_modules/json-web-token

1 high severity vulnerability


The first part of the file will be important later, while the second part of the file links to a github advisory about a vulnerability in a jwt library.

If you visit the advisory, one would be able to see the exploit path intended for this challenge.

If the user creates two random accounts, a jwt will be generated and 'leaked' to the user (I say leaked, but it is intentional behaviour of the chall to make the solve easier)

By collecting the two tokens, you would use the script (https://github.com/silentsignal/rsa_sign2n/blob/release/standalone/jwt_forgery.py) in the format:

python3 jwt_forgery.py token1 token2 

and this will generate 4 different public keys.

To exploit the signing algorithm, you would change the JWT to the HS256 algorithm, and modify contents of your liking at https://jwt.io/ (Intended solution is to modify user account to change the admin field to true)

Copy the resulting token, and use the tool at (https://github.com/ticarpi/jwt_tool) in order to sign the token, with the cli usage:

python3 /opt/jwt_tool/jwt_tool.py --exploit k -pk public_key token

The hint given in part 1 of the audit.log file should help in regards to which of the 4 keys to use. 