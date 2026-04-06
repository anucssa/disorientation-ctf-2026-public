FROM debian:bullseye-slim as build

RUN apt-get update && apt-get install -y gcc

COPY vuln.c .

RUN gcc vuln.c -o vuln \
        -no-pie -fno-stack-protector -Wl,-z,norelro -O0

FROM debian:bullseye-slim as chroot

RUN /usr/sbin/useradd --no-create-home -u 1000 user

COPY flag.txt /home/user/
COPY --from=build vuln /home/user/

FROM gcr.io/kctf-docker/challenge@sha256:9f15314c26bd681a043557c9f136e7823414e9e662c08dde54d14a6bfd0b619f

COPY --from=chroot / /chroot

COPY nsjail.cfg /home/user/

CMD kctf_setup && \
    kctf_drop_privs \
    socat \
      TCP-LISTEN:1337,reuseaddr,fork \
      EXEC:"nsjail --config /home/user/nsjail.cfg -- /home/user/vuln"
