"""Découpe le maître keo-udvi-ebp.md en 3 fichiers, sans changer un seul octet.

Les fichiers 2 et 3 existent aussi coupés en deux (a et b), pour les IA qui
s'arrêtent vers 50 000 caractères.

Usage : python3 tools/build_parties.py CHEMIN/keo-udvi-ebp.md
À relancer à chaque nouvelle version du maître.
Coupures : F44 (fin de la lecture par lien constatée avec DeepSeek), puis la fiche MS053.
"""
import hashlib, re, sys
from pathlib import Path
D = Path(__file__).resolve().parent.parent / 'installer' / 'parties'
NOMS = ('KEO-1-debut.md', 'KEO-2-milieu.md', 'KEO-3-fin.md')
maitre = Path(sys.argv[1]).read_bytes()
L = maitre.splitlines(keepends=True)

def ligne(debut):
    r = [i for i, x in enumerate(L) if x.startswith(debut.encode())]
    if len(r) != 1:
        sys.exit(f'Repère « {debut} » trouvé {len(r)} fois : revoir les coupures.')
    return r[0]

bornes = [0, ligne('| F44 | CONFLITS DE VALEURS |'), ligne('### MS053 '), len(L)]
D.mkdir(exist_ok=True)
for nom, a, b in zip(NOMS, bornes, bornes[1:]):
    (D / nom).write_bytes(b''.join(L[a:b]))
    print(nom, len((D / nom).read_text(encoding='utf8')), 'caractères')

def moitie(a, b):
    """Titre qui coupe le plus près du milieu."""
    taille = lambda x, y: sum(len(l.decode('utf8')) for l in L[x:y])
    return min((i for i in range(a + 1, b) if re.match(rb'#{2,4} ', L[i])), key=lambda i: max(taille(a, i), taille(i, b)))

for nom, a, b in zip(NOMS[1:], bornes[1:], bornes[2:]):
    m = moitie(a, b)
    for lettre, x, y in (('a', a, m), ('b', m, b)):
        petit = D / f'{nom[:5]}{lettre}{nom[5:]}'
        petit.write_bytes(b''.join(L[x:y]))
        titre = [l for l in L[x:y] if l.startswith(b'#')][-1].decode('utf8').strip()
        print(petit.name, len(petit.read_text(encoding='utf8')), 'caractères, dernier titre :', titre)

reuni = b''.join((D / n).read_bytes() for n in NOMS)
petits = b''.join((D / n).read_bytes() for n in (NOMS[0], 'KEO-2a-milieu.md', 'KEO-2b-milieu.md', 'KEO-3a-fin.md', 'KEO-3b-fin.md'))
if reuni != maitre or petits != maitre:
    sys.exit('Les fichiers réunis ne redonnent pas le maître.')
print('Réunis = maître. SHA-256 :', hashlib.sha256(reuni).hexdigest())
