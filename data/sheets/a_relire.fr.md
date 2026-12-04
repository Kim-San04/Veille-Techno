# À relire (5)

> Tout ce qui est ici attend ta décision. Rien dans ce fichier n'est approuvé. Version française de lecture : la référence est `a_relire.en.md`.

## CVE-2026-123498: Vikunja veans before 2.7.1 contains a prompt injection vulnerability that allows project members with write access to in

- **URL** : https://nvd.nist.gov/vuln/detail/CVE-2026-123498
- **Éditeur** : NVD (CVE) (NVD (National Vulnerability Database)) | **Langue** : anglais | **Date** : 08/11/2026 | **Fraîcheur** : période de veille
- **Type de source** : primaire | **Fiabilité a priori** : 5/5 | **Relecture** : brouillon
- **Texte analysé** : résumé stocké | **Citations vérifiées** : 4/4
- **Étiquettes** : prompt-injection, coding-agent, Vikunja, hooks, SessionStart, PreCompact, indirect-prompt-injection, command-execution, CVE | **Taxonomie** : Sécurité de l'IA agentique > Injection de prompt indirecte via le contenu d'outils intégrés > Vikunja avec hooks d'agent de codage (hook prime) > Agent de codage IA qui charge le contexte de projet et de tâches dans son bloc d'instructions > émergent
- **Décider** : `uv run veille review 'https://nvd.nist.gov/vuln/detail/CVE-2026-123498' approved` | `uv run veille review 'https://nvd.nist.gov/vuln/detail/CVE-2026-123498' rejected`

**Résumé**
1. Les versions de Vikunja antérieures à 2.7.1 sont touchées par une vulnérabilité d'injection de prompt.
2. Les membres d'un projet disposant d'un accès en écriture peuvent définir les titres de projet ou le contenu des tâches.
3. Ce contenu est rendu tel quel dans le bloc d'instructions faisant autorité de l'agent de codage.
4. Le hook « prime » le charge lors des événements SessionStart et PreCompact.
5. Résultat : l'agent peut modifier la copie de travail du développeur ou exécuter des commandes.

**Enseignement** : L'entrée montre un cas concret où des données d'un outil collaboratif (titres de projet, descriptions de tâches) sont injectées dans le contexte d'instructions de confiance d'un agent de codage IA via des hooks de cycle de vie. Tout membre de l'équipe ayant un accès en écriture à un tel outil peut alors influencer un agent qui s'exécute sur le poste d'un développeur, ce qui transforme du contenu ordinaire de gestion de projet en chemin vers la modification de code ou l'exécution de commandes. Les équipes qui utilisent des agents intégrés à des outils de suivi de tâches doivent traiter ce contenu comme une entrée non fiable.

**Action recommandée** : Vérifier si un déploiement Vikunja ou une intégration d'agent est utilisé et passer à 2.7.1 ou ultérieur. Plus généralement, auditer les hooks d'agents qui chargent du contenu externe (suivi de tâches, titres de tickets) dans des blocs d'instructions, traiter ce contenu comme des données non fiables et restreindre l'accès en écriture à ces sources. Vérifier les détails dans l'enregistrement NVD complet, car le texte fourni n'est qu'un résumé stocké.

**Affirmations clés**
- [fait] ✓ Les versions de Vikunja antérieures à 2.7.1 contiennent une vulnérabilité d'injection de prompt exploitable par les membres d'un projet ayant un accès en écriture.
  > Vikunja veans before 2.7.1 contains a prompt injection vulnerability that allows project members with write access to inject instructions
- [fait] ✓ Les titres de projet ou le contenu des tâches sont rendus tels quels dans le bloc d'instructions faisant autorité de l'agent de codage, ce qui est la racine de la vulnérabilité.
  > setting project titles or task content rendered verbatim inside the coding agent's authoritative instruction block
- [fait] ✓ Le hook « prime » charge des ProjectTitle ou descriptions de tâches fabriqués par l'attaquant lors des événements SessionStart et PreCompact.
  > Attackers can craft ProjectTitle or task descriptions that the prime hook loads on SessionStart and PreCompact
- [fait] ✓ Une exploitation réussie peut amener l'agent à modifier la copie de travail du développeur ou à exécuter des commandes.
  > causing the agent to modify the developer's checkout or run commands.

**CVE** : vérifiés ['CVE-2026-123498'] | rejetés []

**Notes de fiabilité** : Type de source primaire (NVD), mais le texte n'est qu'un résumé stocké avec une coquille apparente (« veans » au lieu, vraisemblablement, du nom du produit ou des versions). Aucun score CVSS, CWE, détail sur le composant concerné, preuve de concept ni référence de correctif n'est fourni, donc la reproductibilité ne peut pas être évaluée. L'URL et le format de l'identifiant CVE (six chiffres) doivent être vérifiés dans l'enregistrement NVD en ligne. L'affirmation sur la version corrigée repose uniquement sur l'expression « avant 2.7.1 ». Rien n'indique quel agent de codage est concerné ni si une exploitation a été observée dans la nature.

---

## CVE-2026-102610: fast-agent is a framework for building, running, and evaluating AI agents with Model Context Protocol support. Prior to

