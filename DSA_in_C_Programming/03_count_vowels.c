// write s program to count the number of vowels in a text.

#include<stdio.h>
int main()
{
    int n,count=0;
    char ar[5]={'a','e','i','o','u'};

    printf("Enter Size of your letter : ");
    scanf("%d",&n);

    char arr[n];
    for(int b=0; b<n; b++)
    {
        printf("Enter letter :");
        scanf(" %c",&arr[b]);
    }

    for(int i=0; i<n; i++)
    {
        for(int j=0; j<5; j++)
        {
            if(arr[i]==ar[j])
            {
                count+=1;
            }
        }
    }
    printf("%d",count);

    return 0;
}