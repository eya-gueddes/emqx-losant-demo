# IoT Demo : EMQX Edge + Losant Cloud

## Objectif
Simuler un flux :  
**Capteur → Edge (EMQX + Node-RED) → Dashboard → Downlink**  
**Capteur → Cloud (Losant) → Workflow → Dashboard → Downlink**

---

## Structure du projet
- `simulations/` → scripts capteurs  
- `screenshots/` → images dashboard
- `script/` → script du workflow pour node-red

---

## Prérequis
- EMQX Edge (Docker / VM / serveur local)  
- Node-RED installé ou conteneur Docker  
- Node-RED Dashboard  
- Compte Losant Cloud  
- Python 3.x + Paho-MQTT  

---

## Démo Losant (Cloud)

### Étape 1 : Créer un compte Losant
1. Aller sur [https://accounts.losant.com/create-account](https://accounts.losant.com/create-account)  
2. Créer un compte gratuit (Sandbox)  
3. Vérifier votre email  
4. Connectez-vous à [https://app.losant.com](https://app.losant.com)  

### Étape 2 : Créer une application
1. Cliquer sur "Create Application"  
2. Nom : `IoT-Demo`  
3. Description : `Comparaison Losant vs EMQX`  
4. Cliquer "Create Application"  

### Étape 3 : Créer un device
1. Menu "Devices" → "Add Device" → "Create from scratch"  
2. Configuration :  
   - Name : `TempSensor1`  
   - Device Type : Standalone  
   - Attributes :  
     - `temperature` (Number)  
     - `humidity` (Number)  
     - `status` (String)  
3. Cliquer "Create Device"  

### Étape 4 : Récupérer les credentials
1. Dans le device créé, aller dans **Security**  
2. Notez le **Device ID**  
3. Dans Security → Application Keys → "Add Access Key"  
   - Nom : `Demo Key`  
   - Permissions : tout cocher  
   - Cliquer "Create Access Key"  
4. ⚠️ IMPORTANT : Copiez immédiatement l’**Access Key** et l’**Access Secret** (secret ne sera plus affiché)  

### Étape 5 : Configurer le script Python
- Modifiez `simulator.py` avec le Device ID, Access Key et Access Secret

### Étape 6 : Créer un Dashboard
1. Menu "Dashboards" → "Create Dashboard" → Nom : `Demo Dashboard`
2. Ajouter des blocs :

**Bloc 1 : Time Series Graph (Température)**
- Type : Time Series Graph
- Title : Température en temps réel
- Duration : Last 5 minutes
- Device : `TempSensor1`
- Attribute : `temperature`
- Label : Température (°C)

**Bloc 2 : Gauge (Humidité)**
- Type : Gauge
- Title : Humidité
- Min Value : 0
- Max Value : 100
- Device : `TempSensor1`
- Attribute : `humidity`
- Unit : %

**Bloc 3 : Input Control (Boutons de commande)**
- Type : Input Control Block
- Title : Commandes
- Input Type : Button Trigger
- Bouton 1 : 
  - Label : 🚨 Activer Alerte
  - Device : `TempSensor1`
  - Command Name : `change_status`
  - Payload : `{"status": "alerte"}`
- Bouton 2 :
  - Label : ✅ Mode Normal
  - Device : `TempSensor1`
  - Command Name : `change_status`
  - Payload : `{"status": "normal"}`

### Étape 7 : Créer un Workflow (automatisation)
1. Menu "Workflows" → "Create Workflow" → Nom : `Alerte-Temperature-Auto`
2. Construire le workflow :
   - Nœud 1 : Device State (déclencheur)
     - Device : `TempSensor1`
   - Nœud 2 : Conditional
     - Expression : `{{data.temperature}} > 26`
   - Nœud 3 : Device Command
     - Device : `TempSensor1`
     - Command Name : `change_status`
     - Payload : `{"status": "alerte"}`
3. Cliquez "Deploy Workflow" (bouton vert)

### Étape 8 : Lancer la simulation
### Étape 9 : Tester la démo

1. Ouvrez le dashboard Losant.
2. Observez les graphes qui se mettent à jour en temps réel.
3. Cliquez sur les bouttons.

## Démo EMQX (Edge)

### Étape 1 : lancer EMQX avec Docker

### Étape 2 : Accéder au Dashboard EMQX
- URL : [http://localhost:18083](http://localhost:18083)  
- Username : `admin`  
- Password : `public` (à changer)

### Étape 3 : Créer un utilisateur MQTT
1. Menu **Authentication** → **Password-Based** → **+ Create**
2. Remplir les champs :  
   - Username : `sensor_user`  
   - Password : `secure_password`
3. Configurer les permissions (ACL) :  
   - Publish : `sensor/#` → allow  
   - Subscribe : `command/#` → allow

### Étape 4 : Lancer le script Python
- Utiliser le simulateur `simulator.py` adapté aux credentials EMQX.

### Étape 5 : Configuration Node-RED
1. Accéder à Node-RED : [http://localhost:1880](http://localhost:1880)
2. Installer Dashboard :  
   - Menu (☰) → **Manage Palette** → **Install** → `node-red-dashboard`
3. Importer le flow JSON complet EMQX
4. Cliquer sur **Deploy**

### Étape 6 : Accéder au Dashboard Node-RED
- URL : [http://localhost:1880/ui](http://localhost:1880/ui)





