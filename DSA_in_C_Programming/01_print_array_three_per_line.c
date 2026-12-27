// Write a c program to read 10 integers. Display these numbers by printing three numbers in a line separated by commas.
#include<stdio.h>   
int main()
{
    int arr[10];
    // element reading
    for(int a=0;a<10;a++)
    {
        printf("Enter %d place Num : ",a);
        scanf("%d",&arr[a]);
    }

    // element printing three numbers in a line
    for(int b=0;b<10;b++)
    {
        printf("%d, ",arr[b]);
        
        if(b==2 || b==5 || b==8)
        {
            printf("\n");
        }
    }

    return 0;
}