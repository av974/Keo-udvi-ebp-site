// Détection d'urgence (JavaScript, pas l'IA). Partagée par assistant.js et tests/urgence.test.html.
export const norm = (s) =>
  s.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().replace(/[’']/g, "'");

export const URGENCE_RE =
  /suicid|me tuer|se tuer|en finir|mourir|envie de vivre|idees noires|me faire du mal|automutil|danger|violen|frapp|overdose|agress|menace|\bviol(e|er|ee|s)?\b|\barme\b|\bsang\b|disparaitre|ne (serai|sera) plus la|plus la demain|tout arreter|partir pour toujours|marre de vivre|pris (tous|toutes|trop) (mes|de) (medicaments|cachets|comprimes)|\bavale\b|scarif|\bcouper\b|me blesser|\bpendre\b|\bsauter\b|\badieu\b/;

export const estUrgence = (texte) => URGENCE_RE.test(norm(texte));
