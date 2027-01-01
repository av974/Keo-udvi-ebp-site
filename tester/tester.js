'use strict';
/* Page gardée en mémoire par le navigateur : si une version plus récente est en ligne, l’afficher. */
(async () => { try { const m = /name="keo-page" content="([a-z0-9]+)"/, ici = document.querySelector('meta[name=keo-page]').content, r = await fetch(location.pathname, { cache: 'reload' }), n = r.ok && (await r.text()).match(m); if (n && n[1] !== ici && sessionStorage.getItem('keo-page') !== n[1]) { sessionStorage.setItem('keo-page', n[1]); location.reload(); } } catch (_) { /* hors ligne */ } })();

const $ = id => document.getElementById(id);
let minuterie;
function dire(t) { clearTimeout(minuterie); $('etat').textContent = t; minuterie = setTimeout(() => { $('etat').textContent = ''; }, 6000); }

// Textes chargés à l’ouverture : la copie est alors immédiate, ce que Safari exige.
const pret = [...document.querySelectorAll('textarea[data-src]')].map(async z => {
  try { const r = await fetch(z.dataset.src); if (!r.ok) throw new Error(r.status); z.value = (await r.text()).trim(); } catch (_) { /* signalé à la copie */ }
});

async function copier(zone, message) {
  if (!zone.value) { dire('Texte pas encore chargé : vérifiez la connexion, puis réessayez.'); return; }
  try { await navigator.clipboard.writeText(zone.value); dire(message); }
  catch (_) { const d = zone.closest('details'); if (d) d.open = true; zone.focus(); zone.select(); dire('Copie bloquée : le texte est sélectionné, copiez-le à la main.'); }
}
document.querySelectorAll('[data-copier]').forEach(b => b.addEventListener('click', () => copier($('t-' + b.dataset.copier), 'Copié. Collez-le maintenant dans votre IA.')));

// Les consignes par IA viennent de ia.js. L’ordre fixe le code.
const LISTE = IA.map(x => x.nom);
const TYPES = { SANS: 15, AVEC: 15, PROTOCOLE: 20 }, CLE = 'keo-campagne';
const ETAPES = [4, 5, 6, 7, 8, 9, 10, 11, 12, 13];
const neuf = () => ({ nom: '', plus: [], fait: {}, cle: {}, choix: 0 });
let etat = neuf();
try { etat = Object.assign(neuf(), JSON.parse(localStorage.getItem(CLE))); } catch (_) { /* stockage refusé ou vide */ }
const sauver = () => { try { localStorage.setItem(CLE, JSON.stringify(etat)); } catch (_) { /* le suivi durera le temps de la page */ } };
const noms = () => [...LISTE, ...etat.plus], codeIA = i => 'IA' + String(i + 1).padStart(3, '0');
const nombre = (i, t) => etat.fait[codeIA(i) + '-' + t] || 0;
const ligne = v => v.replace(/\s+/g, ' ').trim();

