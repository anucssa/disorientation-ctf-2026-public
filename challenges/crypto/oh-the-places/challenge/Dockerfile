FROM python:3.12-slim as chroot

RUN /usr/sbin/useradd --no-create-home -u 1000 user

COPY chal.py /home/user/chal.py

FROM gcr.io/kctf-docker/challenge@sha256:9f15314c26bd681a043557c9f136e7823414e9e662c08dde54d14a6bfd0b619f

COPY --from=chroot / /chroot

COPY nsjail.cfg /home/user/

CMD kctf_setup && \
    kctf_drop_privs \
    socat \
      TCP-LISTEN:1337,reuseaddr,fork \
      EXEC:"nsjail --config /home/user/nsjail.cfg --env 'KEY=j7y0£J9gFrxm4jA' --env 'FLAG=disorientation{B4ck_to-Th3-dr4W1ng-P4D}' -- /usr/local/bin/python3 /home/user/chal.py"

