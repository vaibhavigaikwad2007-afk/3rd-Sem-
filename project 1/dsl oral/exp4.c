#include <stdio.h>

int main()
{
    char doc[100], redo[100], ch;
    int top = -1, rtop = -1;
    int choice, i;

    while(1)
    {
        printf("\n1.Insert  2.Undo");
        printf("\n3.Redo  4.Display  5.Exit");
        printf("\nEnter choice: ");
        scanf("%d", &choice);

        switch(choice)
        {
            case 1:
                printf("Enter character: ");
                scanf(" %c", &ch);
                doc[++top] = ch;
                rtop = -1;
                break;

            case 2:
                if(top == -1)
                    printf("Nothing to undo");
                else
                    redo[++rtop] = doc[top--];
                break;

            case 3:
                if(rtop == -1)
                    printf("Nothing to redo");
                else
                    doc[++top] = redo[rtop--];
                break;

            case 4:
                printf("Document: ");
                for(i = 0; i <= top; i++)
                    printf("%c", doc[i]);
                break;

            case 5:
                return 0;

            default:
                printf("Wrong choice");
        }
    }
}