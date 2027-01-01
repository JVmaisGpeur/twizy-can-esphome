**Français** | [English](README.en.md)

# Boîtier connecté pour Renault Twizy

Un petit boîtier à fabriquer, branché sur la prise diagnostic du Twizy. Il lit l'état de la voiture et l'envoie à Home Assistant : niveau de batterie, tension des 14 cellules, températures, santé annoncée par la voiture, autonomie, alertes. Il a aussi sa propre page web, utilisable loin de la maison.

Projet personnel, sans lien avec Renault.

<p align="center"><img src="images/page.png" alt="Page du boîtier : charge en cours, arrêt automatique, relevé de charge batterie 12 V, et détail des 14 cellules" width="700"></p>

*La page du boîtier. Valeurs de la batterie relevées sur ma voiture, les autres sont des exemples.*

> ## 🛑 Responsabilité
> **J'ai fabriqué ce boîtier pour mon propre véhicule, un Twizy 80 de 2018, et il fonctionne pour moi. Je suis propriétaire de la voiture et de sa batterie.** Cela ne veut pas dire qu'il fonctionnera sur le vôtre. Je partage mon travail tel quel, gratuitement, pour ceux que cela intéresse. Ce n'est ni un produit, ni un service, ni un conseil de professionnel.
>
> **Si vous le fabriquez, l'installez ou le modifiez, vous le faites sous votre seule responsabilité.** Je ne suis pas responsable de ce que vous en faites, ni des conséquences, par exemple :
> - panne, défaut ou voyant allumé, voiture immobilisée, frais de dépannage ou de réparation ;
> - dégât sur la voiture, la batterie, le chargeur, la prise, l'installation électrique ou tout autre bien ;
> - accident, blessure, court-circuit ou incendie ;
> - perte de garantie, refus d'assurance ou problème au contrôle technique ;
> - erreur dans ce guide ou dans le programme, valeur fausse, charge qui ne s'arrête pas.
>
> Je ne promets ni que cela fonctionnera chez vous, ni aide, ni mise à jour. **Si vous n'acceptez pas ces conditions, n'utilisez pas ce projet.**

> ## ⚠️ À lire avant de commencer
> - **Essayé sur une seule voiture : un Twizy 80 de 2018.** Rien ne garantit qu'il fonctionne sur un Twizy 45, une autre année ou une autre batterie.
> - **Par défaut, le boîtier écoute seulement.** Il n'envoie rien à la voiture.
> - **L'envoi d'ordres est facultatif et à vos risques.** Il peut ne pas fonctionner, provoquer un défaut, interrompre une charge ou immobiliser la voiture.
> - Vous intervenez sur le réseau électronique d'un véhicule : renseignez-vous avant auprès de votre garantie et de votre assurance.
> - **Batterie en location ?** Elle ne vous appartient pas. Lisez votre contrat et demandez l'accord du loueur avant de brancher ce boîtier, et surtout avant d'activer l'envoi d'ordres.
> - Si vous n'êtes pas à l'aise avec la soudure et le 12 V, faites-vous aider.

## Aperçus

### Sur le téléphone, avec ou sans Home Assistant
La page du boîtier suit la voiture en direct et passe seule en mode sombre, comme le téléphone.

<p align="center"><img src="images/etats.png" alt="Quatre aperçus de la page : sur la route, charge limitée à 900 W, charge arrêtée à 80 % par la voiture, alerte de la voiture en mode sombre"></p>

### Dans Home Assistant
Le boîtier y ajoute 70 capteurs, réglages et boutons, à utiliser dans vos tableaux de bord et vos automatisations. Avec l'intégration [Suivi de recharge VE](https://github.com/JVmaisGpeur/ha-ev-charge-tracker), facultative, et une prise connectée, vous voyez aussi d'où vient l'énergie et ce que coûte chaque charge.

<p align="center"><img src="images/recharge.png" alt="Carte Suivi de recharge VE avec les valeurs du boîtier : charge surtout solaire, batterie à 74 %, coût et économie" width="440"></p>

*Situations d'exemple, reconstituées avec la vraie page et la vraie carte. Ce qui a été essayé sur la voiture est indiqué plus bas.*

## Ce que fait le boîtier

| Fonction | Écoute seule | Avec envoi d'ordres |
|---|:---:|:---:|
| Niveau, tension, courant, puissance de la batterie, santé annoncée par la voiture | ✅ | ✅ |
| 14 cellules et 7 températures de modules | ✅ | ✅ |
| Autonomie, compteur, alertes, défauts moteur | ✅ | ✅ |
| Page web du boîtier, à la maison et sur son propre Wi-Fi | ✅ | ✅ |
| Arrêt de la charge à un niveau, avec une prise connectée | ✅ coupure en pleine charge | ✅ **arrêt en douceur** |
| Arrêt de la charge **par la voiture**, même loin de la maison | ❌ | ✅ |
| Réglage de la puissance de charge | ❌ | ✅ |
| Relevé de charge batterie 12 V | ❌ | ✅ |

