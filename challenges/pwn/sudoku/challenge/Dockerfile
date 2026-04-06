FROM rust:slim-trixie as build

COPY sudoku .
RUN cargo build --release
RUN target/release/generator

FROM debian:trixie-slim as chroot

RUN /usr/sbin/useradd --no-create-home -u 1000 user

COPY --from=build target/release/server /home/user/server
COPY --from=build *.txt /home/user

FROM gcr.io/kctf-docker/challenge@sha256:9f15314c26bd681a043557c9f136e7823414e9e662c08dde54d14a6bfd0b619f

COPY --from=chroot / /chroot

COPY nsjail.cfg /home/user/

CMD kctf_setup && \
    kctf_drop_privs \
    socat \
      TCP-LISTEN:1337,reuseaddr,fork \
      EXEC:"nsjail --config /home/user/nsjail.cfg -- /home/user/server"

