#include <stdlib.h>
#include <stdio.h>
#include <string.h>
#include <unistd.h>

/*
The purpose of this C program is to simulate our server that holds grades, as well as the delay.
*/

/*
Increase this number if more time-latency between cache-miss and cache-hit is
desired (running docker in local machine and attempting to break this CTF should
be easier than reality, where students will need to nc or ssh onto a server,
with a constant latency added to their queries).

Similarly, decrease this number to make the challenge less obvious.
*/
#define NUM_STUDENTS 10000 //Ten thousand students
#define DELAY 800000 // 0.8 seconds (its in microseconds)
#define SECRET 6729 //do NOT expose, flag is disorientation{u6729}

int main(void){
    setbuf(stdout, NULL);

    while(1){
        
        char *line = NULL;
        size_t size;
        if(getline(&line, &size, stdin) == -1){
            printf("Invalid command.\n");
            continue;
        }
        
        if(strncmp(line, "exit\n", strlen(line)) == 0){
            printf("Have a nice day.\n");
            exit(EXIT_SUCCESS);
        }
        
        char *tok = strtok(line, " ");
        
        if(strncmp(tok, "load", strlen(tok)) != 0){
            printf("Invalid command.\n");
            continue;
        } 
        
        tok = strtok(NULL, " "); 
        
        char *end;
        long uid = strtol(tok, &end, 10);
        
        if(*end != '\0' && *end != '\n'){
            goto INVALID;
        }
        
        if(uid < 0 || uid >= NUM_STUDENTS){
            INVALID:
                printf("Error: Invalid UID.\n");
                continue;
        }
        
        if(uid < SECRET){
            usleep(DELAY);
        }
        
        printf("Grades of student u%i is 100.\n", (int) uid);
    }
    
}
