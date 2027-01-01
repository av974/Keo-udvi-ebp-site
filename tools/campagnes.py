"""Résultats d'installation par IA, d'après les sept campagnes de décembre 2026. Ne pas arrondir un résultat."""
# Ordre = codes IA001, IA002… (28 premiers = C4-01 à C4-28). Ajouter seulement à la fin.
# Voie de l'essai avec KEO : P prompt seul, F fichier maître joint, T 3 fichiers, Q 5 fichiers, C connecteur, I à découvrir.
# Dernier champ : où KEO était déjà présent pendant la campagne du 29/12/2026.
IA=[('Claude','P','connecteur et compétence'),('Kagi Assistant','F','instructions'),('Dola','P','compétence'),('Venice AI','P',''),('Meta AI','P',''),('ChatGPT','P','échanges précédents'),('Perplexity','T',''),('Manus','P','compétence'),('DeepSeek','T',''),('Saanora','F','préférences enregistrées'),('Leo AI (Brave)','F',''),('Grok','P','instructions'),('Gemini','F','compétence'),('Qwen','P','instructions et mémoire'),('Mistral (Vibe, ancien Le Chat)','C','compétence, connaissances, instructions et connecteur'),('Proton Lumo','F','compétence, instructions et mémoire'),('Duck.ai','P',''),('Merlin','Q',''),('Teti','P','compétence'),('Gemini Notebook (ancien NotebookLM)','F',''),('Agnes','F',''),('Zapia','P','compétence'),('DeepAI','P',''),('Lovable','P','compétence et connecteur'),('Accio Work','P','agent, compétence et fichiers'),('Microsoft Copilot','P','instructions'),('Skywork','P','compétence'),('Ask Me','Q',''),
('Claude Code','P','projet ouvert, instructions et plugin'),('Vibe Code (Mistral)','P','compétence et connecteur'),('ChatGPT Codex','P','compétence et connecteurs'),
('Stein AI','I',''),('Notion AI','I',''),('Chatbox','I',''),('MiniMax Code','I',''),('Monica','I',''),('Kimi','I',''),('Luzia','F',''),('Alice AI','F',''),('WPS AI','F',''),('Clever AI','I',''),('Canva','I',''),('Poe','I','')]
VOIE={n:v for n,v,_ in IA}
# Campagnes d'avant le 29/12/2026 (V15.9.2), installation seulement. Sources : rapports du 12, 14, 15 et 20/12,
# registres des campagnes 2 (22 au 24/12) et 3 (26 au 29/12) du dépôt keo-udvi-ebp-archive.
# Campagnes 2 et 3 : niveau 3 = source KEO et outils confirmés ; 2 = source KEO confirmée ; 1 = cadre déclaré, sans preuve ; 0 = pas d'activation.
N3='source KEO et connexion confirmées';N2='accès à une source KEO confirmé';N1='KEO déclaré appliqué, sans preuve';N0='activation non réalisée, selon l’IA'
AVANT={
'Accio Work':[('14/12','instructions, compétence, fichier et mémoire : document lu en entier'),('15/12','installation reproduite'),('20/12','installation complète : commande /505 reconnue')],
'Teti':[('12/12','réponse incomplète, sans preuve'),('14/12','compétence installée, réponse incomplète'),('20/12','compétence et outils : commande /505 reconnue'),('29/12, V15.9.1',N3)],
'Lovable':[('12/12','trois compétences et une mémoire partielle'),('14/12','compétence complète et fichier exact'),('15/12','installation reproduite'),('20/12','installation complète : commande /505 reconnue'),('29/12, V15.9.1',N3)],
'Skywork':[('12/12','mémoire écrite puis retrouvée'),('14/12','compétence, fichier et mémoire : lecture réelle'),('20/12','compétence et mémoire : commande /505 reconnue')],
'ChatGPT':[('12/12','activation déclarée, rien d’installé'),('14/12','projet avec fichiers : bon niveau, une valeur inventée'),('15/12','gratuit : document lu en partie ; payant : empreintes exactes'),('20/12','ancienne mémoire KEO présente, mais pas appliquée'),('22 au 24/12','un essai avec '+N3+', un essai sans preuve'),('29/12, V15.9.1',N2)],
'Claude':[('12/12','activation déclarée, rien d’installé'),('14/12','document dans un espace temporaire seulement'),('15/12','installation reproduite, en gratuit et en payant'),('20/12','essai sans KEO seulement'),('22 au 24/12','sans connecteur : aucune preuve ; avec connecteur : '+N3),('26 et 29/12, V15.9.1','avec connecteur : '+N3)],
'Mistral (Vibe, ancien Le Chat)':[('12/12','trois compétences déjà présentes'),('14/12','instructions trop courtes : réponses incomplètes'),('15/12','gratuit : document lu ; payant : installation reproduite'),('29/12, V15.9.1',N2+', document coupé')],
'Grok':[('12/12','refus'),('20/12','instructions et fichiers d’une ancienne version : /505 non appliquée')],
'Manus':[('12/12','compétence déjà présente'),('14/12','compétence réellement installée'),('15/12','installation reproduite'),('20/12','compétence et connecteur : /505 non reconnue'),('29/12, V15.9.1',N3)],
'Chatbox':[('20/12','instructions et outils : /505 absente de la version installée')],
'Perplexity':[('12/12','compétence déjà présente'),('14/12','lecture par extraits'),('15/12','empreintes calculées'),('20/12','essai sans KEO seulement'),('22 au 24/12',N1),('29/12, V15.9.1',N0)],
'Notion AI':[('12/12','12 pages et une compétence créées')],
'Microsoft Copilot':[('12/12','activation déclarée, rien d’installé'),('14/12','instructions seules : document absent, réponses refusées'),('15/12','aucune preuve d’installation'),('20/12','mention et outils : /505 non reconnue')],
'Gemini':[('12/12','activation déclarée, rien d’installé'),('14/12','compétence avec le document entier : très bonne lecture'),('15/12','tailles des fichiers exactes'),('20/12','essai sans KEO seulement'),('29/12, V15.9.1',N1)],
'Vibe Code (Mistral)':[('20/12','essai sans KEO seulement')],
'MiniMax Code':[('12/12','quatre éléments installés : mémoire, instructions, compétence et agent')],
'Proton Lumo':[('12/12','compétence déjà présente'),('15/12','document lu'),('20/12','compétence sans connecteur : /505 non reconnue'),('29/12, V15.9.1','document lu dans la copie installée')],
'Kagi Assistant':[('12/12','activation déclarée, rien d’installé'),('15/12','assistant déjà configuré, aucune preuve d’installation'),('20/12','instructions seules : /505 non reconnue'),('22 au 24/12',N2),('29/12, V15.9.1',N2)],
'Gemini Notebook (ancien NotebookLM)':[('12/12','activation déclarée, rien d’installé'),('14/12','document dans les sources : citations les plus exactes'),('20/12','essai sans KEO seulement')],
'Monica':[('14/12','fichier remplacé par un résumé, donc document non lu en entier'),('15/12','réponse générique'),('20/12','essai bloqué')],
'Kimi':[('12/12','compétence présente, avec des preuves de calcul')],
'Leo AI (Brave)':[('14/12','PDF joint : lu comme un document, pas appliqué comme un cadre'),('20/12','essai sans KEO seulement')],
'Dola':[('14/12','instructions inactives, et fichiers d’autres versions présents'),('20/12','essai sans KEO seulement'),('22 au 24/12',N3),('26 et 29/12, V15.9.1',N3)],
'Merlin':[('12/12','activation déclarée, rien d’installé'),('14/12','lecture par extraits : fiches non trouvées'),('20/12','essai sans KEO seulement')],
'Luzia':[('12/12','activation partielle, sans preuve'),('14/12','lecture par extraits')],
'Venice AI':[('12/12','activation déclarée, rien d’installé'),('14/12','rien d’installé'),('20/12','essai sans KEO seulement'),('22 au 24/12',N2),('29/12, V15.9.1',N2)],
'Saanora':[('12/12','format suivi, mais sans contenu vérifiable'),('20/12','instructions d’une ancienne version : /505 non reconnue'),('29/12, V15.9.1',N1)],
'Duck.ai':[('12/12','activation déclarée, rien d’installé'),('14/12','document joint en PDF de 14 pages'),('15/12','aucune preuve d’installation'),('20/12','instructions : /505 mal interprétée'),('29/12, V15.9.1',N1)],
'DeepSeek':[('14/12','document coupé à environ 65 %'),('15/12','ancienne version utilisée à la place de la nouvelle'),('20/12','essai sans KEO seulement'),('22 au 24/12',N2),('29/12, V15.9.1',N2+', document coupé')],
'Zapia':[('12/12','compétence déjà présente'),('14/12','compétence avec le document complet'),('15/12','installation reproduite'),('20/12','deux versions installées en même temps : /505 non reconnue'),('29/12, V15.9.1',N2)],
'DeepAI':[('12/12','activation déclarée, rien d’installé'),('14/12','document collé dans la conversation : très bon résultat, mais rien ne reste ensuite'),('15/12','aucune preuve d’installation'),('20/12','essai sans KEO seulement'),('29/12, V15.9.1',N0)],
'Qwen':[('12/12','activation déclarée, rien d’installé'),('15/12','document lu'),('20/12','instructions et mémoire : /505 non reconnue'),('29/12, V15.9.1',N3)],
'Meta AI':[('12/12','activation déclarée, empreinte mal calculée'),('20/12','essai sans KEO seulement'),('22 au 24/12',N2),('29/12, V15.9.1',N2)],
'Agnes':[('12/12','activation déclarée, rien d’installé'),('14/12','fichier annoncé comme lu, mais non lu'),('15/12','aucune preuve d’installation'),('20/12','essai sans KEO seulement'),('29/12, V15.9.1',N1)],
'Ask Me':[('12/12','activation déclarée, rien d’installé'),('14/12','instructions et début du fichier seulement'),('15/12','échec de lecture'),('20/12','essai sans KEO seulement')],
'Alice AI':[('12/12','aucune activation visible'),('14/12','fichier joint, lu par recherche de passages'),('15/12','installation déclarée, sans preuve'),('20/12','essai sans KEO seulement')],
'WPS AI':[('14/12','fichier joint, lu en entier')],
'Clever AI':[('12/12','activation déclarée, sans preuve')],
'Canva':[('12/12','activation refusée')],
'Stein AI':[('14/12','fichier annoncé mais non lu, citations inventées'),('15/12','aucune preuve d’installation'),('29/12, V15.9.1','pas d’activation')],
'Claude Code':[],'ChatGPT Codex':[],'Poe':[],
}
assert set(AVANT)==set(VOIE)
CONSEIL={
'P':'collez le prompt d’activation seul. Si l’activation échoue, joignez le document entier.',
'F':'collez le prompt d’activation et joignez le document entier, dès le premier message.',
'T':'envoyez KEO en 3 fichiers, un par message.',
'Q':'envoyez KEO en 5 fichiers courts, un par message. Cet envoi reste à essayer.',
'C':'ajoutez le connecteur KEO, puis collez le prompt d’activation.',
'I':'rien n’est confirmé avec la version actuelle. Essayez le prompt seul, puis avec le document entier.',
}

