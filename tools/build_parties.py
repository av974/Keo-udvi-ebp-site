"""Découpe le maître keo-udvi-ebp.md en 3 fichiers, sans changer un seul octet.

Les fichiers 2 et 3 existent aussi coupés en deux (a et b), pour les IA qui
s'arrêtent vers 50 000 caractères.

Chaque fichier existe en .md, en .txt (mêmes octets) et en .pdf (même texte).
Les PDF demandent reportlab, pypdf et la police DejaVu Sans. Ceux des fichiers
1, 2a, 2b, 3a et 3b font 15 pages au plus : limite de Duck.ai gratuit, relevée le 31/12/2026.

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

# --- TXT et PDF ---
from pypdf import PdfReader
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas

pdfmetrics.registerFont(TTFont('KEO', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
largeur = lambda t: pdfmetrics.stringWidth(t, 'KEO', CORPS)
CORPS, PAS, MARGE = 9, 12, 42
LARGEUR = A4[0] - 2 * MARGE

def couper(texte):
    """Lignes affichées, sans perdre un caractère visible."""
    sortie, courant = [], ''
    for mot in re.findall(r'\S+|\s+', texte):
        if largeur(courant + mot) <= LARGEUR or mot.isspace():
            courant += mot
            continue
        if courant.strip():
            sortie.append(courant.rstrip())
            courant = ''
        while largeur(mot) > LARGEUR:
            n = len(mot)
            while largeur(mot[:n]) > LARGEUR:
                n -= 1
            sortie.append(mot[:n])
            mot = mot[n:]
        courant += mot
    return sortie + [courant.rstrip()]

def pdf(source, cible, titre):
    texte = source.decode('utf8')
    absents = {c for c in texte if not c.isspace() and ord(c) not in pdfmetrics.getFont('KEO').face.charToGlyph}
    if absents:
        sys.exit(f'Caractères absents de la police : {absents}')
    c = Canvas(str(cible), pagesize=A4, invariant=1, pageCompression=1, lang='fr-FR')
    c.setTitle(titre); c.setAuthor('Andy Virin'); c.setSubject('KEO-UDVI-EBP V15.9.2-FINALE, licence CC BY-NC-SA 4.0')
    y = 0
    for l in texte.splitlines():
        for morceau in couper(l):
            if y < MARGE:
                if y: c.showPage()
                c.setFont('KEO', CORPS); y = A4[1] - MARGE
            if morceau:
                c.drawString(MARGE, y, morceau); y -= PAS
            else:
                y -= PAS / 2
    c.save()
    lu = PdfReader(str(cible))
    serre = lambda t: re.sub(r'\s+', '', t)
    if serre(''.join(p.extract_text() for p in lu.pages)) != serre(texte):
        sys.exit(f'{cible.name} : le texte relu diffère du maître.')
    return len(lu.pages)

for f in sorted(D.glob('KEO-[123]*.md')):
    f.with_suffix('.txt').write_bytes(f.read_bytes())
    n = pdf(f.read_bytes(), f.with_suffix('.pdf'), 'KEO-UDVI-EBP, ' + f.stem)
    print(f.stem, n, 'pages')
    if f.name not in NOMS[1:] and n > 15:
        sys.exit(f'{f.stem} dépasse 15 pages.')
(D / 'KEO-complet.txt').write_bytes(maitre)
print('KEO-complet', pdf(maitre, D / 'KEO-complet.pdf', 'KEO-UDVI-EBP V15.9.2-FINALE'), 'pages')
