def vigenere_chiffre(clair,k):
    dico_lettre = {"è": "e", "é": "e", "à": "a", "â": "a", "î": "i", "ç": "c"}
    # On met tout le message clair en minuscule
    clair = clair.lower()
    res = ""

    # Parcourir toutes les lettres de k
    indice_k = 0
    for lettre in clair:
        if(lettre != " "):
            if(lettre in dico_lettre):
                lettre = dico_lettre[lettre]

            # On prend les deux lettres
            l_clair = ord(lettre) - 97
            l_k = ord(k[indice_k]) - 97

            indice_k += 1 
            indice_k = indice_k % len(k)

            # On ajoute la lettre décalé 
            decalage = (l_k + l_clair) % 26
            res += chr(97 + decalage)
    
    return res

#vigenere_chiffre('Bonjour à tous','groupe')


def vigenere_dechiffre(cryptogramme,k):
    res = ""

    # Parcourir toutes les lettres de k
    indice_k = 0
    for lettre in cryptogramme:
        # On prend les deux lettres
        l_clair = ord(lettre) - 97
        l_k = ord(k[indice_k]) - 97

        indice_k += 1 
        indice_k = indice_k % len(k)

        # On revient à la lettre décalé 
        decalage = (l_clair - l_k) % 26
        res += chr(97 + decalage)
    
    return res


#vigenere_dechiffre('mauccejwfcmvjtwgbmwtmaax','base')


def vigenere(texte, k, mode):
    res = ""
    n = len(k)

    for i, c in enumerate(texte):
        t = ord(c) - ord('a')
        kc = ord(k[i % n]) - ord('a')

        res += chr((t + mode * kc) % 26 + ord('a'))

    return res


#vigenere('cofnpujeuomw','base',-1)



def proba_2_id(texte):
    texte = texte.lower()
    N = len(texte)
    dico = {}

    # On compte les répétitions des symboles
    for c in texte:

        if c in dico:
            dico[c] += 1
        else:
            dico[c] = 1

    # On calcule la proba
    somme = 0
    for ns in dico.values():
        somme += ns * (ns - 1)

    return somme / (N * (N - 1))

#proba_2_id('SThrXvo_jNQ_`?5aEzi8m<9KunkPxMAz:vEiyFnU8CAtJkH4UiNWMOp}}?;E4kD4GI[f8')


def extract(texte, n):
    res = texte[::n]

    return res

#extract('[P7j}WSzN<wOS_b@}wjCBfc|4Iqo:vp?ro|lEXFs9`@DUXsngMU@`;SM:cbrWGe6A>YIM5',3)


def longueur_cle(crypto):
    res = 0
    decalage = 2
    continuer = True

    while decalage < len(crypto) and continuer:
        sous_texte = extract(crypto, decalage)

        if(proba_2_id(sous_texte) >= 0.065):
            res = decalage
            continuer = False

        decalage += 1

    return res  
#longueur_cle(")WiLUgXEW^fKTTWhVHfgKR]Orf\Rc\OU[\Zc^XLfXZVJXNLrYIW]H[\URhV\PrVE[MV\eOVhVLfVUVY]tf?lER\f`rKXJS[fXZS^PMHaZohWHPfeMUiZmXTXN^HfTeVN][LeqcL_YPX[\hNLffGZXSYfVKcZ_PffKcLKJOTOXhKfSyOR]OYPX[Vv3SfT\EWMHf_KR]OTLaZoh^H[bTRJX[fWGR\iSmbHWL_YPgKohOUfflIW^YH\JEW^fKXYc[KYLfeVJcVUfeHNiS\`OI[OfXhOcNX[YTOIW^fWTXcUOZf\TXN\Z[\II\iKLrREh^VP_Kqh+\fYOPhNLZrVE\ufP_eIW^LUWOXhNLZrHV^S[ZrJIhZHZ~eGXWTLrYjRVZfXZEROU[rVP^]PLhXWhKfZXeHNZSHVKVhK\(b[VhNLf_[Mvi0SrYIh]LUgOXhKSVeYcMOfW_[WhOUfcRY\iHUkOI^brf`GM\iPSrISW^PUhGcMpH]TTGN\rfWKXN\TPaKcJiKLVUY_\PYrIIh[\PrYIh^YH`GM]wf:b[HJSUrr[RhMYPrYX[SKLaZc[O[LaZM]iKHaYcUKfUhOXvi0SrYIhPPNXGohZYPfeHNiWHaOU^Orf`GM\iSm\TX[SN\XePoOU[eGMWKfHrGPUOYfWKcUpH]TTXvi0SrLMWS[fcGVh^YVh\I[i\UXeTN^P[XeS^`LYg[VNiL[rYIhQSPfYEhKfSyOR]OYPX[VtiZVhREPOfKyGZXSYfeKY\)PfTeI_S[LeePN]fW\KKN]fXhOcUpLUgUY[KPLaZqh6HrrOPhNLJb[Z[S[fhTIh]JLaKc\_YYXGPR][L~eS^iKLfeI]\LZrKX[KUNXYcUpH[gKRMKPLaZohVLfeKKJ\KHaZcJ`LJrJI\i`Lh^cK\PS_GR]]fKyK\LS[HgOSWwf0_eGXWWY\ZcJVVYfeU^OfZbTcJ`LUg[VNiULrLER]HPgeU^OfJbSQNXJLes")