**Pourquoi l'arrêt est plus doux avec l'envoi d'ordres :**
- **En écoute seule**, la prise connectée coupe le courant alors que la voiture charge encore, parfois à pleine puissance. Cela marche, mais ces coupures répétées fatiguent les contacts de la prise.
- **Avec l'envoi d'ordres**, c'est le chargeur de la voiture qui s'arrête d'abord. La prise est coupée ensuite, quand elle ne fournit presque plus rien. Si la voiture n'obéit pas, la prise coupe quand même.

L'écoute seule suffit pour suivre ses charges et les arrêter à 80 % à la maison, avec [Suivi de recharge VE](https://github.com/JVmaisGpeur/ha-ev-charge-tracker) et une prise connectée.

### Ce que j'ai essayé sur ma voiture

| Fonction | Résultat |
|---|---|
| Lecture de la batterie, des cellules, des températures et des alertes | Fonctionne |
| Page web du boîtier, sur le Wi-Fi de la maison | Fonctionne |
| Arrêt de la charge par la voiture | Fonctionne |
| Réglage de la puissance de charge | Fonctionne. Puissances les plus basses essayées moins d'une minute |
| Relevé de charge batterie 12 V, en coupant le contact | Fonctionne, essayé une fois. Il montre la tension de charge, pas celle de la batterie au repos. Valeur pas encore comparée à un multimètre |
| Relevé de charge batterie 12 V, à la fin d'une charge de la voiture | Pas encore obtenu : la batterie principale s'endort sans doute avant |
| Arrêt automatique loin de la maison | Pas encore essayé |
| Mise en veille sur une longue durée | Pas encore essayée |
| Écoute seule | Fonctionne. Utilisée environ un mois sans rien envoyer à la voiture, avec les premières versions du programme |
| Blocage de la puce en écoute (`LISTENONLY`, réglage d'origine) | Fonctionne. Essayé environ une demi-heure, pendant une charge |

## 1. Le matériel

| Pièce | Rôle | Attention |
|---|---|---|
| ESP32-C3 SuperMini | Le cerveau, avec le Wi-Fi | Version 4 Mo |
| Module SN65HVD230 | Relie l'ESP32 au réseau de la voiture | **Retirer sa résistance de 120 Ω** (souvent marquée 121) : le réseau de la voiture a déjà les siennes |
| Abaisseur MP1584 | Transforme le 12 V en 5 V | **À régler sur 5,0 V avant de brancher l'ESP32** |
| Fusible 1 A et porte-fusible | Protection | Au plus près de la prise, sur le fil 12 V |
| Fiche OBD mâle | Se branche sur la voiture | Celle d'un vieux lecteur OBD convient |
| Multimètre, fer à souder | Réglage et montage | Indispensables |

## 2. Le câblage

![Schéma de câblage du boîtier](images/cablage.svg)

Fiez-vous aux numéros de la **face avant** de la fiche OBD. Ceux moulés à l'arrière peuvent être inversés. Vérifiez chaque fil au multimètre.

| Prise OBD | Signal | Va vers |
|:---:|---|---|
| 16 | +12 V permanent | Fusible 1 A, puis IN+ de l'abaisseur |
| 4 et 5 | Masse | IN− de l'abaisseur |
| 6 | CAN-H | CANH du SN65HVD230 |
| 14 | CAN-L | CANL du SN65HVD230 |

| De | Vers l'ESP32-C3 |
|---|---|
| Abaisseur OUT+ (5,0 V) | 5V |
| Abaisseur OUT− | G |
| SN65HVD230 3V3 | 3.3 |
| SN65HVD230 GND | G |
| SN65HVD230 CTX | GPIO5 |
| SN65HVD230 CRX | GPIO4 |

**Dans cet ordre :**
1. Alimentez l'abaisseur seul et réglez sa sortie sur **5,0 V**.
2. Débranchez, puis soudez l'ESP32 et le module CAN.
3. Vérifiez l'absence de court-circuit entre +12 V, 5 V et masse.
4. Isolez le tout. Rien ne doit pouvoir toucher la voiture ni gêner les pédales.

Ne branchez jamais l'ESP32 en USB et sur la voiture en même temps.

## 3. La programmation

**Branchez l'ESP32 seul en USB, jamais en même temps que sur la voiture.**

Il faut Home Assistant avec l'application **ESPHome Device Builder**, version 2026.12 ou plus récente. Le programme a été compilé avec la version 2026.12.3.

1. Dans ESPHome, ouvrez **Secrets** et ajoutez les lignes de `secrets-exemple.yaml` avec vos valeurs.
2. Créez un appareil et remplacez tout son contenu par celui de [`mon-boitier.yaml`](mon-boitier.yaml). C'est le seul fichier à recopier. Vous pouvez y changer le nom du hotspot ; laissez le reste tel quel.
3. Cliquez sur **Valider**. ESPHome télécharge alors le programme et la page du boîtier. En cas d'erreur, n'installez pas.
4. Première installation : ESP32 branché en **USB** à l'ordinateur, **pas sur la voiture**. Les suivantes se font par le Wi-Fi.
5. Home Assistant propose ensuite d'ajouter l'appareil : collez la même clé que dans les secrets.

Internet ne sert qu'à la fabrication du programme. Ensuite, la page est enregistrée dans le boîtier et marche partout.

**Mettre à jour plus tard :** allumez « Rester éveillé (maj) », contact coupé et sans charge en cours. Dans votre fichier, changez seulement le numéro de la ligne `ref:`, puis installez par le Wi-Fi. Vos réglages et vos mots de passe restent en place. Rien ne se met à jour sans vous. Le [journal des versions](CHANGELOG.md) dit ce qui change.

*Une installation par page web, sans ESPHome, est en préparation.*

## 4. Le premier essai

Voiture à l'arrêt, **câble de charge débranché**, contact coupé.

1. Branchez le boîtier sur la prise diagnostic.
2. Mettez le contact. Aucun voyant inhabituel ne doit apparaître au tableau de bord.
3. Dans Home Assistant, « Bus CAN actif » s'allume et le niveau de batterie arrive.
4. Comparez avec le tableau de bord : niveau, autonomie, kilométrage.

**Si un voyant apparaît ou si une valeur est absurde :** coupez le contact, débranchez le boîtier et vérifiez le câblage. Ne roulez pas avec.

Ne mettez pas le contact pendant une charge : la voiture peut signaler un défaut. Débranchez d'abord le câble.

### Batterie 12 V et veille
La prise diagnostic reste alimentée voiture éteinte, donc le boîtier consomme un peu en permanence. **« Rester éveillé (maj) » allumé, il consomme un peu plus la batterie 12 V.** Une fois les essais finis, éteignez **« Rester éveillé (maj) »** : il s'endort alors avec la voiture et se réveille avec elle. Rallumez cet interrupteur avant une mise à jour. Si la voiture ne sert pas pendant longtemps, débranchez le boîtier.

### Le relevé de charge batterie 12 V
Il sert à vérifier que la voiture recharge bien sa petite batterie 12 V. Ce relevé demande l'envoi d'ordres (chapitre 5). Il se fait au moment où la voiture finit de recharger cette batterie. Il ne dit **pas** si la batterie est usée : pour cela, mesurez-la au multimètre, voiture au repos depuis plusieurs heures.

« État du relevé de charge batterie 12 V », dans Home Assistant, dit si la dernière lecture a réussi, sinon pourquoi. Après trois échecs de suite, les lectures s'arrêtent : éteignez puis rallumez « Relevé de charge batterie 12 V automatique » pour les relancer.

Une mesure exacte, voiture au repos, demande un autre montage. C'est prévu pour une **version 2.0**, un boîtier différent et plus complet. Celui-ci s'utilise tel quel, il ne lui manque rien.

## 5. Envoyer des ordres à la voiture (facultatif)

### Ce que le boîtier envoie
- **Arrêt de la charge** : il recopie un message de la batterie en y mettant « arrêter la charge ». 30 secondes au plus.
- **Limite de puissance** : il recopie un message de la batterie avec une puissance plus basse, **jamais plus haute** que celle autorisée.
- **Relevé de charge batterie 12 V** : il pose une question de lecture à la batterie principale, une seule fois, à la fin d'un trajet ou d'une charge.

L'arrêt et la limite ne partent que pendant une charge, contact coupé et voiture immobile. La question 12 V n'est posée que câble débranché et voiture immobile. Le boîtier abandonne si la voiture n'obéit pas. Il n'écrit jamais dans le contrôleur moteur et n'enregistre rien dans la voiture : débranché, tout redevient normal.

### Ce que vous acceptez en l'activant
- Ces fonctions n'ont été essayées que sur **un Twizy 80 de 2018**, sur une courte période.
- Sur une autre voiture, elles peuvent **ne pas marcher** ou **provoquer un défaut**.
- Un défaut peut interrompre la charge, allumer un voyant ou empêcher la voiture de démarrer.
- Ne comptez jamais uniquement sur le boîtier pour arrêter une charge.
- Si la batterie est en location, n'activez pas l'envoi d'ordres sans l'accord du loueur.
- Vous êtes seul responsable des conséquences, comme indiqué au début de ce guide.

### Comment l'activer
Utilisez d'abord le boîtier en écoute seule pendant quelques jours, sans aucun défaut. Ensuite, dans votre fichier `mon-boitier.yaml` :

```yaml
substitutions:
  mode_du_bus: NORMAL
  j_accepte_les_risques: "true"
```

Installez, puis allumez **« Commandes à la voiture »**. S'il manque une seule de ces trois étapes, rien n'est envoyé.

Pour relever la charge de la batterie 12 V, allumez aussi **« Relevé de charge batterie 12 V automatique »** : il est éteint au départ.

### Le premier essai d'arrêt
1. **Restez à côté de la voiture**, prêt à couper la prise.
2. Lancez une charge, contact coupé, et attendez une minute.
3. Appuyez sur « Arrêter la charge ».
4. La puissance doit tomber en quelques secondes. Sinon, coupez la prise.
5. Débranchez le câble, mettez le contact et vérifiez qu'aucun voyant n'est allumé.

### Revenir en écoute seule
Éteignez « Commandes à la voiture » : l'effet est immédiat. Pour que la puce elle-même ne puisse plus rien envoyer, remettez `LISTENONLY` et `"false"`, puis réinstallez.

## 6. Avec Suivi de recharge VE

Dans les réglages de l'intégration, partie **Voiture connectée**, choisissez les capteurs du boîtier.

Ces quatre réglages ne servent **que si l'envoi d'ordres est activé**. En écoute seule, laissez-les vides :
- Arrêt de la charge par la voiture : « Arrêter la charge »
- Limite de puissance de la voiture : « Puissance demandée »
- Niveau d'arrêt hors de la maison : « Niveau d'arrêt de charge »
- Arrêt automatique de la voiture : « Arrêt automatique »

## 7. Loin de la maison

Sans Wi-Fi connu, le boîtier crée le sien après 2 à 3 minutes. Connectez-vous-y puis ouvrez `http://192.168.4.1` (l'adresse est la même pour tous les boîtiers). Le téléphone peut signaler « pas d'accès à internet » : restez connecté.

Le réseau s'appelle **Boitier Twizy**, sauf si vous avez changé son nom, avec le mot de passe de hotspot choisi dans les secrets. La page demande l'utilisateur `twizy` et le mot de passe de page.

Sur un téléphone, vous pouvez ajouter cette page à l'écran d'accueil.

## 8. En cas de problème

| Problème | À vérifier |
|---|---|
| ESPHome ne télécharge pas le programme | Home Assistant a-t-il accès à internet ? Le numéro de la ligne `ref:` existe-t-il dans le journal des versions ? |
| Pas de Wi-Fi | Nom et mot de passe du réseau, réseau en 2,4 GHz |
| L'ordinateur ne trouve pas la carte en USB | Câble USB qui transmet les données ? Gardez le bouton BOOT appuyé en branchant la carte |
| « Bus CAN actif » reste éteint | Contact mis ? CAN-H et CAN-L inversés ? CTX et CRX inversés ? |
| Voyant au tableau de bord | Débrancher le boîtier ; résistance de 120 Ω bien retirée ? |
| La mise à jour par le Wi-Fi échoue | Boîtier endormi ? Allumez « Rester éveillé (maj) » |
| Valeurs figées | La voiture dort : c'est normal, la dernière valeur reste |
| « Écoute seule : envoi non activé dans le fichier » | Voir le chapitre 5 |

Vous l'avez essayé sur un autre Twizy ? Dites-le, même si cela ne marche pas : modèle, année et résultat. Ne publiez ni mot de passe, ni clé, ni numéro de série.

## Licence et sources

Programme, page et guide sous [licence MIT](LICENSE), fournis sans garantie. Mentions des autres projets : [NOTICE.md](NOTICE.md).

Le sens des messages de la voiture vient du travail de la communauté, en particulier [OVMS](https://github.com/openvehicles/Open-Vehicle-Monitoring-System-3), [Twizy_CAN](https://github.com/ianrmurphy/Twizy_CAN) et [Twizy-Virtual-BMS](https://github.com/dexterbg/Twizy-Virtual-BMS). Les noms des défauts moteur sont traduits d'OVMS et de Twizy_CAN (licence MIT). L'image de la voiture a été générée par IA.
