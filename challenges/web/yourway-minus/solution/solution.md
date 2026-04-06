# Solution

# Find the true backend

There's an unauthenticated backend that can be found via DNS. Using a tool like dnsdumpster, or the DNSimple home page (seems to be broken at the moment), or by looking at reverse DNS for the IP of the webpage, you can find the subdomain of this unauthenticated backend.

# Find the unauthenticated route

To start, nothing is known about this backend or its routes, but there are OpenAPI JSON and YAML specs published at /openapi.json and /openapi.yaml respectively. From there, the user GET route can be found, and you can enumerate of user IDs until you find the one with the flag.