"""
Dechiffrement complet Vigenere
"""

cryptogramme = "2f50684b61515863615d544b634f5556636e645067564b58525a6c575061455754655258535a556e324e4d534b525d736c335b544f4d545a634e5a4e59636e5756654b524f475b646e52575a4f4b59616552646e5058514a4b634d4b6c545452515d5c4b565d4b607d6e384e675647575c4756646e53475b654e495e5852636e50614d5e5650585852626e5b43675447585e58527b6e5061574859495b5c52626e5b475b654f525c4b506454626d67524b57685659515d63475b654b58685252636e50505153475961655e65586e4e6e4b5458585b5f515854505c73652d55654e595c504b5c6547595c59566f5b58544d654a495c6559596561475b654a6a4a5c525e6364544d654b58685973595c504951544b5668564e62525e575a4f5863554b6c5d5e5d464d65476355476c6254524a4d58494c4e6551556e63544d5955565c6550515257475b7365633e546c5a5e6454736529504e53525e636e464d4955595f5856646e6450675c4f495e5e6c5c5865544d6556535e5960595461475d5e65484a54606f5b54614f584b52524b5f6f5354615b4765514a4f605f5d7c61315265576f4f5b6458635754474f58686739556e63544d595556685652625364614c4b5963594f5f5163545569736527554b5a555d63614d5a474d5d6550515f634b5e4b65544a586c5c546261504f5958584f5f55626e464d65564d5b476155626e475c654a49685252656162615c584b575858606f5b54494d544a45525852637c6e2b546549535653525e5250614965524d5b4b6c5c546e4e515c584968476355526e524959594d5854786f585c434f4f5445575a6c645e64564d5965504e596c516554505c5b58495c655e6575584e675655595b584e59636e58515c5849685973595b6e5249585c49574756646e50615c5855595f4b5f6f5254615c584b5758587a6f6e3057674c4f50684a52636e5f434f4b596f682959555c54505c654a494c556266615856675b544968494e62635461495b65585b4b605f617a614b47494c4e4b6c516e5b6851545a495b4f5265616e465d65524d5f58527d6e3b43674947565d4b6c5d5e5d565a474f586852526f525747554f54635f4b5f636e64504d654f504e655a696263475a4f4b595c4b786f5e64615b4b65585b55626650585667524b635d5852635e61614c4b5963594f5f51635455756529504e53525e636e506e4e4b57525a4e6f5f5055675b5449685952535e5d464d654b58684a5253585343674a4b6359475f645861614965526a4a5c525e6364544d73652d55655f5162624755485245685952636e50484e474f564e59786f5f614b5c65524568494e62635461495b65585b4b605f616e475c655949685356646e5450675855595d4b7a6f6e3b43675855595d4b6c52585d4767575b4968525c5e566447674b5a635c4b5a55546e466e4b53465e495555627a612b524b514e54616f546343515a65484e5a52625c58504d6547634a5a6155585d465a4b655758546c5264636f672f52635d584e6654615549654a495c65535f6154565b7165484e596c5d5e5d56494d54495c716c545462614c4b59495b5a607b6e5154495c47525d655955626e564d5356495d4b606f546361544b59634a54565d50645a675947595f475455627c612d544c4d57716c595b6e435a584f5a4a656065616e4e6e4f524968536663635454514b5b574e736c3c506e4549585a49684f5b54586057494f5a635a5b526f5b54615c584b5758586c63546e565a555b5a4a4f616f5064615b5553514e5a6c547564504d6549535552565e546e475b494756594b527d6e6e25544b5349575a6c5761584f584765504a65505f5b5b4b564b7163554b6c535e54575a6548455d5a4e5e636e466e4b5e47525a4e64585e50756527565b4f63556e505767595551564b617b6e584e674a4b47585b63625863615d544b6350585c646354614b47494c4e4b6c54546154514b5849685b5b6f615e45504b587168324e6f5661515c5a4b634e5a4e59636e55575348564e6552646e5c5b5b5a4b56524b6263547a6155474f57682959555c54505c65546a514b6059635061584759635e54526f62544557544a49684b616f545d565a476545685273595d63475a4f4b595b736c395b6e4f4958494c4a6551515d6261546c55465c49626258634773655959525c4e5e636e4e4d59654d574a565350634b575459634d4b6c5c506e4549585a497665405f6453435154716352526c515f54544b5b5a635e54526f5b64475d5865455e65595f585d6f672f52634c5562626463615e4b585768524e6f5b64475d587163554b6c635e64484e524b634c556262637c6167275856525c526f53545849545a6355476c635e64544b4b65484e6559516e5b57554f4b564e716c335b544f4d545a634d4b505f646554515a65595765505f5555544d654b5268485c59626e4f4959594d4f736c395b6e4e6e555b5a5b4f616f5065474b6556564e494e65635851567165495d655155525e575e584f5868476c5c7558505c4b584d4e5b5f6f645d47675355525d47545e546e464d65564d4e4952636e5368575865495d6551556e514b52555b5c684b61595d5247544754585c736c335b544f4d545a634e5a4e59636e4a4d5b58495e5e6c55636e48514b58634d4b6c63506e464d4955595f4b5f64547c61315265455f4756646e61475d59594d68476c64615e575e4b5863554b6c64615455575865544e5851656e53475b65564d5b476155627a614f5847474e654e6f625061584b58574e5c5262505d454d654b5868476c635e5d614b555b564a4d527d6e6e25544b5349575a6c62545f435a5a4f5868495555696e4e5d4f7163554b6c535e54575a655849565659596e53476750554d4e736c395b6e435e474f58685c5253646e57564b65455f4b5b64646147674b5e585b475c62535850494f584974655e65586e544d595a495b4756646e5654495c4b49684a4e5e626e554965534956555662546e52575b58635d55625a5e64545b73"
cryptogramme = bytes.fromhex(cryptogramme).decode('utf-8')