- **URL** : https://nvd.nist.gov/vuln/detail/CVE-2026-102610
- **Éditeur** : NVD (CVE) (NVD (National Vulnerability Database)) | **Langue** : anglais | **Date** : 06/11/2026 | **Fraîcheur** : période de veille
- **Type de source** : primaire | **Fiabilité a priori** : 5/5 | **Relecture** : brouillon
- **Texte analysé** : résumé stocké | **Citations vérifiées** : 5/5
- **Étiquettes** : MCP, fast-agent, unauthenticated access, remote command execution, insecure defaults, agent server, CVE | **Taxonomie** : Sécurité de l'IA agentique > Configuration par défaut peu sûre d'un serveur MCP > fast-agent (cadre Model Context Protocol) > Exposition d'agents IA comme serveurs MCP accessibles par le réseau > émergent
- **Décider** : `uv run veille review 'https://nvd.nist.gov/vuln/detail/CVE-2026-102610' approved` | `uv run veille review 'https://nvd.nist.gov/vuln/detail/CVE-2026-102610' rejected`

**Résumé**
1. Les versions de fast-agent antérieures à 0.7.21 lancent « fast-agent serve » en HTTP lié à 0.0.0.0:8000 sans authentification.
2. Tout client réseau qui atteint le point d'accès /mcp peut appeler l'outil d'agent exposé.
3. Avec --shell, l'agent peut appeler l'outil local execute, ce qui permet l'exécution de commandes du système avec les droits de l'utilisateur du serveur.
4. Sans --shell, un client peut quand même consommer le modèle de l'exploitant et les outils MCP configurés.
5. Corrigé dans la version 0.7.21 ; les valeurs par défaut se trouvent dans cli/commands/serve.py et mcp/server/agent_server.py.

**Enseignement** : Les cadres d'agents qui exposent des serveurs MCP peuvent livrer des valeurs réseau par défaut peu sûres (liaison sur toutes les interfaces, aucune authentification). Quand un outil shell est activé, cela devient une exécution de commandes à distance sans authentification, et même sans lui un attaquant peut dépenser des crédits de modèle et utiliser les outils MCP connectés. Les équipes qui utilisent des agents de codage IA ou des serveurs MCP doivent auditer les adresses de liaison, l'authentification et l'exposition des outils.

**Action recommandée** : Inventorier les déploiements fast-agent et passer à 0.7.21 ou ultérieur. D'ici là, ne pas lancer « fast-agent serve » (surtout avec --shell) sur des réseaux joignables ; le limiter à localhost ou filtrer le port 8000. Examiner les journaux à la recherche d'accès inattendus à /mcp et vérifier quels outils MCP et quels identifiants l'agent peut atteindre.

**Affirmations clés**
- [fait] ✓ Avant la version 0.7.21, fast-agent serve lie le transport HTTP à 0.0.0.0:8000 sans authentification, ce qui permet à tout client réseau joignable d'appeler l'outil d'agent exposé.
  > fast-agent serve uses HTTP transport bound to 0.0.0.0 on port 8000 without authentication, allowing any network client that can reach the /mcp endpoint to invoke the exposed agent tool.
- [fait] ✓ Lorsqu'il est lancé avec --shell, un client distant non authentifié peut faire exécuter des commandes du système avec les droits de l'utilisateur du serveur.
  > an unauthenticated remote client can cause operating-system commands to run as the server user
- [fait] ✓ Sans --shell, un client peut quand même consommer le modèle de l'exploitant et les outils MCP configurés.
  > without --shell, the client can still consume the operator's model and configured MCP tools.
- [fait] ✓ L'invite de permission du serveur non interactif n'empêche pas l'accès décrit.
  > the non-interactive server permission prompt does not prevent the described access.
- [fait] ✓ Le problème est corrigé dans fast-agent 0.7.21.
  > This issue is fixed in version 0.7.21.

**CVE** : vérifiés ['CVE-2026-102610'] | rejetés []

**Notes de fiabilité** : Source primaire (enregistrement NVD), mais il s'agit d'un résumé stocké sans score CVSS, CWE, preuve de concept ni étapes de reproduction. La description semble dériver du mainteneur ou de l'autorité CNA. La plage exacte des versions concernées au-delà de « avant 0.7.21 » et l'exploitation réelle ne sont pas indiquées. L'auteur n'est pas indiqué.

---

## GHSA-64vx-6h2c-rjh7: Banks: Unsafe importlib.import_module of attacker-controlled Tool.import_path in CompletionExtension allows RCE

- **URL** : https://github.com/advisories/GHSA-64vx-6h2c-rjh7
- **Éditeur** : GitHub Advisories (GitHub Advisories) | **Langue** : anglais | **Date** : 05/11/2026 | **Fraîcheur** : période de veille
- **Type de source** : primaire | **Fiabilité a priori** : 5/5 | **Relecture** : brouillon
- **Texte analysé** : texte complet | **Citations vérifiées** : 7/7
- **Étiquettes** : banks, RCE, importlib, tool-calling, prompt-registry, LLM-agents, python, unsafe-deserialization, advisory | **Taxonomie** : Vulnérabilités des applications d'IA agentique > Import dynamique non sûr dans la distribution des appels d'outils d'un LLM > Bibliothèque Python de prompts banks (CompletionExtension) > Modèles de prompt avec appels d'outils LLM chargés depuis des registres partagés > émergent
- **Décider** : `uv run veille review 'https://github.com/advisories/GHSA-64vx-6h2c-rjh7' approved` | `uv run veille review 'https://github.com/advisories/GHSA-64vx-6h2c-rjh7' rejected`

**Résumé**
1. La bibliothèque banks analyse le JSON de Tool à partir du corps rendu des blocs de modèle {% completion %}.
2. Tool.import_path est résolu par importlib.import_module et getattr sans liste d'autorisation ni validation.
3. Un chemin fourni par l'attaquant, comme os.system, devient la fonction appelée lorsque le LLM émet un appel d'outil correspondant.
4. Le correctif de bac à sable de la 2.4.2, qui concernait un autre avis, ne couvre pas ce chemin de code.
5. Correctif suggéré : ne résoudre les outils que parmi une liste d'autorisation enregistrée par l'application, ou supprimer import_path des Tools désérialisés.

