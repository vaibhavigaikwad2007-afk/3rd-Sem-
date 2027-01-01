#include<stdio.h> 
void selectionsort(float sal[],int s) {
int i,j,minind;
float temp;
for(i=0;i<s-1;i++) 
{
    minind=i;
    for(j=i+1;j<s;j++) 
    {
        if(sal[minind]>sal[j])
        {
            minind=j; 
        }
        if(minind!=i) 
        {
            temp=sal[i];
            sal[i]=sal[minind];
            sal[minind]=temp; 
        }
    }
}
}
int main()
{
    float sal[]={1000,50000,3000,1020,76000,2000,560000};
    int s=sizeof(sal)/sizeof(sal[0]),i; 
    selectionsort(sal,s); 
    printf("Sorted salaries: \n"); 
    for(i=0;i<s;i++) 
    {
        printf("%f /-\n",sal[i]); 
    }
    printf("Roll No.:35"); 
    return 0;
}