l = longueur_cle(cryptogramme)
print("La clé fait :", l)

Ic_T = proba_2_id(cryptogramme)


def ICM(T, T1):
    T = T.lower()
    dico_T = {}
    for i in T:
        if i not in dico_T:
            dico_T[i] = 1
        else:
            dico_T[i] += 1

    T1 = T1.lower()
    dico_T1 = {}
    for i in T1:
        if i not in dico_T1:
            dico_T1[i] = 1
        else:
            dico_T1[i] += 1

    n = len(T)
    m = len(T1)
    res = 0
    for i in range(0, 95):
        if chr(32 + i) in dico_T and chr(32 + i) in dico_T1:
            res += (dico_T[chr(32 + i)] / n) * (dico_T1[chr(32 + i)] / m)

    return res


def extract2(texte, n, start):
    return texte[start::n]


C = [extract2(cryptogramme, l, j) for j in range(l)]


def cesar(text, inc):
    res = ""
    for i in text:
        val = ord(i) - 32
        new_val = (val + inc) % 95
        res += chr(new_val + 32)
    return res


# k = (k1, k2, k3, ... , kl)
J = []
for i in range(1, len(C)):
    # print(i)
    jj = []
    for j in range(0, 95):
        Cij = cesar(C[i], j)
        icm = ICM(C[0], Cij)
        jj += [icm]
    maxi = max(jj)
    J += [jj.index(maxi)]

print(J)


def contruire_cle(k1, J):
    res = [k1]
    for i in J:
        res += [(k1 - i) % 95]

    res2 = ""
    for i in res:
        res2 += chr(i + 32)
    return res2


def analyse(texte, cle):
    clair = vigenere_dechiffre(texte, cle)
    dico = {}
    for i in clair:
        if i not in dico:
            dico[i] = 1
        else:
            dico[i] += 1

    top_char = max(dico, key=dico.get)

    # L'espace est souvent le plus fréquent
    if top_char == " " or top_char == "e":
        return True
    return False


for k1 in range(95):
    cle = contruire_cle(k1, J)
    cle = cle.lower()
    print(f"Essai clé: {cle}")
    if analyse(cryptogramme, cle):
        print(vigenere_dechiffre(cryptogramme, cle))