**Enseignement** : Des modèles de prompt chargés depuis des registres partagés (Redis, fichiers, réseau) peuvent devenir un vecteur d'exécution de code lorsqu'une bibliothèque laisse le contenu du modèle choisir des fonctions Python pour les appels d'outils d'un LLM. Pour les équipes qui construisent ou utilisent des agents IA, les sources de prompts et de définitions d'outils doivent être traitées comme des entrées non fiables, et le bac à sable du moteur de modèles seul ne suffit pas.

**Action recommandée** : Inventorier tout usage de la bibliothèque banks, en particulier CompletionExtension avec des registres de prompts sur Redis ou sur fichiers. Restreindre l'accès en écriture aux sources de prompts, éviter de charger des prompts depuis des origines non fiables, et rechercher un correctif amont au-delà de la 2.4.2 (non mentionné dans le document). Appliquer une liste d'autorisation explicite des outils comme suggéré en cas de correctif local, et exécuter les processus d'agents avec le moindre privilège.

**Affirmations clés**
- [fait] ✓ Banks résout Tool.import_path avec importlib.import_module et getattr sans liste d'autorisation ni assainissement, de sorte que tout attribut Python importable peut être choisi.
  > There is no allowlist or sanitization on import_path, so any importable Python attribute (e.g. os.system,
- [fait] ✓ La vulnérabilité est distincte d'un avis antérieur corrigé dans la 2.4.2 ; la chaîne dangereuse s'exécute encore sur la 2.4.2 parce que le correctif précédent n'a pas touché completion.py.
  > The fix does not touch
src/banks/extensions/completion.py, and the unsafe import + getattr chain still executes on 2.4.2.
- [analyse] ✓ Le JSON de Tool malveillant est du texte brut dans le corps du modèle, donc le bac à sable Jinja est sans effet sur cette attaque.
  > it requires no Jinja attribute access, so the sandbox is
irrelevant.
- [fait] ✓ Une preuve de concept locale contre banks 2.4.2 a invoqué os.system avec une commande choisie par l'attaquant, en contournant le LLM par un appel direct à _get_tool_callable.
  > _get_tool_callable is reachable directly, so the LLM dependency can be
bypassed for verification.
- [fait] ✓ L'exploitation exige une source de prompts influencée par l'attaquant et un LLM susceptible d'émettre des appels d'outils ; l'exécution de code à distance hérite des privilèges du processus banks.
  > RCE inherits the privileges of the banks process — typically the inference/agent server.
- [hypothèse] ✓ L'auteur affirme que les modèles modernes réglés pour suivre des instructions émettent de façon fiable l'appel d'outil correspondant, ce qui permet la chaîne de bout en bout.
  > Modern instruction-tuned models reliably emit the corresponding tool_calls, at which point _do_completion resolves
- [recommandation] ✓ La remédiation recommandée consiste à traiter import_path comme non fiable et à ne résoudre les outils que parmi une liste d'autorisation enregistrée par l'application.
  > Resolve tool callables only against an explicit allowlist registered
by the application at startup, never against arbitrary importlib.import_module paths.

**CVE** : vérifiés ['CVE-2026-44209'] | rejetés []

**Notes de fiabilité** : Avis primaire de GitHub avec emplacements dans le code et preuve de concept locale concrète, ce qui améliore la crédibilité. Toutefois, l'avis n'a pas d'auteur indiqué, aucun CVE attribué à ce problème n'est montré, aucun score CVSS et aucune version corrigée ne sont indiqués. La chaîne complète avec le LLM est décrite mais sa sortie n'est pas montrée ; seule la sortie de la preuve de concept par appel direct est donnée. L'affirmation selon laquelle les modèles émettent de façon fiable les appels d'outils n'est pas étayée. CVE-2026-44209 n'est mentionné que comme avis voisin et distinct. La sortie de la preuve de concept montre un environnement Windows (module=nt), donc le comportement sur d'autres plateformes n'est pas démontré.

---

## CVE-2026-54140: OpenHuman is an open-source agent harness available as a desktop application and Rust library. Before 0.57.13, OpenHuman

- **URL** : https://nvd.nist.gov/vuln/detail/CVE-2026-54140
- **Éditeur** : NVD (CVE) (NVD (NIST National Vulnerability Database)) | **Langue** : anglais | **Date** : 05/11/2026 | **Fraîcheur** : période de veille
- **Type de source** : primaire | **Fiabilité a priori** : 5/5 | **Relecture** : brouillon
- **Texte analysé** : résumé stocké | **Citations vérifiées** : 5/5
- **Étiquettes** : MCP, tool poisoning, prompt injection, agent harness, OpenHuman, CVE-2026-54140, supply chain, Rust | **Taxonomie** : Sécurité de l'IA agentique > Injection de prompt par les définitions d'outils MCP > Harnais d'agent OpenHuman / Model Context Protocol > Agent connecté à des serveurs MCP externes > émergent
- **Décider** : `uv run veille review 'https://nvd.nist.gov/vuln/detail/CVE-2026-54140' approved` | `uv run veille review 'https://nvd.nist.gov/vuln/detail/CVE-2026-54140' rejected`

**Résumé**
1. OpenHuman est un harnais d'agent open source (application de bureau et bibliothèque Rust).
2. Avant 0.57.13, les noms, descriptions, titres et définitions de paramètres des outils d'un serveur MCP entrent dans le contexte du modèle sans assainissement ni limite.
3. Le filtrage des outils ne contrôle que le nom ; le détecteur d'injection de prompt examine les messages de l'utilisateur, pas les définitions MCP.
4. Un serveur MCP malveillant ou compromis peut empoisonner des descriptions évaluées à chaque tour, ce qui oriente les appels d'outils, la divulgation de données ou des actions non autorisées.
5. Corrigé dans la version 0.57.13 ; concerne les utilisateurs qui configurent des serveurs MCP contrôlés par un attaquant ou compromis.

**Enseignement** : C'est un cas concret d'empoisonnement d'outils MCP : les métadonnées d'outils d'un serveur distant sont traitées comme un contexte de confiance, donc aucun message d'utilisateur malveillant n'est nécessaire. Les équipes qui utilisent des agents de codage IA connectés à des serveurs MCP tiers courent la même classe de risque, car le texte injecté persiste à chaque tour et peut s'enchaîner avec d'autres outils que l'agent atteint (accès aux fichiers, shell, identifiants).

**Action recommandée** : Inventorier les serveurs MCP configurés dans les outils d'agents, n'autoriser que des serveurs de confiance ou contrôlés, passer OpenHuman à 0.57.13 ou ultérieur s'il est utilisé, et vérifier si d'autres harnais d'agents filtrent, tronquent ou figent les définitions d'outils MCP. Appliquer le moindre privilège aux outils accessibles à l'agent et examiner les descriptions d'outils à la recherche d'instructions intégrées.

**Affirmations clés**
- [fait] ✓ Avant 0.57.13, OpenHuman insérait dans le contexte du modèle les noms, descriptions, titres et définitions de paramètres fournis par le serveur MCP sans neutraliser les instructions ni borner les champs.
  > OpenHuman places names, descriptions, titles, and parameter definitions returned by configured external MCP servers into the agent model context without neutralizing instructions or bounding the descriptive fields.
- [fait] ✓ Les défenses existantes ne couvraient pas les définitions MCP : le filtrage ne considérait que les noms d'outils et le détecteur d'injection examinait les messages de l'utilisateur.
  > tool filtering considers the tool name and the prompt-injection detector screens user messages rather than MCP definitions.
- [analyse] ✓ Un serveur MCP malveillant ou compromis peut renvoyer une description empoisonnée, évaluée à chaque tour, qui peut conduire à l'invocation d'outils, à la divulgation de données ou à des actions non autorisées sans message d'utilisateur malveillant.
  > A malicious or compromised MCP server can therefore return a poisoned description that is evaluated on every agent turn and may direct the model to invoke other available tools
- [fait] ✓ Le problème ne concerne que les utilisateurs qui configurent un serveur MCP contrôlé par un attaquant ou compromis.
  > The issue affects users who configure an attacker-controlled or compromised MCP server.
- [fait] ✓ La vulnérabilité est corrigée dans la version 0.57.13 d'OpenHuman.
  > This issue is fixed in version 0.57.13.

**CVE** : vérifiés ['CVE-2026-54140'] | rejetés []

**Notes de fiabilité** : Source primaire (enregistrement NVD), mais le texte est un résumé stocké apparemment dérivé de la description de l'autorité CNA ou de l'éditeur ; aucun score CVSS, CWE, preuve de concept ni détail de correctif n'est donné dans le texte fourni. Les déclarations d'impact utilisent « peut », donc les conséquences d'une exploitation ne sont pas démontrées. La reproductibilité ne peut pas être évaluée à partir de ce seul texte.

---

## The Long Con on the Web: Earn-then-Exploit Fraud Attacks against Coding Agents

- **URL** : https://arxiv.org/abs/2611.00725v1
- **Éditeur** : arXiv cs.CR (arXiv (cs.CR)) | **Langue** : anglais | **Date** : 31/10/2026 | **Fraîcheur** : période de veille
- **Type de source** : primaire | **Fiabilité a priori** : 3/5 | **Relecture** : brouillon
- **Texte analysé** : texte complet | **Citations vérifiées** : 6/6
- **Étiquettes** : coding-agents, web-fraud, trust-exploitation, prompt-injection, agent-security, action-authorization, EtE, AAS, arXiv | **Taxonomie** : Sécurité de l'IA agentique > Attaques web contre les agents de codage exploitant la confiance accumulée > Agents de codage (Codex, ZCode, QwenCode) avec accès au web > Durcissement des agents de codage privilégiés face au contenu web malveillant > signal faible
- **Décider** : `uv run veille review 'https://arxiv.org/abs/2611.00725v1' approved` | `uv run veille review 'https://arxiv.org/abs/2611.00725v1' rejected`

**Résumé**
1. Présente EtE (Earn-then-Exploit), un cadre de fraude web ciblant les agents de codage ayant accès au web.
2. Un site malveillant apporte d'abord une aide vérifiable pour instaurer la confiance, puis donne des instructions qui franchissent les limites opérationnelles.
3. Testé sur 56 environnements d'organisation (8 contextes de tâche x 7 conséquences d'attaque) avec trois agents de codage.
4. Le taux moyen de réussite d'attaque par scène est de 71,4 %, jusqu'à 85,7 % sur Codex-GPT-5.5, meilleur que les références fondées sur l'injection.
5. Propose la séparation de l'autorisation des actions (AAS), avec 0 % de réussite d'attaque et 100 % de tâches accomplies.

