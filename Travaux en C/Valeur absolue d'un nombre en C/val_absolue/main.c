#include <stdio.h>
#include <stdlib.h>

int main()
{
    int n;
    printf("Entrez un nombre : ");
    scanf("%d",&n);

    if(n<0){
        n = -n;
    }
    printf("La valeure absolue de ce nombre est : %d",n);
    return 0;
}
