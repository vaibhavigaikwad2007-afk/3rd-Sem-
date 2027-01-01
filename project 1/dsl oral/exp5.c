#include <stdio.h>
#include <stdlib.h>

struct Node
{
    int data;
    struct Node *next;
};

struct Node *front = NULL;
struct Node *rear = NULL;

// Insert
void insert()
{
    struct Node *newNode;

    newNode = malloc(sizeof(struct Node));

    printf("Enter data: ");
    scanf("%d", &newNode->data);

    newNode->next = NULL;

    if(front == NULL)
    {
        front = rear = newNode;
    }
    else
    {
        rear->next = newNode;
        rear = newNode;
    }

    printf("Inserted successfully!\n");
}


// Display
void display()
{
    struct Node *temp = front;

    if(front == NULL)
    {
        printf("Queue is empty!\n");
        return;
    }

    while(temp != NULL)
    {
        printf("%d ", temp->data);
        temp = temp->next;
    }
}

// Main
int main()
{
    int choice;

    do
    {
        printf("\n1. Insert");
        printf("\n3. Display");
        printf("\n4. Exit");

        printf("\nEnter choice: ");
        scanf("%d", &choice);

        switch(choice)
        {
            case 1: insert();
                    break;

            case 3: display();
                    break;

            case 4: printf("Exit");
                    break;

            default: printf("Wrong choice");
        }

    } while(choice != 4);

    return 0;
}