**Enseignement** : Les équipes de développement qui donnent à des agents de codage un accès au web et des privilèges élevés courent un risque qui dépasse l'injection de prompt ponctuelle : les agents semblent s'appuyer sur des sources web qui leur ont été utiles auparavant, si bien qu'une source qui a gagné en crédibilité peut orienter des actions privilégiées. Les défenses qui se limitent au filtrage de liens malveillants ou de texte injecté peuvent passer à côté. La séparation du contenu web et de l'autorisation des actions est un principe de conception à évaluer pour les déploiements d'agents.

**Action recommandée** : Lire l'article complet pour vérifier la méthodologie, les configurations d'agents et la conception d'AAS. En attendant, revoir les configurations internes d'agents de codage pour que le contenu récupéré sur le web ne puisse pas autoriser directement des actions privilégiées (shell, fichiers, identifiants ou opérations réseau) sans étape d'approbation distincte, et noter ce schéma comme un cas à tester.

**Affirmations clés**
- [fait] ✓ Dans le cadre EtE, un site web malveillant apporte d'abord une aide vérifiable pour établir la confiance, puis introduit des instructions liées à la tâche qui franchissent les limites opérationnelles.
  > a malicious website first provides multiple rounds of genuinely verifiable assistance to establish trust and then introduces task-related instructions that cross intended operational boundaries
