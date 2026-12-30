# KEO public presentation site

A French landing page based on the `keo-udvi-ebp.md` source document.

- `/` — accessible overview of the KEO framework.
- `/styles.css` — charte graphique KEO v1.0 (Nuit, Or, Ivoire, Papier, Lagon), thèmes clair et sombre.
- `/assets/keo-symbole-*.svg` — symbole KEO de la charte ; `/assets/fonts/` — police Inter (SIL OFL 1.1).
- `/media/` — animated SVG motion graphic and explanation page. This is browser-rendered vector animation, not an MP4/WebM video.
- `/assistant.html` — assistant d'orientation statique : (A) bloc KEO à copier pour son IA, (B) parcours guidé sans IA, (C) IA locale expérimentale (WebLLM, désactivée par défaut). Données : `assistant-data/` (générées par `tools/build_assistant_data.py` depuis le maître). Bundle WebLLM local : `vendor/web-llm.js` (Apache-2.0, `vendor/LICENSE-web-llm.txt`).
- Plugin Claude Code et serveur MCP public : bouton de la section « Ressources » vers la section du README de `av974/Keo-udvi-ebp` (lien actif après fusion de av974/Keo-udvi-ebp#19).
- Publication : GitHub Pages via le workflow `.github/workflows/pages.yml` (Settings → Pages → Source : « GitHub Actions »), à chaque fusion sur `main`.

This is an editorial presentation, not clinical advice, a certification, an independently verified audit, or evidence of affiliation with any organization named in the source document.
