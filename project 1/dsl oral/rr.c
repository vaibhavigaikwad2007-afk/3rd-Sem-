#include<stdio.h>
#include<string.h>

void main()
{ 
    char undo[100][100];
    char redo[100][100]; 
    char document[100]=" ";
    char text[100];  

    int undoTop=-1; 
    int redoTop=-1; 
    int choice; 

    do
    { 
        printf("\n1.Make changes\n2. Undo\n3. Redo\n4. Display Document\nEnter your choice: ");    
        scanf("%d", &choice);

        switch(choice)
        { 
            case 2: 
                if(undoTop==-1)
                { 
                    printf("Nothing to undo!\n"); 
                }
                else
                { 
                    redoTop++; 
                    strcpy(redo[redoTop], document);

                    strcpy(document, undo[undoTop]);
                    undoTop--; 

                    printf("Undo successful!\n");
                }
                break; 

            case 3:
                if(redoTop==-1)
                { 
                    printf("Nothing to redo!\n"); 
                }
                else
                { 
                    undoTop++;
                    strcpy(undo[undoTop], document);

                    strcpy(document, redo[redoTop]);
                    redoTop--; 

                    printf("Redo successful!\n");
                } 
                break; 

            case 4: 
                printf("Current Document: %s\n", document); 
                break; 

            default: 
                printf("Invalid choice!\n"); 
        }

    }while(choice!=5); 
}