# Solution

**Flag:** `disorientation{u6729}`.

## Description

This problem is inspired by [cache timing-attacks](https://en.wikipedia.org/wiki/Cache_timing_attack). If you tried to derive the solution by checking the value of students' grades, you will very quickly remember that everyone's grades are set to 100, so purely from the information derived as intended by the LOAD calls to the system won't help us here. Thus, we need to find [side channels](https://en.wikipedia.org/wiki/Side-channel_attack), which are essentially unintentional leakage of secret information through unintended channels.

First, let's copy our C file here for convenience. The headerfile isn't really important, but it is there to provide API calls to the old server of the grade system.

```c
#include <stdlib.h>
#include <stdio.h>
#include <string.h>
#include "utils.h"

#define NUM_STUDENTS 10000

//You may assume each value here are initialised to -1.
int local_cache[NUM_STUDENTS];

/**
* You may assume the validity of UID had been checked by 
* the caller of this function.
*/
int load(int uid){
    if(local_cache[uid] == -1){
        return load_from_old_server(uid);
    }else{
        return local_cache[uid];
    }
}

/**
* You may assume the validity of UID and grades had been checked by 
* the caller of this function.
*/
void store(int uid, int grades){
    store_to_old_server(uid, grades);
    local_cache[uid] = grades;
}
```

So what does this thing do? Well obviously, `load` and `store` reads and writes grades respectively, but there is more than that going on. First, what does the array `local_cache` do? When we do a `store` operation, both `local_cache` and the older server gets updated with the new grade. Then, take a look at the `load` operation. If `local_cache` is -1 at the location of the UID, then we will do a load from the old server, otherwise simply return the value held in `local_cache`. 

It's easy to see that a `load` to a uid `u` will be derived from `local_cache` if and only if a `store` to `u` had been conducted previously. Since the first thing that happened when this server came online was the attack, `local_cache` only contains meaningful grades of students whose grades had been malicious edited. If we can differentiate between a load from `local_cache` and a load from the old server, we will be able to find the lowest UID which had been affected, which leads to our flag. 

But how do we do that? The answer is **timing**. If we are loading from another server, there must be a longer latency. This comes both from intuition, and the subtle hint in the problem description 
> This system used to process grades is newly implemented by the school, because the old system was too slow.

Indeed, you can confirm that loading `0000` is notably slower than loading `9999`, and it is easy to differentiate, only based on the timing, which load came from `local_cache`. Now, we need to find the **lowest UID which came from `local_cache`**. To do this, we use a binary-search-like approach, if a load is fast, we try to load a lower UID. If the load is slow, we try to load a higher UID. While doing this, we keep track of a lower and upper bound on the UID, which we improve iterably, until we find a `u` such that `LOAD u` is slow but `LOAD u+1` is fast. In that case, we have found our flag.

## Motivation

Often times, system designers forget about side-channels, they forget that information can be leaked through things like timing. Here, the `local_cache` array acts like a *cache* for the grades held in the old server, caches are when you keep frequently accessed things closer to you than the main storage. Caches are very important in computer systems, as it drastically improves memory access times. However just like the `local_cache` array, caches are also subject to side-channel attacks, and significant research had been conducted to mitigate against them.