
#include <stdio.h>

int lsearch(int cus[], int s, int t)
{
    int i;

    for(i = 0; i < s; i++)
    {
        if(cus[i] == t)
        {
            return i;
        }
    }
    return -1;
}

int BS(int arr[], int size, int tar)
{
    int low = 0, high = size - 1;
    int mid;

    while(low <= high)
    {
        mid = low + (high - low) / 2;

        if(arr[mid] == tar)
            return mid;
        else if(arr[mid] < tar)
            low = mid + 1;
        else
            high = mid - 1;
    }

    return -1;
}

int main()
{
    int cusID[] = {101, 105, 203, 304, 405};
    int tID = 304;

    int size = sizeof(cusID) / sizeof(cusID[0]);

    int r = lsearch(cusID, size, tID);
    int r2 = BS(cusID, size, tID);

    printf("Linear search\n");

    if(r == -1)
    {
        printf("Customer ID %d Not found\n", tID);
    }
    else
    {
        printf("Customer ID %d, Found at %d\n", tID, r);
    }

    printf("\nBinary search\n");

    if(r2 == -1)
    {
        printf("Customer ID %d Not found\n", tID);
    }
    else
    {
        printf("Customer ID %d, Found at %d\n", tID, r2);
    }

    printf("\nRoll is: ");

    return 0;
}
