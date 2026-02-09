#include <stdio.h>
#include <stdlib.h>

int main()
{
    int n;
    int i;
    int factor=1;
    printf("Entrez un entier positif : \n");
    scanf("%d",&n);

    if ( n<0 ){

        printf("Erreur : veuillez saisir un nombre positif .\n");
    } else {

        for(i=1; i<=n; i++){

             factor *= i;
        }
       printf("La factorielle de %d! est : %d\n", n, factor);
    }

    return 0;
}
