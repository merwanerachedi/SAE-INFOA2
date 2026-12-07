# Tournois du campus

API FastAPI pour organiser des tournois de jeux video en un contre un.
Prerequis : Docker Desktop (conteneurs Linux) et Docker Compose.
Les commandes suivantes se lancent depuis la racine du depot, avec PowerShell.

## Demarrer l'API et PostgreSQL

```powershell
Copy-Item .env.example .env
$env:API_PORT = '8001'
docker compose up --build -d
docker compose exec -T api alembic upgrade head
curl.exe --noproxy 127.0.0.1 -fsSi http://127.0.0.1:8001/health
```

Copier `.env.example` uniquement lors de la premiere installation. Si `.env`
existe deja, y ajouter `DATABASE_URL` d'apres l'exemple. Adapter l'URL aux
identifiants choisis ; encoder les caracteres reserves du nom et du mot de passe
dans l'URL. `db` est le nom du serveur dans le reseau Compose.
Ne pas versionner `.env`.

La route de sante repond HTTP 200 avec `{"status":"ok"}`.
Swagger UI : <http://127.0.0.1:8001/docs>. Le port par defaut est 8000 si
`API_PORT` n'est pas defini. Les donnees de developpement restent dans le volume
`donnees_postgres`.

Dans Swagger UI, ouvrir `POST /associations` et envoyer `{"nom":"Club du campus"}`.
Le statut est 201 et la reponse contient l'identifiant et le nom de l'association.
`GET /associations` affiche la liste. Un nom vide renvoie le statut 422.

Pour ajouter un jeu, envoyer `{"nom":"Tekken 8","genre":"Combat"}` a `POST /jeux`.
Le statut est 201. `GET /jeux` liste les jeux avec leur identifiant, leur nom et
leur genre. Un nom ou un genre vide renvoie le statut 422.

Dans `POST /tournois`, saisir les identifiants du jeu et de l'association crees.
L'exemple utilise l'identifiant 1 pour les deux ressources.

```json
{"nom":"Tournoi du campus","date_debut":"2027-01-15","capacite":8,"association_id":1,"jeu_id":1}
```

Le statut est 201. Utiliser l'identifiant renvoye dans `GET /tournois/{tournoi_id}`
pour relire le tournoi. Une capacite nulle renvoie 422. Un jeu ou une association
introuvable renvoie 404.

## Migrations

`DATABASE_URL` configure la connexion PostgreSQL synchrone avec psycopg.
`app/database.py` fournit `Base` et la dependance FastAPI `obtenir_session` :
une session par requete, fermee en sortie. Chaque operation metier sera
responsable de sa transaction et de son commit.

```powershell
docker compose exec -T api alembic heads
docker compose exec -T api alembic current
docker compose exec -T api alembic upgrade head
```

La revision initiale `0001` initialise seulement le suivi Alembic. Les tables
metier et leurs migrations seront ajoutees avec les fonctionnalites.
Importer les futurs modeles dans `app/models/__init__.py` pour que
`Base.metadata` les expose a Alembic.

## Tester sur une base isolee

```powershell
docker compose --profile test run --build --rm tests
```

Cette commande construit l'image de test, demarre `db_test`, attend sa
disponibilite, migre `tournois_test`, puis lance pytest. Resultat attendu :
tous les tests reussissent. Aucune installation Python sur le poste n'est necessaire.
Le serveur de test est distinct de `db`, sans port publie, avec ses propres
identifiants et un stockage temporaire en memoire.

La fixture `session` ouvre une transaction par test et l'annule en sortie.
Les appels `session.commit()` restent dans des points de sauvegarde : ils ne
conservent pas de donnees entre tests. La fixture `client` remplace la dependance
de session pour les futurs tests HTTP. `TEST_DATABASE_URL` doit designer une
base PostgreSQL dont le nom finit par `_test`, differente de la base de
`DATABASE_URL` ; sinon les tests de base echouent avant toute migration.
Les tests de transaction creent puis ecrivent une table sonde, appellent
`commit()` et verifient l'isolation sur deux executions.

Pour supprimer uniquement le conteneur de la base de test et ses donnees :

```powershell
docker compose --profile test stop db_test
docker compose --profile test rm -f db_test
```

Pour arreter la pile sans supprimer le volume de developpement :

```powershell
docker compose --profile test down
```

## Tests automatiques sur GitHub

Le workflow [Tests](https://github.com/merwanerachedi/SAE-INFOA2/actions/workflows/tests.yml)
s'execute sur chaque pull request et chaque push vers `main`.
Il construit les images API et tests, attend PostgreSQL, migre `tournois_test`
avec Alembic, puis lance les tests existants avec pytest, sans seuil de couverture.
Les parametres viennent de `.env.example` ; aucun secret GitHub n'est necessaire.
Seule la base de test est demarree, dans un projet Compose `sae2-ci` separe.
Les conteneurs sont supprimes en fin de run, meme en cas d'echec.

Dans l'onglet Actions, ouvrir le run correspondant au commit a verifier :
le job `tests` doit etre vert, avec la migration reussie et les tests passes.
