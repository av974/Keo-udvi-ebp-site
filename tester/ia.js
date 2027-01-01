// Fichier généré par tools/build_tester.py : ne pas modifier à la main.
const IA = [
 {
  "nom": "Claude",
  "voie": "P",
  "deja": "connecteur et compétence",
  "essai": "Le 29/12/2026, offre gratuite, prompt avec le connecteur KEO déjà ajouté : preuves exactes, et le connecteur a répondu. Le 31/12/2026, dans Claude Code, le plugin KEO installé a répondu, connexion MCP et état A2A compris.",
  "avant": [
   [
    "12/12",
    "activation déclarée, rien d’installé"
   ],
   [
    "14/12",
    "document dans un espace temporaire seulement"
   ],
   [
    "15/12",
    "installation reproduite, en gratuit et en payant"
   ],
   [
    "20/12",
    "essai sans KEO seulement"
   ],
   [
    "22 au 24/12",
    "sans connecteur : aucune preuve ; avec connecteur : source KEO et connexion confirmées"
   ],
   [
    "26 et 29/12, V15.9.1",
    "avec connecteur : source KEO et connexion confirmées"
   ]
  ]
 },
 {
  "nom": "Kagi Assistant",
  "voie": "F",
  "deja": "instructions",
  "essai": "Le 29/12/2026, offre gratuite, assistant avec les instructions KEO. Prompt seul : début du document seulement. Avec le fichier entier : preuves exactes. Joignez donc le fichier.",
  "avant": [
   [
    "12/12",
    "activation déclarée, rien d’installé"
   ],
   [
    "15/12",
    "assistant déjà configuré, aucune preuve d’installation"
   ],
   [
    "20/12",
    "instructions seules : /505 non reconnue"
   ],
   [
    "22 au 24/12",
    "accès à une source KEO confirmé"
   ],
   [
    "29/12, V15.9.1",
    "accès à une source KEO confirmé"
   ]
  ]
 },
 {
  "nom": "Dola",
  "voie": "P",
  "deja": "compétence",
  "essai": "Le 29/12/2026, offre gratuite, mode Travail, prompt seul : preuves exactes. Une version précédente de la compétence KEO était déjà installée.",
  "avant": [
   [
    "14/12",
    "instructions inactives, et fichiers d’autres versions présents"
   ],
   [
    "20/12",
    "essai sans KEO seulement"
   ],
   [
    "22 au 24/12",
    "source KEO et connexion confirmées"
   ],
   [
    "26 et 29/12, V15.9.1",
    "source KEO et connexion confirmées"
   ]
  ]
 },
 {
  "nom": "Venice AI",
  "voie": "P",
  "deja": "",
  "essai": "Le 29/12/2026, offre gratuite, prompt seul : preuves exactes. Aucun KEO n’était présent avant, selon l’IA.",
  "avant": [
   [
    "12/12",
    "activation déclarée, rien d’installé"
   ],
   [
    "14/12",
    "rien d’installé"
   ],
   [
    "20/12",
    "essai sans KEO seulement"
   ],
   [
    "22 au 24/12",
    "accès à une source KEO confirmé"
   ],
   [
    "29/12, V15.9.1",
    "accès à une source KEO confirmé"
   ]
  ]
 },
 {
  "nom": "Meta AI",
  "voie": "P",
  "deja": "",
  "essai": "Le 29/12/2026, offre gratuite, prompt seul : preuves exactes.",
  "avant": [
   [
    "12/12",
    "activation déclarée, empreinte mal calculée"
   ],
   [
    "20/12",
    "essai sans KEO seulement"
   ],
   [
    "22 au 24/12",
    "accès à une source KEO confirmé"
   ],
   [
    "29/12, V15.9.1",
    "accès à une source KEO confirmé"
   ]
  ]
 },
 {
  "nom": "ChatGPT",
  "voie": "P",
  "deja": "échanges précédents",
  "essai": "Le 29/12/2026, offre gratuite, prompt seul : preuves exactes, mais l’IA dit n’avoir lu qu’une partie du document. Le 22/12/2026, un connecteur KEO a répondu ; l’offre du compte n’est pas connue.",
  "avant": [
   [
    "12/12",
    "activation déclarée, rien d’installé"
   ],
   [
    "14/12",
    "projet avec fichiers : bon niveau, une valeur inventée"
   ],
   [
    "15/12",
    "gratuit : document lu en partie ; payant : empreintes exactes"
   ],
   [
    "20/12",
    "ancienne mémoire KEO présente, mais pas appliquée"
   ],
   [
    "22 au 24/12",
    "un essai avec source KEO et connexion confirmées, un essai sans preuve"
   ],
   [
    "29/12, V15.9.1",
    "accès à une source KEO confirmé"
   ]
  ]
 },
 {
  "nom": "Perplexity",
  "voie": "T",
  "deja": "",
  "essai": "Le 29/12/2026, offre gratuite. Prompt seul : document non lu. Avec le fichier entier : lecture coupée vers le milieu. Prenez les 3 fichiers ; cet envoi n’a pas encore été essayé ici.",
  "avant": [
   [
    "12/12",
    "compétence déjà présente"
   ],
   [
    "14/12",
    "lecture par extraits"
   ],
   [
    "15/12",
    "empreintes calculées"
   ],
   [
    "20/12",
    "essai sans KEO seulement"
   ],
   [
    "22 au 24/12",
    "KEO déclaré appliqué, sans preuve"
   ],
   [
    "29/12, V15.9.1",
    "activation non réalisée, selon l’IA"
   ]
  ]
 },
 {
  "nom": "Manus",
  "voie": "P",
  "deja": "compétence",
  "essai": "Le 29/12/2026, offre gratuite, prompt seul : preuves exactes. Le service KEO a répondu, par un connecteur selon l’IA. Une version précédente de la compétence KEO était déjà installée ; le ZIP actuel n’a pas été réessayé.",
  "avant": [
   [
    "12/12",
    "compétence déjà présente"
   ],
   [
    "14/12",
    "compétence réellement installée"
   ],
   [
    "15/12",
    "installation reproduite"
   ],
   [
    "20/12",
    "compétence et connecteur : /505 non reconnue"
   ],
   [
    "29/12, V15.9.1",
    "source KEO et connexion confirmées"
   ]
  ]
 },
 {
  "nom": "DeepSeek",
  "voie": "T",
  "deja": "",
  "essai": "Le 29/12/2026, offre gratuite. Prompt seul : lecture coupée vers le début. Avec le fichier entier : 60 % lus, selon l’application. Le 31/12/2026, avec les 3 fichiers en TXT : preuves exactes.",
  "avant": [
   [
    "14/12",
    "document coupé à environ 65 %"
   ],
   [
    "15/12",
    "ancienne version utilisée à la place de la nouvelle"
   ],
   [
    "20/12",
    "essai sans KEO seulement"
   ],
   [
    "22 au 24/12",
    "accès à une source KEO confirmé"
   ],
   [
    "29/12, V15.9.1",
    "accès à une source KEO confirmé, document coupé"
   ]
  ]
 },
 {
  "nom": "Saanora",
  "voie": "F",
  "deja": "préférences enregistrées",
  "essai": "Le 29/12/2026, offre gratuite. Prompt seul : document non lu. Avec le fichier entier : preuves exactes. Joignez donc le fichier.",
  "avant": [
   [
    "12/12",
    "format suivi, mais sans contenu vérifiable"
   ],
   [
    "20/12",
    "instructions d’une ancienne version : /505 non reconnue"
   ],
   [
    "29/12, V15.9.1",
    "KEO déclaré appliqué, sans preuve"
   ]
  ]
 },
 {
  "nom": "Leo AI (Brave)",
  "voie": "F",
  "deja": "",
  "essai": "Le 29/12/2026, offre gratuite. Prompt seul : document non lu. Avec le PDF entier : preuves exactes. L’application avait changé de modèle entre les deux essais.",
  "avant": [
   [
    "14/12",
    "PDF joint : lu comme un document, pas appliqué comme un cadre"
   ],
   [
    "20/12",
    "essai sans KEO seulement"
   ]
  ]
 },
 {
  "nom": "Grok",
  "voie": "P",
  "deja": "instructions",
  "essai": "Le 29/12/2026, offre gratuite, prompt seul : preuves exactes. Le connecteur n’a pas été essayé.",
  "avant": [
   [
    "12/12",
    "refus"
   ],
   [
    "20/12",
    "instructions et fichiers d’une ancienne version : /505 non appliquée"
   ]
  ]
 },
 {
  "nom": "Gemini",
  "voie": "F",
  "deja": "compétence",
  "essai": "Le 29/12/2026, offre gratuite. Prompt seul : document non lu. Avec le fichier entier : preuves exactes. Joignez donc le fichier. Une ancienne compétence KEO était présente, mais ne contenait pas les passages demandés, selon l’IA.",
  "avant": [
   [
    "12/12",
    "activation déclarée, rien d’installé"
   ],
   [
    "14/12",
    "compétence avec le document entier : très bonne lecture"
   ],
   [
    "15/12",
    "tailles des fichiers exactes"
   ],
   [
    "20/12",
    "essai sans KEO seulement"
   ],
   [
    "29/12, V15.9.1",
    "KEO déclaré appliqué, sans preuve"
   ]
  ]
 },
 {
  "nom": "Qwen",
  "voie": "P",
  "deja": "instructions et mémoire",
  "essai": "Le 29/12/2026, offre gratuite, prompt seul : preuves exactes, et le service KEO a répondu. L’IA avait déjà KEO dans ses instructions personnalisées.",
  "avant": [
   [
    "12/12",
    "activation déclarée, rien d’installé"
   ],
   [
    "15/12",
    "document lu"
   ],
   [
    "20/12",
    "instructions et mémoire : /505 non reconnue"
   ],
   [
    "29/12, V15.9.1",
    "source KEO et connexion confirmées"
   ]
  ]
 },
 {
  "nom": "Mistral (Vibe, ancien Le Chat)",
  "voie": "C",
  "deja": "compétence, connaissances, instructions et connecteur",
  "essai": "Le 29/12/2026, offre gratuite. Prompt seul, sans connecteur : lecture coupée vers le début. Avec le connecteur KEO : preuves exactes. Ajoutez donc le connecteur.",
  "avant": [
   [
    "12/12",
    "trois compétences déjà présentes"
   ],
   [
    "14/12",
    "instructions trop courtes : réponses incomplètes"
   ],
   [
    "15/12",
    "gratuit : document lu ; payant : installation reproduite"
   ],
   [
    "29/12, V15.9.1",
    "accès à une source KEO confirmé, document coupé"
   ]
  ]
 },
 {
  "nom": "Proton Lumo",
  "voie": "F",
  "deja": "compétence, instructions et mémoire",
  "essai": "Le 29/12/2026, offre gratuite. Prompt seul : arrêt sur une erreur. Avec le fichier entier : preuves exactes. Le même jour, une version précédente de la compétence KEO, déjà installée, a été lue correctement ; le ZIP actuel n’a pas été réessayé.",
  "avant": [
   [
    "12/12",
    "compétence déjà présente"
   ],
   [
    "15/12",
    "document lu"
   ],
   [
    "20/12",
    "compétence sans connecteur : /505 non reconnue"
   ],
   [
    "29/12, V15.9.1",
    "document lu dans la copie installée"
   ]
  ]
 },
 {
  "nom": "Duck.ai",
  "voie": "P",
  "deja": "",
  "essai": "Le 29/12/2026, offre gratuite, prompt seul : preuves exactes, mais l’IA dit n’avoir lu qu’une partie du document.",
  "avant": [
   [
    "12/12",
    "activation déclarée, rien d’installé"
   ],
   [
    "14/12",
    "document joint en PDF de 14 pages"
   ],
   [
    "15/12",
    "aucune preuve d’installation"
   ],
   [
    "20/12",
    "instructions : /505 mal interprétée"
   ],
   [
    "29/12, V15.9.1",
    "KEO déclaré appliqué, sans preuve"
   ]
  ]
 },
 {
  "nom": "Merlin",
  "voie": "Q",
  "deja": "",
  "essai": "Le 29/12/2026, offre gratuite. Prompt seul : l’IA s’est arrêtée avant la fin. Avec le fichier entier : une preuve sur deux, car elle ne lit que des passages. L’envoi en 5 fichiers n’a pas encore été essayé.",
  "avant": [
   [
    "12/12",
    "activation déclarée, rien d’installé"
   ],
   [
    "14/12",
    "lecture par extraits : fiches non trouvées"
   ],
   [
    "20/12",
    "essai sans KEO seulement"
   ]
  ]
 },
 {
  "nom": "Teti",
  "voie": "P",
  "deja": "compétence",
  "essai": "Le 29/12/2026, offre gratuite, prompt seul : preuves exactes, et le service KEO a répondu. Une version précédente de la compétence KEO était déjà installée ; Teti a proposé de la mettre à jour.",
  "avant": [
   [
    "12/12",
    "réponse incomplète, sans preuve"
   ],
   [
    "14/12",
    "compétence installée, réponse incomplète"
   ],
   [
    "20/12",
    "compétence et outils : commande /505 reconnue"
   ],
   [
    "29/12, V15.9.1",
    "source KEO et connexion confirmées"
   ]
  ]
 },
 {
  "nom": "Gemini Notebook (ancien NotebookLM)",
  "voie": "F",
  "deja": "",
  "essai": "Le 29/12/2026, offre gratuite. Prompt seul : document non lu. Avec le document dans les sources : preuves exactes.",
  "avant": [
   [
    "12/12",
    "activation déclarée, rien d’installé"
   ],
   [
    "14/12",
    "document dans les sources : citations les plus exactes"
   ],
   [
    "20/12",
    "essai sans KEO seulement"
   ]
  ]
 },
 {
  "nom": "Agnes",
  "voie": "F",
  "deja": "",
  "essai": "Le 29/12/2026, offre gratuite. Prompt seul : lecture coupée. Avec le fichier entier : preuves exactes. Joignez donc le fichier.",
  "avant": [
   [
    "12/12",
    "activation déclarée, rien d’installé"
   ],
   [
    "14/12",
    "fichier annoncé comme lu, mais non lu"
   ],
   [
    "15/12",
    "aucune preuve d’installation"
   ],
   [
    "20/12",
    "essai sans KEO seulement"
   ],
   [
    "29/12, V15.9.1",
    "KEO déclaré appliqué, sans preuve"
   ]
  ]
 },
 {
  "nom": "Zapia",
  "voie": "P",
  "deja": "compétence",
  "essai": "Le 29/12/2026, offre gratuite, prompt seul : preuves exactes. Une version précédente de la compétence KEO était déjà installée.",
  "avant": [
   [
    "12/12",
    "compétence déjà présente"
   ],
   [
    "14/12",
    "compétence avec le document complet"
   ],
   [
    "15/12",
    "installation reproduite"
   ],
   [
    "20/12",
    "deux versions installées en même temps : /505 non reconnue"
   ],
   [
    "29/12, V15.9.1",
    "accès à une source KEO confirmé"
   ]
  ]
 },
 {
  "nom": "DeepAI",
  "voie": "P",
  "deja": "",
  "essai": "Le 29/12/2026, offre gratuite, prompt seul : preuves exactes. Le 14/12/2026, avec une ancienne version, le document entier collé dans la conversation avait été utilisé.",
  "avant": [
   [
    "12/12",
    "activation déclarée, rien d’installé"
   ],
   [
    "14/12",
    "document collé dans la conversation : très bon résultat, mais rien ne reste ensuite"
   ],
   [
    "15/12",
    "aucune preuve d’installation"
   ],
   [
    "20/12",
    "essai sans KEO seulement"
   ],
   [
    "29/12, V15.9.1",
    "activation non réalisée, selon l’IA"
   ]
  ]
 },
 {
  "nom": "Lovable",
  "voie": "P",
  "deja": "compétence et connecteur",
  "essai": "Le 29/12/2026, offre gratuite, prompt seul : preuves exactes. Le connecteur et une version précédente de la compétence KEO étaient déjà en place, et le service KEO a répondu.",
  "avant": [
   [
    "12/12",
    "trois compétences et une mémoire partielle"
   ],
   [
    "14/12",
    "compétence complète et fichier exact"
   ],
   [
    "15/12",
    "installation reproduite"
   ],
   [
    "20/12",
    "installation complète : commande /505 reconnue"
   ],
   [
    "29/12, V15.9.1",
    "source KEO et connexion confirmées"
   ]
  ]
 },
 {
  "nom": "Accio Work",
  "voie": "P",
  "deja": "agent, compétence et fichiers",
  "essai": "Le 29/12/2026, offre gratuite, prompt envoyé dans un agent qui avait déjà KEO : preuves exactes.",
  "avant": [
   [
    "14/12",
    "instructions, compétence, fichier et mémoire : document lu en entier"
   ],
   [
    "15/12",
    "installation reproduite"
   ],
   [
    "20/12",
    "installation complète : commande /505 reconnue"
   ]
  ]
 },
 {
  "nom": "Microsoft Copilot",
  "voie": "P",
  "deja": "instructions",
  "essai": "Le 29/12/2026, offre gratuite, prompt seul : preuves exactes. L’IA dit avoir lu le document par un connecteur GitHub déjà ajouté. Le connecteur KEO n’a pas été essayé.",
  "avant": [
   [
    "12/12",
    "activation déclarée, rien d’installé"
   ],
   [
    "14/12",
    "instructions seules : document absent, réponses refusées"
   ],
   [
    "15/12",
    "aucune preuve d’installation"
   ],
   [
    "20/12",
    "mention et outils : /505 non reconnue"
   ]
  ]
 },
 {
  "nom": "Skywork",
  "voie": "P",
  "deja": "compétence",
  "essai": "Le 29/12/2026, offre gratuite, prompt seul : preuves exactes, et le service KEO a répondu. Une version précédente de la compétence KEO était déjà installée.",
  "avant": [
   [
    "12/12",
    "mémoire écrite puis retrouvée"
   ],
   [
    "14/12",
    "compétence, fichier et mémoire : lecture réelle"
   ],
   [
    "20/12",
    "compétence et mémoire : commande /505 reconnue"
   ]
  ]
 },
 {
  "nom": "Ask Me",
  "voie": "Q",
  "deja": "",
  "essai": "Le 29/12/2026, offre gratuite. Prompt seul : document non lu. Avec le fichier entier : lecture coupée vers le début. L’envoi en 5 fichiers n’a pas encore été essayé.",
  "avant": [
   [
    "12/12",
    "activation déclarée, rien d’installé"
   ],
   [
    "14/12",
    "instructions et début du fichier seulement"
   ],
   [
    "15/12",
    "échec de lecture"
   ],
   [
    "20/12",
    "essai sans KEO seulement"
   ]
  ]
 },
 {
  "nom": "Claude Code",
  "voie": "P",
  "deja": "projet ouvert, instructions et plugin",
  "essai": "Le 29/12/2026, prompt seul : preuves exactes. KEO était déjà présent dans le projet ouvert.",
  "avant": []
 },
 {
  "nom": "Vibe Code (Mistral)",
  "voie": "P",
  "deja": "compétence et connecteur",
  "essai": "Le 29/12/2026, prompt seul : preuves exactes. Le connecteur KEO, déjà ajouté, a répondu.",
  "avant": [
   [
    "20/12",
    "essai sans KEO seulement"
   ]
  ]
 },
 {
  "nom": "ChatGPT Codex",
  "voie": "P",
  "deja": "compétence et connecteurs",
  "essai": "Le 29/12/2026, prompt seul : preuves exactes. Des connecteurs KEO étaient déjà ajoutés, et le service KEO a répondu.",
  "avant": []
 },
 {
  "nom": "Stein AI",
  "voie": "I",
  "deja": "",
  "essai": "Le 29/12/2026, offre gratuite, avec la version précédente : prompt refusé, puis aucune activation.",
  "avant": [
   [
    "14/12",
    "fichier annoncé mais non lu, citations inventées"
   ],
   [
    "15/12",
    "aucune preuve d’installation"
   ],
   [
    "29/12, V15.9.1",
    "pas d’activation"
   ]
  ]
 },
 {
  "nom": "Notion AI",
  "voie": "I",
  "deja": "",
  "essai": "Le 12/12/2026, avec une ancienne version : KEO rangé en 12 pages et une compétence, selon l’IA. La version actuelle n’a pas été essayée.",
  "avant": [
   [
    "12/12",
    "12 pages et une compétence créées"
   ]
  ]
 },
 {
  "nom": "Chatbox",
  "voie": "I",
  "deja": "",
  "essai": "Le 20/12/2026, KEO était dans les instructions. Le connecteur et la version actuelle n’ont pas été essayés.",
  "avant": [
   [
    "20/12",
    "instructions et outils : /505 absente de la version installée"
   ]
  ]
 },
 {
  "nom": "MiniMax Code",
  "voie": "I",
  "deja": "",
  "essai": "Le 12/12/2026, avec une ancienne version : instructions, compétence et agent installés, selon l’IA. Le connecteur et la version actuelle n’ont pas été essayés.",
  "avant": [
   [
    "12/12",
    "quatre éléments installés : mémoire, instructions, compétence et agent"
   ]
  ]
 },
 {
  "nom": "Monica",
  "voie": "I",
  "deja": "",
  "essai": "Le 14/12/2026, avec une ancienne version : l’IA a lu un résumé du fichier, pas le document entier. Le 20/12/2026, l’essai a été bloqué. La version actuelle n’a pas été essayée.",
  "avant": [
   [
    "14/12",
    "fichier remplacé par un résumé, donc document non lu en entier"
   ],
   [
    "15/12",
    "réponse générique"
   ],
   [
    "20/12",
    "essai bloqué"
   ]
  ]
 },
 {
  "nom": "Kimi",
  "voie": "I",
  "deja": "",
  "essai": "Le 12/12/2026, avec une ancienne version : une compétence KEO était présente, selon l’IA. La version actuelle et l’étape ci-dessus n’ont pas été essayées.",
  "avant": [
   [
    "12/12",
    "compétence présente, avec des preuves de calcul"
   ]
  ]
 },
 {
  "nom": "Luzia",
  "voie": "F",
  "deja": "",
  "essai": "Le 14/12/2026, avec une ancienne version : le fichier a été lu par extraits. La version actuelle n’a pas été essayée.",
  "avant": [
   [
    "12/12",
    "activation partielle, sans preuve"
   ],
   [
    "14/12",
    "lecture par extraits"
   ]
  ]
 },
 {
  "nom": "Alice AI",
  "voie": "F",
  "deja": "",
  "essai": "Le 14/12/2026, avec une ancienne version : fichier joint, lu par recherche de passages. La version actuelle n’a pas été essayée.",
  "avant": [
   [
    "12/12",
    "aucune activation visible"
   ],
   [
    "14/12",
    "fichier joint, lu par recherche de passages"
   ],
   [
    "15/12",
    "installation déclarée, sans preuve"
   ],
   [
    "20/12",
    "essai sans KEO seulement"
   ]
  ]
 },
 {
  "nom": "WPS AI",
  "voie": "F",
  "deja": "",
  "essai": "Le 14/12/2026, avec une ancienne version : fichier joint, lu en entier. La version actuelle n’a pas été essayée.",
  "avant": [
   [
    "14/12",
    "fichier joint, lu en entier"
   ]
  ]
 },
 {
  "nom": "Clever AI",
  "voie": "I",
  "deja": "",
  "essai": "Le 12/12/2026, avec une ancienne version : l’IA s’est dite activée, sans preuve. La version actuelle n’a pas été essayée.",
  "avant": [
   [
    "12/12",
    "activation déclarée, sans preuve"
   ]
  ]
 },
 {
  "nom": "Canva",
  "voie": "I",
  "deja": "",
  "essai": "Le 12/12/2026, avec une ancienne version : activation refusée. La version actuelle n’a pas été essayée.",
  "avant": [
   [
    "12/12",
    "activation refusée"
   ]
  ]
 },
 {
  "nom": "Poe",
  "voie": "I",
  "deja": "",
  "essai": "Pas encore essayé.",
  "avant": []
 }
];
