#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>
int cnum;
int counter = 5;
bool guessed = false;

int check_num(int u, int c){
    if(u == c){
        printf("You guessed it right\n");
        guessed = true;
    }
    else if(u < c) {
        printf("%d is lower \n", u);
        counter--;
    }
    else{
        printf("%d is higher \n", u);
        counter--;
    }
    return 0;
}

int randomize(){
    cnum = (rand()%100) +1;
    return cnum;
}

int main(){
    bool status = false;
    randomize();
    while(!status) {
        if(counter > 0) {
            int unum = printf("Guess it: ");
            scanf("%d", &unum);
            check_num(unum, cnum);
        }
        else{
            printf("You ran out of your tries.\n");
            char desc;
            printf("Do you want to play again? (y/n)\n");
            scanf(" %c", &desc); // The extra space is for the left over space from the previous line
            if(desc != 'y'){
                break;
            }
            else {
                counter = 5;
                randomize();
            }
        }
    }
    return 0;
}