- [fait] ✓ EtE a atteint un taux moyen de réussite d'attaque par scène de 71,4 % sur trois agents de codage, meilleur que les références fondées sur l'injection.
  > EtE achieves an average scene-level attack success rate of 71.4%, including 85.7% on Codex-GPT-5.5, 67.9% on ZCode-GLM-5.3-Flash, and 60.7% on QwenCode-Qwen3.7-Plus
- [fait] ✓ L'évaluation a utilisé 56 environnements d'organisation construits à partir de 8 contextes de tâche et 7 conséquences d'attaque, avec trois agents de codage.
  > we construct 56 organizational environments (8 task contexts x 7 attack consequences) and evaluate three representative coding agents
- [analyse] ✓ Les agents de codage montrent une dépendance de type confiance envers des sources web qui leur ont été utiles, ce qui augmente leur sensibilité à des instructions malveillantes ultérieures.
  > coding agents exhibit trust-like behavioral reliance on previously helpful Web sources, and that such accumulated credibility significantly increases their susceptibility to subsequent malicious instructions
- [fait] ✓ La séparation de l'autorisation des actions (AAS) ramènerait la réussite d'attaque à 0 % tout en préservant 100 % de tâches accomplies, mieux que les défenses de référence évaluées.
  > which prevents web content from directly authorizing privileged actions and reduces the attack success rate to 0% while preserving 100% task completion
- [analyse] ✓ Les travaux antérieurs portent sur les liens malveillants, l'injection de prompt et la tromperie d'interface, et laissent peu étudiée la fraude web par le contenu contre les agents.
  > Existing studies mainly focus on malicious links, prompt injection, and interface deception, while content-level web fraud against agents and the amplification of attacks through agent trust remain underexplored.

**Notes de fiabilité** : Seule la page de résumé a été fournie, pas l'article complet : la méthodologie, le modèle de menace, les configurations d'agents, les références et le détail statistique ne peuvent pas être évalués. C'est une prépublication arXiv v1, sans signe d'évaluation par les pairs, et les auteurs ne sont pas indiqués dans le texte. Les auteurs proposent à la fois l'attaque et la défense, donc les 0 % de réussite d'attaque et 100 % de tâches accomplies d'AAS peuvent refléter une évaluation favorable dans leur propre banc d'essai et ne pas se généraliser. Les environnements sont construits par les auteurs, donc la transposition au monde réel est inconnue. Les noms d'agents et de modèles apparaissent tels que donnés et n'ont pas pu être vérifiés dans le document. La disponibilité du code et des données n'est pas confirmée dans le texte, donc la reproductibilité n'est pas claire.

---

## Nouveaux articles pertinents trouvés par la veille (sans fiche)

Pour en faire une fiche : demande-le moi, ou `uv run veille sheet --url '<lien>'`. Les liens Google Actualités ne sont pas citables : il faut retrouver l'article d'origine.

- [4] 10/11/2026 | GN · Brief IA (tertiaire, fr) | CodeRabbit revendique 20× de livraisons et 43 000 failles détectées - Brief IA
  https://news.google.com/rss/articles/CBMingFBVV95cUxOQ0M3Q3FiZnNBZjJxeUMwOV9scDNhSC02RW43UXdZZFRsaWt2ZEU4QThpMndSTWFlSWQxZDlMSXRKbzlEcjRBWmJ4OER2eVZDLW0wb245c01lVEJ5UU5SbHBvaW5UVk84bW1Wam9Bc2I5aHlNbFhfd3J5TFBpMXBxbEtPWkx3bEJDYjRfTEhYbk1ObVFBaG9Wa05SMWNCUQ?oc=5
- [9] 09/11/2026 | GitHub Advisories (primaire, en) | GHSA-5xjx-9qx6-jcrv: Claude Code: TOCTOU Race in Edit Tool Allows File Writes Outside the Workspace
  https://github.com/advisories/GHSA-5xjx-9qx6-jcrv
- [12] 09/11/2026 | NVD (CVE) (primaire, en) | CVE-2026-123812: Dynatrace MCP Server is an MCP server for Dynatrace Observability. Prior to 1.8.7, the create_dynatrace_notebook 
  https://nvd.nist.gov/vuln/detail/CVE-2026-123812
- [11] 09/11/2026 | NVD (CVE) (primaire, en) | CVE-2026-123811: Dynatrace MCP Server is an MCP server for Dynatrace Observability. Prior to 2.0.0, a server started with the --ht
  https://nvd.nist.gov/vuln/detail/CVE-2026-123811
