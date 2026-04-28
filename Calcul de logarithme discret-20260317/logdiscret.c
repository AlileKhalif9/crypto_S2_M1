#include <stdio.h>
#include <gmp.h>
#include <stdlib.h>
#include <stdint.h>
#include <time.h>
#include <string.h>
#include "hashutils.h"

gmp_randstate_t etat;

void naivesearch(mpz_t beta, mpz_t g, mpz_t p)
{
    /* Recherche de façon exhaustive l'entier expo  tel que */
    /* beta = g^expo modulo p */
    /* affiche la valeur de expo */

    // Initialisation des variables
    mpz_t mul, i;
    mpz_inits(mul, i, NULL);
    mpz_set(mul, g);
    mpz_set_ui(i, 1);

    // Boucle pour recherche exhaustive
    while(1)
    {
        if(mpz_cmp(mul, beta) == 0)
        {
            gmp_printf("Valeur de l'exposant: %Zd\n", i);
            break;
        }

        mpz_mul(mul, mul, g);
        mpz_mod(mul, mul, p);
        mpz_add_ui(i, i, 1);
    }

    // Libération mémoire
    mpz_clears(mul, i, NULL);
}

int main(int argc, char *argv[]) {

    int logok = 0;
    mpz_t p,g,beta,aux,ginvm,k;
    unsigned long logd = 0, m, i, j_match, table_size;
    HashTable ht;

    // A COMPLETER initialisation de p g et beta
    // en fonction des parametres de la ligne de commande
    mpz_inits(p, g, beta, NULL);

    if(argc < 4)
    {
        printf("Veuillez mettre les valeurs de p, g et beta.\n");
        return 1;
    }
    
    // Affectation des valeurs de la ligne de commande
    mpz_set_str(p, argv[1], 10);
    mpz_set_str(g, argv[2], 10);
    mpz_set_str(beta, argv[3], 10);

    mpz_init(aux);
    mpz_init(ginvm);
    mpz_init(k);

    gmp_printf("p = %Zd\n",p);
    gmp_printf("gen = %Zd\n",g);
    gmp_printf("beta = %Zd\n",beta);

    // PARTIE 1 : recherche naïve
    //naivesearch(beta,g,p);

    /* PARTIE 2 : ici la partie recherche de l'exposant utilisant l'algo */
    // vu en cours, commentez la PARTIE1

    // Calcul de la partie entière de la racine carré de p
    mpz_t sqrt_p; 
    mpz_init(sqrt_p);
    mpz_root(sqrt_p, p, 2); // Fonction pour la partie entière de la racine carré
    m = mpz_get_ui(sqrt_p); 
    mpz_clear(sqrt_p);

    printf("racine de p = %lu\n", m);
    
    // Allocation de la table de hachage
    // table un peu plus grande pour limiter les collisions 
    table_size = 2 * m + 1;
    ht = calloc(table_size, sizeof(Maillon *));
    if (ht == NULL) {
        fprintf(stderr, "Erreur: allocation de la table de hachage.\n");
        exit(1);
    }

    // Calcul des g^j et stockage dans la table de hachage 
    printf("Init Phase 1\n");
    // variable aux utilisée pour calculer g^j mod p
    mpz_set_ui(aux,1);
    for (i = 0; i < m ; i++)
    {
        // calcul de g^i % p
        // insertion dans la table de hachage
        unsigned long gi = mpz_get_ui(aux);
        hash_insert(&ht, gi, i, table_size);

        mpz_mul(aux, aux, g);
        mpz_mod(aux, aux, p);
    }
    printf("Phase 1 OK\n");

    printf("Init Phase 2\n");

    // calcul de g^m mod p 
    mpz_set_ui(aux, m);
    mpz_powm(ginvm, g, aux, p);

    // calcul de g^(-m) mod p 
    mpz_invert(ginvm, ginvm, p);

    // Rercherche des g^(-mi) dans la table de hachage
    // jusqu'à trouver un g^j tel que g^(-mi)=g^j
    // le log discret recherché vaut alors i*m+j
    mpz_set(k, beta);

    for(unsigned long j = 0; j < m; j++)
    {
        unsigned long z = mpz_get_ui(k);

        if(hash_find(&ht, z, &j_match, table_size))
        {
            logd = j * m + j_match;
            break;
        }

        mpz_mul(k, k, ginvm);
        mpz_mod(k, k, p);
    }

    printf("Log discret : %lu\n",logd);

    mpz_clear(aux);
    mpz_clear(p);
    mpz_clear(g);
    mpz_clear(k);
    mpz_clear(beta);
    mpz_clear(ginvm);

    return 0;
}