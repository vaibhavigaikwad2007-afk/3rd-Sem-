#include <stdio.h>
#include <stdlib.h>

struct Student {
    int roll;
    char name[30];
    float marks;
    struct Student *next;
};

struct Student *head = NULL;

void insert() {
    struct Student *newNode, *temp;

    newNode = malloc(sizeof(struct Student));

    printf("Enter Roll: ");
    scanf("%d", &newNode->roll);

    printf("Enter Name: ");
    scanf("%29s", newNode->name);

    printf("Enter Marks: ");
    scanf("%f", &newNode->marks);

    newNode->next = NULL;

    if (head == NULL) {
        head = newNode;
    }
    else {
        temp = head;

        while (temp->next != NULL) {
            temp = temp->next;
        }

        temp->next = newNode;
    }

    printf("Inserted Successfully");
}

void display() {
    struct Student *temp = head;

    while (temp != NULL) {
        printf("\nRoll: %d", temp->roll);
        printf("\nName: %s", temp->name);
        printf("\nMarks: %.2f\n", temp->marks);

        temp = temp->next;
    }
}

int main() {
    insert();
    insert();
    display();

    return 0;
} 