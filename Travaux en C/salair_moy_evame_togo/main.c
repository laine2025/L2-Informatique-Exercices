#include <stdio.h>
#include <stdlib.h>

int main()
{
    float sal, moy, som=0;
    int nbr=0, deci;
    do{
        printf("Entrer le salaire d' un ouvrier : ");
        scanf("%f",&sal);

        som+=sal;
        nbr++;
        printf("Desirez vous continuer? si oui entrer1 1, sinon entrer 0 : ");
        scanf("%d", &deci);
    } while (deci != 0);
    moy = som / nbr;
    printf("Le salaire moyen est : %.2f\n", moy);
    return 0;
}
