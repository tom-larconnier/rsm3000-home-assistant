# RSM3000 Routeur Solaire — Intégration Home Assistant

Intégration personnalisée (compatible **HACS**) pour piloter et superviser le routeur solaire **RSM3000** dans Home Assistant via son API HTTP locale (`/api/home_asistance`).

## Fonctionnalités

- **Sélection du mode** (`select`) : `AUTO`, `MANUAL`, `FORCED`, `STOP`
- **Boutons d'action rapide** (`button`) : Auto, Manuel, Forcé, Arrêt (STOP)
- **Réglage des triacs en mode manuel** (`number`) : Triac 1 et Triac 2 (0 à 100 %)
- **Commande des relais** (`switch`) : Relais 1 et Relais 2 (ON / OFF)
- **Capteurs de mesure** (`sensor`) :
  - Puissances instantanées (W) : Voie 1 (`jsy_c1_w`), Voie 2 (`jsy_c2_w`), Totale (`jsy_total_w`)
  - Énergies cumulées (kWh) : Voie 1 (`cumul_v1_kwh`), Voie 2 (`cumul_v2_kwh`)
  - Températures (°C) : Interne, Sonde Voie 1, Sonde Voie 2
  - Ratios Triac 1 & 2 (%) et Mode actuel
- **Capteurs binaires** (`binary_sensor`) : État Relais 1, Relais 2 et Ventilateur

## Installation via HACS

1. Ouvrez **HACS** dans Home Assistant.
2. Cliquez sur le menu **⋮** (en haut à droite) → **Dépôts personnalisés**.
3. Ajoutez l'URL de ce dépôt GitHub avec la catégorie **Intégration**.
4. Recherchez **RSM3000 Routeur Solaire** et cliquez sur **Télécharger**.
5. Redémarrez Home Assistant.
6. Allez dans **Paramètres → Appareils et services → Ajouter une intégration** et recherchez **RSM3000**.
7. Renseignez le nom d'hôte (par défaut `rsm3000`) ou l'adresse IP de votre routeur, ainsi que l'intervalle de rafraîchissement (par défaut 3 secondes).

## Configuration YAML alternative

Le fichier [`configuration.yml`](configuration.yml) fourni à la racine contient également une configuration manuelle équivalente utilisant `rest_command`, `rest` et `template` (avec le nom d'hôte `rsm3000`).
