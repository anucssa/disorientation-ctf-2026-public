package com.cisa.ctf;

public interface AbstractAuthenticator {

    default boolean auth(String username, String password){
        return auth(new AuthItem(username, password));
    }

    boolean auth(AuthItem authItem);

}
