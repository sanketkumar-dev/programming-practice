// Write a program to print the count of even numbers between 1-200. Also print their sum.

#include<stdio.h>
int main()
{
    int count=0,sum=0;
    for(int a=1; a<201; a++)
    {
        if(a%2==0)
        {
            count+=a;
            sum+=a;
        }
    }
    printf("count : %d\n",count);
    printf("sum : %d\n",sum);
    
    return 0;
}