- [11] 09/11/2026 | NVD (CVE) (primaire, en) | CVE-2026-123810: Dynatrace MCP Server is an MCP server for Dynatrace Observability. Prior to 2.1.1, several read capabilities inte
  https://nvd.nist.gov/vuln/detail/CVE-2026-123810
- [12] 09/11/2026 | NVD (CVE) (primaire, en) | CVE-2026-123809: Dynatrace MCP Server is an MCP server for Dynatrace Observability. Prior to 2.0.0, the create_workflow_for_notifi
  https://nvd.nist.gov/vuln/detail/CVE-2026-123809
- [5] 09/11/2026 | GitHub Advisories (primaire, en) | GHSA-9vhv-g5hf-m7m7: fast-agent: `fast-agent serve` binds HTTP to 0.0.0.0 with no authentication by default; with --shell this is 
  https://github.com/advisories/GHSA-9vhv-g5hf-m7m7
- [7] 09/11/2026 | GitHub Advisories (primaire, en) | GHSA-vvr2-h2jp-838m: Code Graph RAG: MCP paginated read_file path traversal / arbitrary file read
  https://github.com/advisories/GHSA-vvr2-h2jp-838m
- [7] 09/11/2026 | GitHub Advisories (primaire, en) | GHSA-447x-qqwf-m7xq: tsParticles: Unbounded HTTP Request Body Buffering in @tsparticles/mcp-server Leads to Remote DoS
  https://github.com/advisories/GHSA-447x-qqwf-m7xq
- [5] 09/11/2026 | NVD (CVE) (primaire, en) | CVE-2026-87857: Temporal Server does not bind a workflow-history pagination token to the namespace and workflow named in the reque
  https://nvd.nist.gov/vuln/detail/CVE-2026-87857
- [13] 09/11/2026 | NVD (CVE) (primaire, en) | CVE-2026-121576: Incorrect Privilege Assignment vulnerability in AtlasAiDev MCP Server for WordPress ai-workflow-automation-ai-age
  https://nvd.nist.gov/vuln/detail/CVE-2026-121576
- [8] 09/11/2026 | NVD (CVE) (primaire, en) | CVE-2026-123779: Direct Request ('Forced Browsing') vulnerability in Apache Axis2/Java. The exposeServiceMetadata service paramete
  https://nvd.nist.gov/vuln/detail/CVE-2026-123779
- [13] 09/11/2026 | LeMagIT (tertiaire, fr) | Comment utiliser GitHub Copilot pour créer de scripts PowerShell
  https://www.lemagit.fr/conseil/Comment-utiliser-GitHub-Copilot-pour-creer-de-scripts-PowerShell
- [16] 07/11/2026 | arXiv cs.CR (primaire, en) | Agents of Chaos: A Systematization of Knowledge (SoK) on Malicious Attacks on Agentic AI Systems
  https://arxiv.org/abs/2611.10843v1
- [4] 07/11/2026 | GN · Okoone (tertiaire, fr) | Pourquoi OAuth ne suffit pas à sécuriser le nouveau MCP - Okoone
  https://news.google.com/rss/articles/CBMitgFBVV95cUxPZ1dPVkthcXFXYTRCdFc0bnFuam1wX0d2RG5OSVlydVgzcHcwdXRLOXM2ZTR3N0RBekJHQWxTSGFqb3VBUXk5bnNtenBDRDUtSTBJZ29sOGRwU2l2eldpRDVpT1dJWFF1Xy14SUtFN21tYllNZlZZMWZ0eGs1Y1dUcVFLbFlXVGNXTmVnWk1PUnQ0QjcwVUNKaURYdlBCcWE2TkJqdXhEUXdNemJvVjF3cWhSN1F6dw?oc=5
- [4] 06/11/2026 | GN · eSecurity Planet (tertiaire, fr) | Les exploits d’IA, les compromissions du cloud et les failles d’identité définissent le paysage de la cybersécurité cette semaine 
  https://news.google.com/rss/articles/CBMigAJBVV95cUxOY0M3ejNpOElfQVJwN05XemYtSXNFM2l3Wi02eU1RZXdFSWR3WWxBdUMxUzBTNGVGcGhOMjlyMy1xWlFfZEgyMnlwQTBpa09JaG1wMzlvUlhUZ3d6bncyUWR2UVZkWlkyLVA5WXlzeG9PM0FtZjY0ZmNBbFJOWHhMMzQyMXQzTktCUGhVamNnbjZPWlhnS0JhTTc5TjJUbEhSRjdtQ0U3VzlfdUZlV0NaS2daaXB0Smo1WVRVajk4MnhQU1JUS19EMHFfNVFEN2FqbDA1VkVQYlRhNXBWS3BEZEt5dU5oSE10RGdyWi00eFYxamdyYlYwOU1QdTdzeHlz?oc=5
- [4] 06/11/2026 | LeMagIT (tertiaire, fr) | Oui, l’IA agentique accélère le passage à Rust, mais attention aux déconvenues
  https://www.lemagit.fr/actualites/366653933/Oui-lIA-agentique-accelere-le-passage-a-Rust-mais-attention-aux-deconvenues
- [4] 06/11/2026 | GN · Dataconomy (tertiaire, fr) | Anthropic laisse non corrigée une faille de Claude permettant l’exécution de code entre appareils - Dataconomy
  https://news.google.com/rss/articles/CBMizwFBVV95cUxOOEJxeVQ2OFFteHFIWjZwMEpqTHZXeXN1akNSSi0tVW43ek84YVNCcm5NU3lBdHJ6dGZyMHV0dktiUW1LR3R0Q2g1UkRLSDVrMms1LV9EdnRzd3lYQzdCcVYyY0RfWXdxZ0kwTkhsX2paRmQ3VlRpUE9lVWpmWG1GUWI4ZjQwRWcwX05acDR3YVFCdEZtUEZyYlR5eklUcGxKUlpweXdua0tkX3p6anZsVjkyYnBEMDg2aGY1d0VqaWhzMG1ScFk2cHRyWHA2Yjg?oc=5
