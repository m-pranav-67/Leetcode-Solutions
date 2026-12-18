#include <stdbool.h>
#include <stdlib.h>

#define MAX 10000

void preorder(struct TreeNode* root, int arr[], int* index) {
    if (root == NULL) {arr[(*index)++] = -9999;return;}
    arr[(*index)++] = root->val;
    preorder(root->left, arr, index);
    preorder(root->right, arr, index);}
bool isSameTree(struct TreeNode* p, struct TreeNode* q) {
    int arr1[MAX], arr2[MAX];
    int i = 0, j = 0;
    preorder(p, arr1, &i);
    preorder(q, arr2, &j);
    if (i != j) {return false;}
    for (int k = 0; k < i; k++) {
        if (arr1[k] != arr2[k]) {
            return false;}}
    return true;
}