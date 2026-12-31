"""Découpe le maître keo-udvi-ebp.md en 3 fichiers, sans changer un seul octet.

Usage : python3 tools/build_parties.py CHEMIN/keo-udvi-ebp.md
À relancer à chaque nouvelle version du maître.
Coupures : F44 (fin de la lecture par lien constatée avec DeepSeek), puis la fiche MS053.
"""
import hashlib, sys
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
reuni = b''.join((D / n).read_bytes() for n in NOMS)
if reuni != maitre:
    sys.exit('Les 3 fichiers réunis ne redonnent pas le maître.')
print('Réunis = maître. SHA-256 :', hashlib.sha256(reuni).hexdigest())
