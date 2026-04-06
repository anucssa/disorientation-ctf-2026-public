sudo docker build -t spilt . && \
    sudo docker run --privileged -d -p 1337:1337 --name spilt spilt && \
    sudo docker cp spilt:/chroot/home/user/vuln ../ctf/
    sudo chown -R justjay:justjay ../ctf/
#    patchelf --set-interpreter ${PWD}/../ctf/ld-2.31.so --set-rpath ${PWD}/../ctf ../ctf/vuln