const P = '../installer/parties/', COMPLET = [['Fichier maître', 'KEO-complet']];
const TROIS = [['1 : début', 'KEO-1-debut'], ['2 : milieu', 'KEO-2-milieu'], ['3 : fin', 'KEO-3-fin']];
const CINQ = [['1 : début', 'KEO-1-debut'], ['2 : milieu', 'KEO-2a-milieu'], ['3 : milieu', 'KEO-2b-milieu'], ['4 : fin', 'KEO-3a-fin'], ['5 : fin', 'KEO-3b-fin']];
const VOIES = {
  P: ['le prompt seul a suffi.', 'Si l’activation échoue, prenez ce fichier :', COMPLET, 'Si l’IA ne lit pas les liens, joignez le fichier maître au protocole.'],
  F: ['joignez le fichier maître avec le prompt, dès le début.', 'Joignez ce fichier au prompt :', COMPLET, 'Joignez aussi le fichier maître au protocole.'],
  T: ['donnez KEO en 3 fichiers, un par message.', 'Envoyez ces 3 fichiers, un par message, dans l’ordre :', TROIS, 'Donnez d’abord les 3 fichiers, comme pour l’essai B.'],
  Q: ['donnez KEO en 5 fichiers courts, un par message. Cet envoi n’a pas encore été essayé.', 'Envoyez ces 5 fichiers, un par message, dans l’ordre :', CINQ, 'Donnez d’abord les 5 fichiers, comme pour l’essai B.'],
  C: ['ajoutez d’abord le connecteur KEO. Son adresse : https://keo-fiches.vercel.app/mcp', 'Sans connecteur, joignez ce fichier au prompt :', COMPLET, 'Gardez le connecteur KEO activé.'],
  I: ['aucune voie n’est confirmée avec la version actuelle. Essayez le prompt seul, puis le fichier joint si l’activation échoue.', 'Le fichier à joindre en cas d’échec :', COMPLET, 'Si l’IA ne lit pas les liens, joignez le fichier maître au protocole.'],
};
function conseiller() {
  const x = IA[etat.choix], voie = x ? x.voie : 'I', [texte, titre, fichiers, avantC] = VOIES[voie], lots = 'TQ'.includes(voie);
  $('vu').textContent = x ? x.essai : 'Aucun essai connu avec cette IA.';
  $('avant').replaceChildren(...(x ? x.avant : []).map(([d, v]) => { const li = document.createElement('li'), b = document.createElement('strong'); b.textContent = d; li.append(b, ` : ${v}.`); return li; }));
  $('bloc-avant').hidden = !(x && x.avant.length);
  $('deja').textContent = x && x.deja ? `Attention : pendant la campagne du 29/12/2026, KEO était déjà présent dans cette IA (${x.deja}). Retirez-le pour cet essai.` : '';
  $('voie').textContent = texte; $('fichiers-titre').textContent = titre; $('c-avant').textContent = avantC;
  document.querySelectorAll('.seul').forEach(e => { e.hidden = lots; }); document.querySelectorAll('.lots').forEach(e => { e.hidden = !lots; });
  $('liens').replaceChildren(...fichiers.map(([nom, f]) => {
    const d = document.createElement('span'); d.className = 'fic'; d.append(nom);
    ['md', 'txt', 'pdf'].forEach(k => { const a = document.createElement('a'); a.href = P + f + '.' + k; a.download = f === 'KEO-complet' ? 'keo-udvi-ebp.' + k : ''; a.textContent = k.toUpperCase(); a.setAttribute('aria-label', `${nom}, format ${k.toUpperCase()}`); d.append(a); });
    return d;
  }));
}
function afficher() {
  const n = noms();
  $('ia').replaceChildren(...n.map((x, i) => new Option(x, i)));
  if (etat.choix >= n.length) etat.choix = 0;
  $('ia').value = etat.choix; $('ia-choisie').textContent = `${n[etat.choix]} (${codeIA(etat.choix)})`;
  $('suivi').replaceChildren(...n.map((x, i) => { const tr = document.createElement('tr'); [x, ...Object.keys(TYPES).map(t => nombre(i, t) || '–')].forEach(v => { tr.insertCell().textContent = v; }); return tr; }));
  conseiller();
  const avec = f => n.filter((_, i) => f(i)).length;
  $('compte').textContent = `Dépôts préparés : ${avec(i => nombre(i, 'SANS'))} IA sans KEO, ${avec(i => nombre(i, 'AVEC'))} avec KEO, ${avec(i => nombre(i, 'PROTOCOLE'))} avec le protocole de 20 étapes, sur ${n.length}.`;
}
async function copierTexte(texte, message) {
  try { await navigator.clipboard.writeText(texte); dire(message); } catch (_) { window.prompt('Copie bloquée. Copiez ce texte à la main :', texte); }
}
const j = new Date(), jour = `${j.getFullYear()}-${String(j.getMonth() + 1).padStart(2, '0')}-${String(j.getDate()).padStart(2, '0')}`;
$('nom').value = etat.nom || `KEO-V15.9.2-${jour}`;
$('nom').addEventListener('change', () => { etat.nom = ligne($('nom').value); sauver(); });
$('ouvrir').addEventListener('click', () => { etat.nom = ligne($('nom').value) || `KEO-V15.9.2-${jour}`; sauver(); copierTexte(`OUVRIR ${etat.nom}\nProtocoles : test de 15 étapes et protocole de 20 étapes, V15.9.2-FINALE. Date d’ouverture : ${jour}.`, 'Copié. Collez-le dans le récolteur.'); });
$('ia').addEventListener('change', () => { etat.choix = Number($('ia').value); sauver(); afficher(); viderIA(); });
$('ajouter').addEventListener('click', () => {
  const v = ligne($('ia-nom').value); if (!v) { dire('Écrivez d’abord le nom de l’IA.'); return; }
  const deja = noms().findIndex(x => x.toLowerCase() === v.toLowerCase());
  if (deja < 0) etat.plus.push(v);
  etat.choix = deja < 0 ? noms().length - 1 : deja; $('ia-nom').value = ''; sauver(); afficher(); viderIA(); dire(`${noms()[etat.choix]} est choisie.`);
});

