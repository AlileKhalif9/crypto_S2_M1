import binascii
from Cryptodome.Cipher import AES
from Cryptodome.Util.Padding import pad, unpad
from base64 import b64encode, b64decode

def tohex(n):
	if n < 16:
		return '0'+hex(n)[-1] 
	else:
		return hex(n)[2:]

def affiche(L):
	print(list(map(tohex,L[0])))
	print(list(map(tohex,L[1])))
	print(list(map(tohex,L[2])))
	print(list(map(tohex,L[3])))
	print()

def convert_to_state(message):
	state = [0]*4
	for i in range(4):
		state[i] = [message[0:4][i],message[4:8][i],message[8:12][i],message[12:16][i]]
	return state

#Chiffrement ECB simple K fixé
clair = b"Un message clair"
cle =   b"Ceci est une cle"
# A COMPLETER POUr LA PARTIE 1
chiffre_ECB = AES.new(cle, AES.MODE_ECB)
ct_bytes = chiffre_ECB.encrypt(pad(clair, AES.block_size))
ct_bytes = convert_to_state(ct_bytes)
#affiche(ct_bytes)


# A COMPLETER POUR LA PARTIE 2
#Chiffrement CBC, longueur message multiple de 16
# IV fixée donnée sous forme d'une chaine hexa
clair = b"J'adore vraiment la cryptographie,bien plus que le developpement"
IV = "1234567890abcdef1234567890abcdef"
IV_bytes = binascii.unhexlify(IV)
chiffre_CBC = AES.new(cle, AES.MODE_CBC, iv=IV_bytes)
ct_bytes = chiffre_CBC.encrypt(pad(clair, AES.block_size))
ct = b64encode(ct_bytes).decode('utf-8')

for i in range(0, len(ct_bytes), 16):
    tmp_ct = ct_bytes[i:i+16]
    #affiche(convert_to_state(tmp_ct))


# A COMPLETER POUR LA PARTIE 3
#chiffrement CBC, longueur du texte quelconque
# IV fix'e donn'e sous forme d'une chaine hexa
clair = b"voici un texte dont la longueur n'a aucune raison d'etre un multiple de 16 et qui necessite donc du padding."
IV = "1234567890abcdef1234567890abcdef"
IV_bytes = binascii.unhexlify(IV)
chiffre_CBC = AES.new(cle, AES.MODE_CBC, iv=IV_bytes)
ct_bytes = chiffre_CBC.encrypt(pad(clair, AES.block_size))
chiffre_CBC2 = AES.new(cle, AES.MODE_CBC, iv=IV_bytes)
pt = unpad(chiffre_CBC2.decrypt(ct_bytes), AES.block_size)
#print(pt == clair)



# A COMPLETER POUR LA PARTIE 4
#chiffrement CBC, longueur du texte quelconque
# IV g'en'er'e par la fonction encrypt
# Alice envoie IV concat'en'e avec le crypto
clair = b"voici un texte dont la longueur n'a aucune raison d'etre un multiple de 16 et qui necessite donc du padding."
chiffre_CBC = AES.new(cle, AES.MODE_CBC)
ct_bytes = chiffre_CBC.encrypt(pad(clair, AES.block_size))
res = chiffre_CBC.iv + ct_bytes
res = b64encode(res).decode('utf-8')

#print(res)


"""
On décode en b64
On enlève la partie du IV qui est au début, les 16 premiers bits
On récupère le reste, le cryptogramme
On fait un nouveau chiffre CBC
On unpad puis on decrypt
"""

res_bytes = b64decode(res)
iv2 = res_bytes[:16]
ct2 = res_bytes[16:]
chiffre_CBC3 = AES.new(cle, AES.MODE_CBC, IV=iv2)
pt = unpad(chiffre_CBC3.decrypt(ct2), AES.block_size)
"""
print(pt == clair) 
print(pt)
"""



# A COMPLETER POUR LA PARTIE 5
#chiffrement CBC, longueur du texte quelconque
# IV g'en'er'e par la fonction encrypt
# Alice envoie IV chiffr'e en mode ECB concat'en'e avec le crypto
clair = b"voici un texte dont la longueur n'a aucune raison d'etre un multiple de 16 et qui necessite donc du padding."

chiffre_ECB = AES.new(cle, AES.MODE_ECB)
iv_chiffre = chiffre_ECB.encrypt(chiffre_CBC.iv)
res = iv_chiffre + ct_bytes
res = b64encode(res).decode('utf-8')
#print(res)

res_bytes = b64decode(res)
iv2 = res_bytes[:16]
ct2 = res_bytes[16:]
chiffre_ECB2 = AES.new(cle, AES.MODE_ECB)
iv2 = chiffre_ECB2.decrypt(iv_chiffre)

chiffre_CBC3 = AES.new(cle, AES.MODE_CBC, IV=iv2)
pt = unpad(chiffre_CBC3.decrypt(ct2), AES.block_size)
"""
print(pt == clair)
print(pt)
"""

