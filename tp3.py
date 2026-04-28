def add(x,y):
    return [(x[0] + y[0]) % 5, (x[1] + y[1]) % 5]

#print(add([2, 2],[2, 2]))

"""
On considère le corps fini F52
 construit à partir du polynôme x^2+4x+2
. On note α
 une racine de ce polynôme. Chaque élément de ce corps est alors de la forme a0+a1α
 et sera représenté en Python par la liste [a0,a1]
.
"""
def multbyalpha(x):
    polynome = [3, 1]

    res = [0, x[0]]
    res[0] = (res[0] + x[1] * polynome[0]) % 5
    res[1] = (res[1] + x[1] * polynome[1]) % 5
    
    return res

#print(multbyalpha([3, 3]))


def mult(x, y):
    polynome = [3, 1]

    el1 = ((x[0] * y[0]) + (x[1] * y[1] * polynome[0])) % 5
    el2 = ((x[0] * y[1]) + (x[1] * y[0]) + (x[1] * y[1] * polynome[1])) % 5

    return [el1, el2]

#print(mult([1, 2],[2, 1]))


"""
On considère le corps fini F73
 construit à partir du polynôme x3+6x2+4
. On note α
 une racine de ce polynôme. Chaque élément de ce corps est alors de la forme a0+a1α+a2α2
 et sera représenté en Python par la liste [a0,a1,a2]
.

Ecrire la fonction multbyalpha(x)
 qui renvoie la liste représentant en Python le résultat de la multiplication par α
 de l'élément de  F73
représenté par la liste x
.
"""
def multbyalpha(x):
    polynome = [3, 0, 1]

    res = [0, x[0], x[1]]
    res[0] = (res[0] + x[2] * polynome[0]) % 7
    res[1] = (res[1] + x[2] * polynome[1]) % 7
    res[2] = (res[2] + x[2] * polynome[2]) % 7

    return res
#print(multbyalpha([6, 3, 6]))


def mult(x, y):
    polynome = [3, 0, 1]

    res = [0, 0, 0]

    a0 = ((x[0] * y[0]) + (x[1] * y[2] * polynome[0]) + (x[2] * y[1] * polynome[0]) + (x[2] * y[2] * polynome[0])) % 7
    a1 = ((x[0] * y[1]) + (x[1] * y[0]) + (x[2] * y[2] * polynome[0])) % 7
    a2 = ((x[0] * y[2]) + (x[2] * y[0]) + (x[1] * y[1]) + (x[1] * y[2] * polynome[2]) + (x[2] * y[1] * polynome[2]) + (x[2] * y[2] * polynome[2])) % 7

    res = [a0, a1, a2]

    return res

#print(mult([5, 3, 6],[4, 5, 2]))



