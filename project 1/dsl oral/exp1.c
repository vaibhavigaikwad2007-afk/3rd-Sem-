#include<stdio.h> 
int main()
{
    int record[] ={5,0,3,2,5,0,1,5,4,2},zcount=0,i;
    float sum =0;
    int s=sizeof(record)/sizeof(record[0]);
    int max=record[0],min=record[0];
    for(i=0;i<s;i++) 
    {
        sum+=record[i];
        if(record[i]==0)
        {
            zcount++; 
        }
        if(max<record[i])
        {
            max=record[i]; 
        }
        else if(min>record[i])
        {
            min=record[i]; 
        }
    }
    float avg = sum/s; 
    printf("Average= %f \nMax=%d \nMin=%d \nZero-borrow count=%d\n",avg,max,min,zcount);
    printf("Roll No.:35"); 
    return 0;
}