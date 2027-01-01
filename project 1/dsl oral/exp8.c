#include <stdio.h>

#define SIZE 10

int table[SIZE];

// Initialize
void initialize() {
    int i;

    for (i = 0; i < SIZE; i++) {
        table[i] = -1;
    }
}

// Hash Function
int hash(int key) {
    return key % SIZE;
}

// Insert
void insert(int key) {
    int index, i, pos;

    index = hash(key);

    for (i = 0; i < SIZE; i++) {
        pos = (index + i) % SIZE;

        if (table[pos] == -1) {
            table[pos] = key;
            printf("Inserted Successfully!\n");
            return;
        }
    }

    printf("Hash Table Full!\n");
}

// Delete
void delete(int key) {
    int index, i, pos;

    index = hash(key);

    for (i = 0; i < SIZE; i++) {
        pos = (index + i) % SIZE;

        if (table[pos] == key) {
            table[pos] = -1;
            printf("Deleted Successfully!\n");
            return;
        }
    }

    printf("Key Not Found!\n");
}

// Display
void display() {
    int i;

    for (i = 0; i < SIZE; i++) {
        printf("\n%d = %d", i, table[i]);
    }
}

// Main Function
int main() {
    initialize();

    insert(10);
    insert(20);
    insert(15);

    display();

    delete(20);

    display();

    return 0;
}