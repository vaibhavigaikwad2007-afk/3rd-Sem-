#include <stdio.h>

#define SIZE 10

int table[SIZE] = {0};

// Insert
void insert(int key) {
    int index = key % SIZE;

    table[index] = key;

    printf("Inserted Successfully\n");
}

// Delete
void delete(int key) {
    int index = key % SIZE;

    table[index] = 0;

    printf("Deleted Successfully\n");
}

int main() {
    insert(10);
    insert(20);

    delete(10);

    return 0;
}