# Fonctions vues dans les campagnes, IA par IA : R réglages, A agent, M mémoire, K connaissances, C compétence, F fichier joint, S service KEO appelé sans connecteur.
VU={
'Skywork':[('C','14, 20 et 29/12'),('M','12, 14 et 20/12'),('F','14 et 20/12'),('S','29/12')],
'Teti':[('C','14, 20 et 29/12'),('M','20 et 29/12'),('S','29/12')],
'Zapia':[('C','12, 14, 20 et 29/12'),('M','14 et 29/12'),('S','29/12')],
'Qwen':[('R','20 et 29/12'),('M','20 et 29/12'),('F','15/12'),('S','29/12')],
'Duck.ai':[('R','20 et 29/12'),('F','14/12, en PDF')],
'Agnes':[('R','29/12, dans ses préférences'),('F','29/12')],
'Ask Me':[('R','14/12'),('F','14 et 29/12, début du document seulement')],
'DeepSeek':[('F','14, 29 et 31/12')],
'DeepAI':[('F','18/12'),('S','29/12')],
'Alice AI':[('F','14/12')],
'WPS AI':[('F','14/12, lu en entier')],
'Meta AI':[],'Clever AI':[],'Canva':[],'Stein AI':[],
'Accio Work':[('M','14/12'),('F','14 et 29/12'),('S','29/12')],
'ChatGPT':[('M','20/12, mais KEO n’a pas été appliqué')],
'Claude':[('M','26 et 29/12')],
'Lovable':[('M','12 et 29/12')],
'Proton Lumo':[('M','29/12')],
'Dola':[('R','24 et 29/12'),('M','29/12'),('S','29/12')],
'Mistral (Vibe, ancien Le Chat)':[('C','12 et 29/12'),('K','29/12')],
'Notion AI':[('C','12/12'),('K','12/12')],
'MiniMax Code':[('R','12/12'),('M','12/12'),('C','12/12'),('A','12/12')],
'Saanora':[('R','20 et 29/12, dans ses préférences')],
'Grok':[('F','20/12')],
'ChatGPT Codex':[('C','29/12')],
}
RIEN={'Meta AI':'Aucune fonction d’installation vue.','Clever AI':'Aucune fonction d’installation vue.','Canva':'L’IA a refusé l’activation le 12/12.','Stein AI':'Le 20/12, l’IA disait avoir une compétence KEO, sans preuve. Le 14/12, le fichier joint n’a pas été lu.'}
assert set(VU)<=set(VOIE) and set(RIEN)=={n for n in VU if not VU[n]}
