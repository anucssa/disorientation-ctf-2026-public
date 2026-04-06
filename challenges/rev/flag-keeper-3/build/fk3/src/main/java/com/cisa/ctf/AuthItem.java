package com.cisa.ctf;

public record AuthItem(String username, String password) {

    @Override
    public boolean equals(Object obj) {
        if(!(obj instanceof AuthItem authItem)) return false;
        return authItem.username.equals(username) && authItem.password.equals(password);
    }
}
