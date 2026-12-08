#include <ctype.h>
#include <string.h>
#include <stdbool.h>
#include <stdlib.h>
bool isPalindrome(char* s) {
    int n=strlen(s);
    char* temp=(char*)malloc(n*sizeof(char));  
    int k=0;
    for(int i=0;i<n;i++) {
        if (isalnum(s[i])){
            temp[k++] = tolower(s[i]);}}
    int left=0,right=k-1;
    while (left<right){
        if (temp[left]!=temp[right]) {
            free(temp);
            return false;}
        left++;
        right--;}
    free(temp);
    return true;}