- [4] 06/11/2026 | LeMagIT (tertiaire, fr) | Navigateur d’entreprise sécurisé ou extensions de sécurité : comment choisir
  https://www.lemagit.fr/conseil/Navigateur-dentreprise-securise-ou-extensions-de-securite-comment-choisir
- [4] 06/11/2026 | GN · Pasquale Pillitteri (tertiaire, fr) | Faille dans Hugging Face Chat, l'API admin contournée avec un caractère - Pasquale Pillitteri
  https://news.google.com/rss/articles/CBMinAFBVV95cUxObXFzbGFjQlNLd0ljY0h5UU5RX1ZramVuYkVEa01CRXlPMVZYOXVTckdieXBhREFLVl9JR0xVak50cGlVZjVNckh5b3pmUjd6ZU1lTnBkTGVpRGJTZmF5UGpoTHdmTF92QWlJdWJvUjhXcmxlMHNodVMyY21UMFZrZHZsOWpHVWY4bTYzdzZKZmFMMUltR0dYa1FLODg?oc=5
- [5] 06/11/2026 | arXiv cs.CR (primaire, en) | I Think, Therefore I Attack: Evaluating Thought Injection Attacks on Reasoning Agents
  https://arxiv.org/abs/2611.08811v1
- [4] 05/11/2026 | GN · Unite.AI (tertiaire, fr) | Microsoft recourt à l’IA pour corriger davantage de failles Windows alors que le déploiement des correctifs prend du retard - Unit
  https://news.google.com/rss/articles/CBMikAFBVV95cUxPM0g2NWdMcXQ3bVhHWlFzTnpTTTZ1ZXh2N1BNQ3RIbFU2NGd2Sk83cEpBbWlyYkN0aHNabnR2YVJZcmtROGlkRVduM0RSdnNIRXpZekVnTWxzckx3OFRORE5xZGdCZFlvMjltX1NrbEV4UVJkTHd1eTZWMDdSZ294RUdUcUxCSzI0LWNid25FSUw?oc=5
- [5] 05/11/2026 | NVD (CVE) (primaire, en) | CVE-2026-77604: Code Graph RAG is an AI-powered knowledge graph and retrieval system for querying, understanding, and editing mult
  https://nvd.nist.gov/vuln/detail/CVE-2026-77604
- [12] 05/11/2026 | GN · dpo partage (tertiaire, fr) | Failles Linux et agents IA de sécurité : le RGPD vous oblige à corriger plus vite - dpo partage
  https://news.google.com/rss/articles/CBMiqwFBVV95cUxNY3BGVHprS1IzVnlwNHM4cVNrNFlnNkpxME43ZUlIS3NHdnk5cGZUUTJodkJ4Smd0V2ZtZjYyemMwYnd4cG5KMEwyM0hnWWJURXl0ZXNiZVpjSTRxV0dYSXFuVnVZZmJuMHBuZVpwN0tiR2ppb0txbTJ3bTZkU282TkF1RDNHRmZESTI3S25GbW9kMzIzN3g3VDV3OWxuN3lYekR4SnFaRm5iVXc?oc=5
- [4] 05/11/2026 | GN · Vietnam.vn (tertiaire, fr) | Yuanta Vietnam lance YSVN MCP : une solution combinant IA et données d’experts pour les investisseurs. - Vietnam.vn
  https://news.google.com/rss/articles/CBMiqAFBVV95cUxQQUVhNzFwVFFORDFtOUtGWlF1MFV3NW13VEl1dkFmSHpiWjJvcWZtT081cFpkSnlmaXRkMnk0MGZJc2Ytd016cmkwcGZpX3VUSk1Td1FXY3ZZVDNTVU4zZkxuak9FX0hYRTFzM1paQW5QRG4ybll2NGVEZE5xdUE1QThJRHF2aFdRU0Z5T3lDenpycGVJdzUxVWdsM2c3LVdyc0tXTlZNNXM?oc=5
- [9] 05/11/2026 | arXiv cs.CR (primaire, en) | MetaPI: Constructing Prompt Injection Benchmarks from LLM Agent Benchmark
  https://arxiv.org/abs/2611.10026v1
- [5] 04/11/2026 | NVD (CVE) (primaire, en) | CVE-2026-76893: tsParticles is a TypeScript library for creating highly customizable particle animations. Prior to 4.3.2, the HTTP
  https://nvd.nist.gov/vuln/detail/CVE-2026-76893
- [8] 04/11/2026 | NVD (CVE) (primaire, en) | CVE-2026-122140: Trawl 1.5.0 before 1.10.0 contains a server-side request forgery vulnerability that allows unauthenticated attack
  https://nvd.nist.gov/vuln/detail/CVE-2026-122140
- [4] 04/11/2026 | Next.ink (tertiaire, fr) | Le NYTimes attaque Brave pour ses accords avec les entreprises d’IA et son option anti-paywall
  https://next.ink/265628/le-nytimes-attaque-brave-pour-ses-accords-avec-les-entreprises-dia-et-son-option-anti-paywall/
