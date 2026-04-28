def calcul_log_discret(p, g, b):
    m = int(p**0.5) + 1
    dico = {}

    # On construit le dictionnaire
    gi = 1
    for i in range(0, m):
        dico[gi] = i
        gi = (gi * g) % p
    
    # Recherche de la valeur dans dico
    g_inv = pow(g, -1, p)
    g_inv_m = pow(g_inv, m, p)
    z = b

    for j in range(0, m):
        if z in dico:
            return j * m + dico[z]
        
        z = (z * g_inv_m) % p
    
    return None

"""p=1934459
g=762973
b=1191663"""

"""p=6127307 
g=4268803 
b=2108349"""

"""p=48477743
g=5346794 
b=22229811"""

"""p=1468663319
g=411616519
b=315804712"""

"""p=45493470203 
g=27245395572 
b=42644030335"""

"""p=1433650500743 
g=1005955354516 
b=1178863901468"""

"""p=38180689644899 
g=12755418784659
b=32684443035700"""

"""p=1157792987421359
g=611838183432519
b=1014212026928503"""

p=16632333192484979 
g=13687412325057753 
b=7839396170881119

"""p=21380412510551987 
g=11191558491878569
b=617283899731811
"""

"""p=72057594037928017 
g=10 
b=3131840400857252"""

x = calcul_log_discret(p, g, b)
print("Valeur de x =", x)
print("Vérification bonne ?",pow(g, x, p) == b)