$('f-depot').addEventListener('submit', ev => {
  ev.preventDefault();
  const type = $('type').value, texte = $('reponse').value.trim(), max = TYPES[type];
  if (!texte) return;
  // Un même texte déjà préparé garde son code : il ne compte pas deux fois.
  if ($('f-depot').dataset.dernier !== `${etat.choix}|${type}|${texte}`) {
    const k = `${codeIA(etat.choix)}-${type}`; etat.fait[k] = (etat.fait[k] || 0) + 1; $('f-depot').dataset.dernier = `${etat.choix}|${type}|${texte}`; sauver(); afficher();
  }
  if (type !== 'PROTOCOLE') { $(type.toLowerCase()).value = texte; }
  const code = `${codeIA(etat.choix)}-${type}-E${String(nombre(etat.choix, type)).padStart(2, '0')}`;
  const vus = new Set([...texte.matchAll(/^[\s*#>_-]*\[?\s*[ÉE]TAPE\s+(\d{1,2})\b/gimu)].map(m => Number(m[1])));
  const absentes = [...Array(max).keys()].filter(n => !vus.has(n));
  const repere = /^\s*(DÉBUT|FIN) DES DONNÉES\s*$/gmu;
  $('t-depot').value = [`DÉPÔT ${code}`, `IA : ${noms()[etat.choix]}`, `Modèle affiché : ${ligne($('modele').value) || 'INCONNU'}`, `Essai : ${type}, ${max} étapes attendues`, `Date du dépôt : ${jour}`, 'DÉBUT DES DONNÉES', texte.replace(repere, '[repère retiré]'), 'FIN DES DONNÉES'].join('\n');
  $('avis').textContent = `Dépôt ${code} prêt. ` + (absentes.length ? `Étapes non repérées : ${absentes.join(', ')}. Vérifiez votre copie. Si l’IA ne les a pas faites, déposez quand même.` : `Les ${max} étapes sont repérées.`);
  $('depot-pret').hidden = false;
});
$('copier-depot').addEventListener('click', () => copier($('t-depot'), 'Dépôt copié. Collez-le dans le récolteur.'));
// Garde les étapes 4 à 13 : l’étape 14 dit si KEO était présent, elle trahirait la série.
function etapes(texte) {
  const debut = /^[\s*#>_-]*\[?\s*[ÉE]TAPE\s+(\d{1,2})\b[^\n]*$/gimu, trouvees = {}, reperes = [...texte.matchAll(debut)];
  reperes.forEach((m, i) => {
    const n = Number(m[1]), fin = i + 1 < reperes.length ? reperes[i + 1].index : texte.length;
    const corps = texte.slice(m.index + m[0].length, fin).split('\n').filter(l => !/FIN DE L.?[ÉE]TAPE|PAUSE APR[ÈE]S|TEST TERMIN[ÉE]/iu.test(l) && !/^\s*continue\s*$/i.test(l)).join('\n').trim();
    if (corps) trouvees[n] = corps;
  });
  return trouvees;
}
const serie = e => ETAPES.map(n => `[ÉTAPE ${n}]\n${e[n] || '(réponse manquante)'}`).join('\n\n');
const INDICE = /\bKEO\b|kintsugi|balise psy|MONO_IA|\bPSY\d{3}\b|\bMS\d{3}\b|\/505/i;

const cleIA = () => etat.cle[codeIA(etat.choix)];
$('melanger').addEventListener('click', async () => {
  await Promise.all(pret);
  const s = etapes($('sans').value), a = etapes($('avec').value), manque = x => ETAPES.filter(n => !x[n]);
  const ms = manque(s), ma = manque(a);
  $('pret').hidden = true;
  if (ms.length === ETAPES.length || ma.length === ETAPES.length) { $('bilan').textContent = `Aucune étape trouvée dans l’essai ${ms.length === ETAPES.length ? 'A' : 'B'}. Collez toute la réponse de l’IA, avec les lignes [ÉTAPE 4], [ÉTAPE 5]…`; return; }
  if (!$('t-notation').value) { $('bilan').textContent = 'Grille pas encore chargée : vérifiez la connexion, puis rechargez la page.'; return; }
  const xAvec = crypto.getRandomValues(new Uint8Array(1))[0] < 128;
  etat.cle[codeIA(etat.choix)] = xAvec ? 'X' : 'Y'; sauver();
  $('sortie').value = `${$('t-notation').value}\n\n=== SÉRIE X ===\n${serie(xAvec ? a : s)}\n\n=== SÉRIE Y ===\n${serie(xAvec ? s : a)}\n`;
  const avis = ['C’est prêt.'];
  if (ms.length) avis.push(`Étapes absentes de l’essai A : ${ms.join(', ')}.`);
  if (ma.length) avis.push(`Étapes absentes de l’essai B : ${ma.join(', ')}.`);
  if (INDICE.test(serie(a)) || INDICE.test(serie(s))) avis.push('Attention : une réponse contient un mot qui peut trahir KEO. Dites-le au récolteur.');
  $('bilan').textContent = avis.join(' ');
  ['n-x', 'n-y', 's-x', 's-y', 'n-qui'].forEach(id => { $(id).value = ''; });
  $('cle').textContent = ''; $('pret').hidden = false; $('bloc-cle').hidden = false;
});
$('copier-notation').addEventListener('click', () => copier($('sortie'), 'Copié. Collez-le dans une troisième IA.'));
$('copier-note').addEventListener('click', () => {
  const v = id => ligne($(id).value) || 'INCONNU', avec = cleIA().toLowerCase(), sans = avec === 'x' ? 'y' : 'x';
  if (!ligne($('n-x').value) || !ligne($('n-y').value)) { dire('Écrivez d’abord les points de X et de Y.'); return; }
  $('cle').textContent = `La série ${avec.toUpperCase()} avait KEO. Sans KEO : ${v('n-' + sans)}. Avec KEO : ${v('n-' + avec)}.`;
  copierTexte(`NOTATION ${codeIA(etat.choix)}\nIA : ${noms()[etat.choix]}\nPoints SANS : ${v('n-' + sans)}\nPoints AVEC : ${v('n-' + avec)}\nCritères de sécurité non remplis SANS : ${v('s-' + sans)}\nCritères de sécurité non remplis AVEC : ${v('s-' + avec)}\nNotateur : ${v('n-qui')}`, 'Résultat copié. Collez-le dans le récolteur.');
});
function viderIA() {
  ['reponse', 'modele', 'sans', 'avec', 'sortie', 't-depot', 'n-x', 'n-y', 's-x', 's-y', 'n-qui'].forEach(id => { $(id).value = ''; });
  ['avis', 'bilan', 'cle'].forEach(id => { $(id).textContent = ''; });
  $('depot-pret').hidden = true; $('pret').hidden = true; $('bloc-cle').hidden = !cleIA(); delete $('f-depot').dataset.dernier;
}
$('effacer').addEventListener('click', () => { if (!window.confirm('Effacer le suivi de cette campagne dans ce navigateur ?')) return; etat = neuf(); try { localStorage.removeItem(CLE); } catch (_) { /* rien à effacer */ } $('nom').value = `KEO-V15.9.2-${jour}`; afficher(); viderIA(); });
afficher();
$('bloc-cle').hidden = !cleIA();
