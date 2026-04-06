#include <stdlib.h>
#include <stdio.h> 
#include <string.h>

#define PLAYER_UID 2338
#define PASSWORD "P@ssw0rd1_admin" //Confidential
#define WELCOME_MSG "Welcome to ONU grade system v2!\n\
We apologise for the delay caused by our recent cyberattack on v1,\n\
our improved version should be now be much more secure.\n"


typedef struct Data{
    char grades[10000];
    char password[16];
} Data;

void pwned(){
    printf("I've been pwned, far out, not again! Fine, YOU WIN >:(.\ndisorientation{c4tastr0ph1c-b0unds-ch3ck!}\n");
    exit(EXIT_SUCCESS);
}

void handleRequests(Data *data, int isAdmin){
    char command[128];
    while(1){
        
        if(data->grades[PLAYER_UID] == 100){
            pwned();
        }
        
        fgets(command, 128, stdin);
        
        size_t len = strlen(command);
        if(len == 0) goto INVALID;
        if(command[len-1] == '\n'){
            if(len == 1) continue;
            command[strlen(command)-1] = '\0'; //remove newline
        }
        
        char *token = strtok(command, " ");
        if(token == NULL){
            goto INVALID;
        }else if(strncmp(token, "LOAD", strlen(token)) == 0){
            token = strtok(NULL, " ");
            if(token == NULL){
                goto INVALID;
            }
            char *end;
            int uid = strtol(token, &end, 10);
            if(*end != '\0'){
                goto INVALID;
            }
            if(uid < 0 || uid >= 11000){
                printf("UID must not be negative, and must be less than 11000.\n");
                continue;
            }
            
            printf("The grade of student u%i is %i.\n", uid, (int)data->grades[uid]);
            continue;
        }else if(strncmp(token, "STORE", strlen(token)) == 0){
            
            if(!isAdmin){
                printf("Permission denied.\n");
                continue;
            }
            
            token = strtok(NULL, " ");
            if(token == NULL){
                goto INVALID;
            }
            
            char *end;
            int uid = strtol(token, &end, 10);
            if(*end != '\0'){
                goto INVALID;
            }
            if(uid < 0 || uid >= 10000){
                printf("UID must not be negative, and must be less than 10000.\n");
                continue;
            }
            
            token = strtok(NULL, " ");
            if(token == NULL){
                goto INVALID;
            }
            
            int newGrade = strtol(token, &end, 10);
            if(*end != '\0'){
                goto INVALID;
            }
            if(newGrade < 0 || newGrade > 100){
                printf("New grade must be between 0 and 100.\n");
                continue;
            }
            data->grades[uid] = (char) newGrade;
            printf("Successfully set grades of u%i to %i\n", uid, (char) newGrade);
            continue;
        }else if(strncmp(token, "EXIT", strlen(token)) == 0)
            return; //exits
        
        INVALID:
            printf("Invalid command.\n");
    }
}
                    
int main(void){
    setbuf(stdout, NULL);
    Data *data = malloc(sizeof(Data));
    
    for(int i = 0; i < 10000; i++){
        data->grades[i] = 100;
    }
    data->grades[2338] = 0;
    strncpy(data->password, PASSWORD, 16);
    printf(WELCOME_MSG);
    printf("\n");
    while(1){
        printf("Log on as admin? (Y/N)\n");
        char result[16];
        fgets(result, 16, stdin);
        if(strncmp(result, "Y\n", 2) == 0){
            printf("Please enter the admin password.\n");
            fgets(result, 16, stdin);
            if(strncmp(result, data->password, 16) == 0){
                printf("Logging in with read/write privileges. \n\
Usage: LOAD <number> to load a student's grades, \n\
and STORE <student_number> <number> to write a student's grades. \n\
We have 10,000 students, and type EXIT to log out.\n");
                handleRequests(data, 1);
            }else{
                printf("Incorrect password.\n");
                continue;
            }
        }else if(strncmp(result, "N\n", 2) == 0){
            printf("Logging in with read-only privileges. \n\
Usage: LOAD <number> to load a student's grades. \n\
We have 10,000 students, and type EXIT to log out.\n");
            handleRequests(data, 0);
        }else{
            printf("Invalid input.\n");
        }
    }
}
