#### Imports et définition des variables globales

import random

FILENAME = "corpus.txt"
ALPHABET = list("abcdefghijklmnopqrstuvwxyz")
VOYELLES = list("aeiouy")
CONSONNES = list("bcdfghjklmnpqrstvwxz")

#### Fonctions secondaires

def read_data(filename):
    """
    Lit le fichier et retourne une liste de mots.

    >>> mots = read_data(FILENAME)
    >>> isinstance(mots, list)
    True
    >>> len(mots)
    336531
    >>> mots[1]
    'à'
    >>> mots[328570]
    'vaincre'
    >>> mots[290761]
    'sans'
    >>> mots[233574]
    'péril'
    >>> mots[221712]
    'on'
    >>> mots[324539]
    'triomphe'
    >>> mots[290761]
    'sans'
    >>> mots[166128]
    'gloire'
    """
    with open(filename, "r", encoding="utf-8") as file:
        return file.read().splitlines()


def ensemble_mots(filename):
    """
    Retourne les mots contenus dans le fichier sous forme d'ensemble.
    """
    mots = read_data(filename)
    return set(mots)


def mots_de_n_lettres(mots, n):
    """
    Retourne le sous-ensemble des mots ayant exactement n lettres.
    """
    return {mot for mot in mots if len(mot) == n}


def mots_avec(mots, s):
    """
    Retourne le sous-ensemble des mots incluant la chaîne de caractères donnée.
    """
    return {mot for mot in mots if s in mot}


def cherche1(mots, start, stop, n):
    """
    Retourne les mots de n lettres commençant par `start` et finissant par `stop`.
    """
    return {mot for mot in mots if len(mot) == n and mot.startswith(start) and mot.endswith(stop)}


def cherche2(mots, lstart, lmid, lstop, nmin, nmax):
    """
    Effectue une recherche complexe dans un ensemble de mots.
    """
    return {
        mot
        for mot in mots
        if nmin <= len(mot) <= nmax
        and any(mot.startswith(start) for start in lstart)
        and any(mid in mot for mid in lmid)
        and any(mot.endswith(stop) for stop in lstop)
    }


def main():
    pass
    mots = read_data(FILENAME)
    ens = ensemble_mots(FILENAME)
    # print( [ mot for mot in ["chronophage", "procrastinateur", "dangerosité", "gratifiant"] if mot in ens ] )
    # m17 = mots_de_n_lettres(ens, 17)
    # print(len(m17))
    # print( random.sample(list(m17), 10) )
    # mk = mots_avec(ens, 'k')
    # print(len(mk))
    # print( random.sample(list(mk), 5) )
    # moo = mots_avec(ens, 'oo')
    # print(len(moo))
    # print( random.sample(list(moo), 5) )
    # mz14 = cherche1(ens, 'z', '', 14)
    # print(mz14)
    # m21z = cherche1(ens, '', 'z', 18)
    # print(m21z)
    # m_z = cherche1(mots, 'z', 'z', 7)
    # print(m_z)
    # mab17ez = mots_avec(cherche1(ens, 'sur', 'ons', 17), 'x')
    # print(mab17ez)
    # mab17ez = cherche2(mots, 'a', 'b', 'z', 16, 16)
    # print(mab17ez)



if __name__ == "__main__":
    main()