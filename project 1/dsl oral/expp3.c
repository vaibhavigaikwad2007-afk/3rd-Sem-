#include<stdio.h> 
int i,j;
void Bubbles(float sal[],int n) 
{
    float temp;
    for(i=0;i<n;i++) 
    { 
        for(j=0;j<(n-i-1);j++) 
        {
            if(sal[j]>sal[j+1]) 
            {
                temp=sal[j];
                sal[j]=sal[j+1];
                sal[j+1]=temp; 
            }
        }
    }
}
int main()
{
    int n;
    printf("Enter number of employees:");
    scanf("%d",&n); 
    float sal[n]; 
    printf("Enter elements:");
    for(i=0;i<n;i++) 
    {
        scanf("%f",&sal[i]); 
    }
    n=sizeof(sal)/sizeof(sal[0]);
   
    Bubbles(sal,n); 
    printf("\nSalaries sorted =");
    for(i=0;i<n;i++) 
    {
        printf("%.2f ",sal[i]); 
    }
    printf("\nRoll No.: 35"); 
    return 0;
}
