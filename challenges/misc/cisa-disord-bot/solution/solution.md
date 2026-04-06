# Solution

We need to find the flag within the repo.

At first we can look through the repo but nothing can be found at first.

However, we have access to the .git folder! This means we can inspect git operations done recently with `git reflog`.

In the history we can see that Bob rebased and edited Alice's initial discord implementation.

If we check out that commit, we can see the config.json file and can read it gaining the flag.

