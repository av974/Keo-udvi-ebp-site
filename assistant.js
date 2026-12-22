// Assistant KEO : 100 % statique, aucune donnée envoyée, aucun stockage.
const MODEL_ID = "Qwen2.5-0.5B-Instruct-q4f16_1-MLC";
const $ = (s) => document.querySelector(s);

// Sélection éditoriale de fiches (rôle -> but). Les ID sont vérifiés au chargement.
const SELECTION = {
  urgence: { _: ["PSY003", "PSY004", "PSY005", "MS019", "MS020"] },
  comprendre: {
    personne: ["PSY002", "PSY011", "PSY007", "PSY006"],
    proche: ["PSY018", "PSY019", "MS015"],
    benevole: ["MS001", "MS002", "PSY001", "MS016"],
  },
  echange: {
    personne: ["PSY008", "PSY016"],
    proche: ["PSY018", "PSY016"],
    benevole: ["PSY016", "MS018", "MS011"],
  },
};

const URGENCE_RE =
  /^\/505\b|suicid|me tuer|se tuer|en finir|mourir|envie de vivre|idees noires|me faire du mal|automutil|danger|violen|frapp|overdose|agress|menace|\bviol(e|er|ee|s)?\b|\barme\b|\bsang\b/;

const norm = (s) =>
  s.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().replace(/[’']/g, "'");

let DATA = null;
let BLOC = "";

async function charger() {
  try {
    const [d, b] = await Promise.all([
      fetch("./assistant-data/fiches.json").then((r) => r.ok ? r.json() : Promise.reject(r.status)),
      fetch("./assistant-data/bloc-keo.txt").then((r) => r.ok ? r.text() : Promise.reject(r.status)),
    ]);
    DATA = d;
    BLOC = b;
    $("#bloc-texte").value = b;
    $("#lien-maitre").href = d.master.url;
  } catch (e) {
    $("#bloc-texte").value = "Données non chargées (ouvrez la page via le site publié, pas depuis un fichier local).";
    $("#copie-statut").textContent = "Données non chargées.";
  }
}

// ---------- Partie A ----------
$("#copier-bloc").addEventListener("click", async () => {
  const statut = $("#copie-statut");
  if (!BLOC) { statut.textContent = "Bloc indisponible."; return; }
  try {
    await navigator.clipboard.writeText(BLOC);
    statut.textContent = "Bloc copié. Collez-le maintenant dans votre IA.";
  } catch (e) {
    const ta = $("#bloc-texte");
    ta.closest("details").open = true;
    ta.focus();
    ta.select();
    statut.textContent = "Copie automatique impossible : le texte est sélectionné, utilisez « Copier » de votre téléphone.";
  }
});

// ---------- Partie B ----------
const permalien = (ligne) => `${DATA.master.url}#L${ligne}`;

function carteExtrait(titre, ref, texte, ligne) {
  const art = document.createElement("article");
  art.className = "extrait";
  const h = document.createElement("h3");
  h.textContent = titre;
  const p = document.createElement("p");
  p.className = "ref";
  p.append(`${ref} · `);
  const a = document.createElement("a");
  a.href = permalien(ligne);
  a.rel = "noopener";
  a.textContent = `Voir dans le maître (ligne ${ligne})`;
  p.append(a);
  const t = document.createElement("div");
  t.className = "texte";
  t.textContent = texte;
  art.append(h, p, t);
  return art;
}

const carteFiche = (f) =>
  carteExtrait(`${f.id} — ${f.title} (${f.command})`, `${f.section} du maître`, f.body, f.line);

function carteSection(cle) {
  const s = DATA.sections[cle];
  return carteExtrait(s.title.replace(/`/g, ""), `§${cle} du maître`, s.text, s.line);
}

function carteInconnue(id) {
  const art = document.createElement("article");
  art.className = "extrait";
  art.textContent = `ID INCONNU : ${id}`;
  return art;
}

function fichesParIds(ids) {
  return ids.map((id) => {
    const f = DATA.fiches.find((x) => x.id === id);
    return f ? carteFiche(f) : carteInconnue(id);
  });
}

function afficher(noeuds) {
  const zone = $("#resultats");
  zone.replaceChildren(...noeuds);
  zone.focus();
}

$("#parcours").addEventListener("submit", (ev) => {
  ev.preventDefault();
  if (!DATA) { afficher([carteInconnue("données non chargées")]); return; }
  const role = new FormData(ev.target).get("role");
  const but = new FormData(ev.target).get("but");
  if (!role || !but) {
    const p = document.createElement("p");
    p.textContent = "Choisissez une réponse à chaque étape.";
    afficher([p]);
    return;
  }
  const rechercheZone = $("#recherche-zone");
  rechercheZone.hidden = but !== "fiche";
  if (but === "fiche") {
    $("#recherche").value = "";
    afficher([]);
    $("#recherche").focus();
    return;
  }
  const ids = SELECTION[but][role] || SELECTION[but]._;
  const noeuds = [];
  if (but === "urgence") noeuds.push(carteSection("8.3"));
  noeuds.push(...fichesParIds(ids));
  noeuds.push(carteSection("8.1"));
  afficher(noeuds);
});

$("#recherche").addEventListener("input", (ev) => {
  const q = norm(ev.target.value.trim());
  const zone = $("#resultats");
  if (!q || !DATA) { zone.replaceChildren(); return; }
  if (/^\/505\b/.test(q)) { zone.replaceChildren(carteSection("8.3"), ...fichesParIds(SELECTION.urgence._)); return; }
  const trouvees = DATA.fiches.filter((f) => norm(`${f.id} ${f.title} ${f.command}`).includes(q));
  if (!trouvees.length) {
    const p = document.createElement("p");
    p.textContent = "Aucun titre ne correspond.";
    zone.replaceChildren(p);
    return;
  }
  zone.replaceChildren(...trouvees.slice(0, 30).map(carteFiche));
});

// ---------- Partie C : IA locale ----------
let engine = null;
let webllm = null;

const statutIA = (t) => { $("#ia-statut").textContent = t; };

$("#ia-activer").addEventListener("click", () => {
  if (!("gpu" in navigator)) {
    statutIA("WebGPU n’est pas disponible sur cet appareil ou ce navigateur. Utilisez la partie A (votre IA) ou la partie B (parcours guidé).");
    return;
  }
  $("#ia-confirmation").hidden = false;
  $("#ia-confirmer").focus();
});

$("#ia-annuler").addEventListener("click", () => {
  $("#ia-confirmation").hidden = true;
  $("#ia-activer").focus();
});

$("#ia-confirmer").addEventListener("click", async () => {
  $("#ia-confirmation").hidden = true;
  const prog = $("#ia-progres");
  prog.hidden = false;
  prog.value = 0;
  statutIA("Chargement du modèle…");
  try {
    webllm = await import("./vendor/web-llm.js");
    engine = await webllm.CreateMLCEngine(MODEL_ID, {
      initProgressCallback: (p) => {
        prog.value = p.progress || 0;
        statutIA(p.text || "Chargement du modèle…");
      },
    });
    prog.hidden = true;
    statutIA("Modèle prêt. Il fonctionne dans votre navigateur.");
    $("#ia-chat").hidden = false;
    $("#ia-question").focus();
  } catch (e) {
    prog.hidden = true;
    engine = null;
    statutIA("Échec du chargement du modèle. Utilisez la partie A ou B.");
  }
});

function extraitsPourQuestion(question) {
  const mots = norm(question).split(/[^a-z0-9]+/).filter((m) => m.length > 3);
  const notes = DATA.fiches
    .map((f) => {
      const t = norm(`${f.title} ${f.body}`);
      return { f, n: mots.filter((m) => t.includes(m)).length };
    })
    .filter((x) => x.n > 0)
    .sort((a, b) => b.n - a.n)
    .slice(0, 3)
    .map((x) => x.f);
  const blocs = notes.map((f) => `[${f.id} — ${f.title}]\n${f.body.slice(0, 1200)}`);
  blocs.push(`[§8.1 — principes]\n${DATA.sections["8.1"].text.slice(0, 1800)}`);
  return blocs.join("\n\n");
}

$("#ia-form").addEventListener("submit", async (ev) => {
  ev.preventDefault();
  const question = $("#ia-question").value.trim();
  const rep = $("#ia-reponse");
  const urg = $("#ia-urgence");
  if (!question || !engine || !DATA) return;
  // Filtre JavaScript, avant tout appel au modèle.
  if (URGENCE_RE.test(norm(question))) {
    urg.hidden = false;
    rep.textContent = "";
    urg.focus();
    return;
  }
  urg.hidden = true;
  rep.textContent = "…";
  $("#ia-envoyer").disabled = true;
  try {
    const systeme = `${DATA.noyau.text}\n\nRéponds uniquement à partir des extraits fournis ; si l'information manque, dis-le et renvoie vers un professionnel ou vers la partie A.`;
    const flux = await engine.chat.completions.create({
      messages: [
        { role: "system", content: systeme },
        { role: "user", content: `EXTRAITS :\n${extraitsPourQuestion(question)}\n\nQUESTION :\n${question}` },
      ],
      stream: true,
      temperature: 0.3,
      max_tokens: 400,
    });
    let texte = "";
    for await (const morceau of flux) {
      texte += morceau.choices[0]?.delta?.content || "";
      rep.textContent = texte;
    }
  } catch (e) {
    rep.textContent = "Erreur du modèle local. Utilisez la partie A ou B.";
  } finally {
    $("#ia-envoyer").disabled = false;
  }
});

$("#ia-effacer").addEventListener("click", async () => {
  try {
    if (engine) { await engine.unload(); engine = null; }
    webllm = webllm || (await import("./vendor/web-llm.js"));
    await webllm.deleteModelAllInfoInCache(MODEL_ID);
    $("#ia-chat").hidden = true;
    $("#ia-reponse").textContent = "";
    statutIA("Modèle effacé du stockage de ce navigateur.");
  } catch (e) {
    statutIA("Effacement impossible automatiquement : videz les données du site dans les réglages de votre navigateur.");
  }
});

charger();