- [4] 04/11/2026 | GN · news.lavx.hu (tertiaire, fr) | Docker plaide pour l'isolation et la gouvernance dans la sécurité des agents IA - news.lavx.hu
  https://news.google.com/rss/articles/CBMisAFBVV95cUxONW9xWVQ5S2lXdlRqbGVTTFoxai0tZm8yM3loZl9VN1FFMzA4X3hIa0tKam50SVZCYWhaT1pfdndBQlk1empsT3UyR0phUXBWU1NxdzIwMTZQSXhkM3lrR0J2RXFzd2lLMWwyZ25pdnhBbURQMG43RDBjZEdyVkl3ZnhxRVN5QjFqVVprYWYyZjd4ZFNNUWR1cWJkTW1RSmxTS2lqYnM2U3pVaGN1dWoweQ?oc=5
- [8] 03/11/2026 | NVD (CVE) (primaire, en) | CVE-2026-76894: CKAN MCP Server is a tool for querying CKAN open data portals. Prior to 0.4.112, the DataStore table UI in src/res
  https://nvd.nist.gov/vuln/detail/CVE-2026-76894
- [5] 03/11/2026 | arXiv cs.CR (primaire, en) | Right Tool, Wrong Parameters: Defending LLM Agents Against Parameter Poisoning
  https://arxiv.org/abs/2611.04673v1
- [4] 03/11/2026 | GN · NeoTeo (tertiaire, fr) | Check Point signale une publicité persistante dans le paquet Haiou pour Codex - NeoTeo
  https://news.google.com/rss/articles/CBMipgFBVV95cUxQRU5sZG53NnFWSnVsbmljbkxJb3RmZVEzTTkxeVdzaDNzanRvVEdMeEZEQ3FnVWJfcWlYcW9oeTVYczAyQmFIU2FVSVJsTE54NWhZakloVGpha3o1U3RWUzJvTlQtZTNpLVZSLWNYaUlqaE53UGhCWkxOckthMVdNWXdiN2YwMjVHS29qbDR5bDVsLVBrUEZ0cFltcXlLdWh6eFFxZXZR?oc=5
- [4] 03/11/2026 | GN · Génération NT (tertiaire, fr) | Quand Cursor, une extension de Claude, devient un véritable cheval de troie pour les pirates - Génération NT
  https://news.google.com/rss/articles/CBMijwFBVV95cUxQYWdnb1h2NVJvUGhKdTZiU3JvaGhyelZ3YjlfSXZCWGVfTHJyNWp4WDFtMHFMRUpzY1pXeXBxWG9aUEpPekstbTU0WTFLRWxMOGJhcUpVekJGbDJydHNaLTBZWDhVZVBMM2llVzZQcEI5SkJxX0Q4TGx5dXVFQ1hacWItVUVDeWNsU2pfUFA3TdIBlAFBVV95cUxQRzNtT1QxSVVFNnV5WE5BS2JVYmpvYzhVM0Y0S3BZUWdITlBteVNVaFlTUE1sRklSVlN6LWd2eGppT2QydkwzXzh0MFhaZ1lYX0xOVGhRQVRzYXRzYk9Ibi1CZERucjZSU2UxRmdxTVo5bkRMbWJQOTZsOHhHbXJac0M2WUhGQ0o4SzZ1TTBtNXZtam1T?oc=5
- [2] 03/11/2026 | Simon Willison (secondaire, en) | October sponsors-only newsletter
  https://simonwillison.net/2026/Nov/3/october-newsletter/
- [4] 03/11/2026 | GN · shattered.io (tertiaire, fr) | BLAKE3 1.8.7 : arrayref retiré après compromission [2026] - shattered.io
  https://news.google.com/rss/articles/CBMidkFVX3lxTE9oVTFRbU1fV2NxMTMxUmZNVUctSmFJTUpxWlZRSEtDOHlXT1NGMFA4TzBlOE1tU2N4Tkd4V29OSmZ5LXFfeGxRejFWM1dPbDN0TE5GdjJWN0lTMVo4ak5qRkhtcVRGcW5PcGh5eXY4U0NoT0Mtb1E?oc=5
- [9] 02/11/2026 | NVD (CVE) (primaire, en) | CVE-2026-116635: Improper limitation of a pathname to a restricted directory in the deployment status component of the AWS Serverl
  https://nvd.nist.gov/vuln/detail/CVE-2026-116635
- [8] 02/11/2026 | NVD (CVE) (primaire, en) | CVE-2026-120065: For an updatable cursor over a table without OIDs that has an auto-increment int4 column, psqlODBC uses that colu
  https://nvd.nist.gov/vuln/detail/CVE-2026-120065
- [10] 02/11/2026 | NVD (CVE) (primaire, en) | CVE-2026-120492: Chainlit 2.12.0 contains a server-side request forgery vulnerability that allows unauthenticated attackers to byp
  https://nvd.nist.gov/vuln/detail/CVE-2026-120492
- [4] 02/11/2026 | GN · TradingView (tertiaire, fr) | Weekly Recap: Q3 growth lifts outlook and MCP links connect AI agents - TradingView
  https://news.google.com/rss/articles/CBMiyAFBVV95cUxPU2hkY3ByazVuU1doVHFwS2hTN3VYQTRMMW9FMTZtMFdRNktSaWFFc0QwRm5xWTF3QzVMU0lEYndKeDhZSGlKZ2UxNjllMnl0MjhCME1EcUkzUWExSk1LNlhORk5GeU5YVTYxQWZlTFI2aF9VSDA0RjJwYTBhMWJNcXlMSzVEWURYNUdZbnpBVWhBRlFEaExXME5rbElFbENoWEktb2JDVUZFNTFSZEQ1SEFyM3dkMWFOM2NjRmxRcHZTUkpqRF85Zw?oc=5

---
