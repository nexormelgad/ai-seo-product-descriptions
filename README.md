# Générateur de Fiches Produits PrestaShop - SEO Optimisé

**Version :** 1.0.0
**Python :** 3.10+
**Plateforme :** Debian 13 / Linux / macOS / Windows

## 📋 Description

Script Python automatisé pour générer des fiches produits PrestaShop optimisées SEO via l'API OpenAI ChatGPT.

Spécialement conçu pour une boutique de **produits de bien-être intime pour adultes**, ce script génère du contenu :
- ✅ Élégant et raffiné
- ✅ Orienté bien-être et qualité
- ✅ Respectant les conditions d'utilisation d'OpenAI
- ✅ Non explicite, professionnel
- ✅ Optimisé pour le référencement naturel (SEO)

---

## 🚀 Installation

### Prérequis

- **Python 3.10 ou supérieur**
- **Compte OpenAI** avec accès à l'API (clé API requise)
- Connexion Internet

### 1. Vérifier la version de Python

```bash
python3 --version
```

La version doit être 3.10 ou supérieure.

### 2. Installer les dépendances

Dans le répertoire du projet, exécutez :

```bash
pip install -r requirements.txt
```

Ou manuellement :

```bash
pip install pandas openpyxl openai tqdm
```

**Liste des dépendances :**
- `pandas` : Manipulation de données Excel/CSV
- `openpyxl` : Support des fichiers Excel (.xlsx)
- `openai` : Bibliothèque officielle OpenAI
- `tqdm` : Barre de progression

---

## 🔑 Configuration de la clé API OpenAI

### Obtenir votre clé API

1. Créez un compte sur [platform.openai.com](https://platform.openai.com)
2. Accédez à la section **API Keys**
3. Créez une nouvelle clé API
4. **Copiez la clé** (elle ne sera affichée qu'une seule fois !)

### Définir la variable d'environnement

#### Sur Linux / macOS / Debian

**Temporaire (session actuelle uniquement) :**
```bash
export OPENAI_API_KEY='sk-votre-cle-api-ici'
```

**Permanent (dans votre profil bash) :**
```bash
echo "export OPENAI_API_KEY='sk-votre-cle-api-ici'" >> ~/.bashrc
source ~/.bashrc
```

Ou pour zsh :
```bash
echo "export OPENAI_API_KEY='sk-votre-cle-api-ici'" >> ~/.zshrc
source ~/.zshrc
```

#### Sur Windows

**PowerShell :**
```powershell
$env:OPENAI_API_KEY="sk-votre-cle-api-ici"
```

**Permanent (Variables d'environnement système) :**
1. Panneau de configuration → Système → Paramètres système avancés
2. Variables d'environnement
3. Nouvelle variable utilisateur : `OPENAI_API_KEY` = `sk-votre-cle-api-ici`

### Vérifier la configuration

```bash
echo $OPENAI_API_KEY
```

Devrait afficher votre clé API (commençant par `sk-`).

---

## 📂 Format du fichier d'entrée

### Colonnes obligatoires

Le fichier Excel ou CSV source **doit contenir au minimum** :

| Colonne | Description | Exemple |
|---------|-------------|---------|
| `code_article` | Identifiant unique du produit | `PROD-001` |
| `description_technique` | Description fournie par le fabricant ou description technique | `Accessoire en silicone médical, rechargeable USB, 10 modes` |

### Colonnes optionnelles (mais recommandées)

| Colonne | Description | Exemple |
|---------|-------------|---------|
| `categorie` | Catégorie du produit | `Accessoire bien-être`, `Cosmétique intime` |
| `marque` | Nom de la marque | `Lelo`, `We-Vibe` |
| `couleur` | Couleur(s) disponible(s) | `Rose`, `Noir`, `Violet` |
| `matiere` | Matériau principal | `Silicone médical`, `ABS`, `Verre` |
| `taille` | Dimensions ou taille | `12 cm`, `S/M/L` |

**Toutes les colonnes présentes dans le fichier source seront conservées dans le fichier de sortie.**

### Exemple de fichier source

**articles_source.xlsx :**

| code_article | description_technique | categorie | marque | couleur | matiere |
|--------------|----------------------|-----------|--------|---------|---------|
| PROD-001 | Accessoire de massage rechargeable USB, 10 modes de vibration | Bien-être | LuxIntim | Rose | Silicone médical |
| PROD-002 | Huile de massage naturelle, parfum vanille, 100ml | Cosmétique | NatureSens | - | Huiles végétales |

---

## 📤 Format du fichier de sortie

Le script génère un nouveau fichier contenant :

### Colonnes d'origine (conservées)
Toutes les colonnes du fichier source

### + Nouvelles colonnes générées

| Colonne | Description | Utilisation PrestaShop |
|---------|-------------|------------------------|
| `nom_produit` | Nom commercial du produit | Nom du produit |
| `balise_title` | Balise `<title>` SEO (50-60 car.) | Méta titre |
| `meta_description` | Meta description SEO (130-160 car.) | Méta description |
| `description_courte_html` | Accroche commerciale en HTML | Description courte |
| `description_longue_html` | Description complète structurée en HTML | Description |
| `url_rewriting` | URL simplifiée/friendly | Lien réécrit |
| `image_alt_principale` | Texte alternatif pour l'image | Légende image |
| `mots_cles_secondaires` | Mots-clés SEO (séparés par virgules) | Balise méta mots-clés (optionnel) |

### Exemple de fichier de sortie

**articles_source_prestashop_generated.xlsx**

Contient toutes les colonnes d'origine + les 8 nouvelles colonnes ci-dessus.

---

## 🎯 Utilisation

### Lancement du script

```bash
python3 generate_prestashop_products.py
```

ou

```bash
chmod +x generate_prestashop_products.py
./generate_prestashop_products.py
```

### Interface interactive

Le script vous guidera à travers plusieurs étapes :

```
================================================================================
GÉNÉRATEUR DE FICHES PRODUITS PRESTASHOP - SEO OPTIMISÉ
Produits de bien-être intime pour adultes
================================================================================

📁 Fichier source
--------------------------------------------------------------------------------
Chemin du fichier Excel/CSV source (ex: articles_source.xlsx) : articles_source.xlsx

✅ 25 produits chargés

💾 Format de sortie
--------------------------------------------------------------------------------
1. Excel (.xlsx) - Recommandé
2. CSV (.csv)
Votre choix (1 ou 2) [défaut: 1] : 1

📤 Fichier de sortie : articles_source_prestashop_generated.xlsx

🚀 Lancement du traitement
--------------------------------------------------------------------------------
Traiter 25 produits ? (o/n) [défaut: o] : o

Génération des fiches: 100%|████████████████████| 25/25 [02:15<00:00,  5.42s/it]

================================================================================
✅ TRAITEMENT TERMINÉ
================================================================================
📊 Produits traités : 25
✅ Succès : 25
❌ Échecs : 0
💾 Fichier généré : articles_source_prestashop_generated.xlsx

📋 Consultez le fichier prestashop_generation.log pour plus de détails.
```

---

## 📊 Logs et traçabilité

### Fichiers de log générés

1. **prestashop_generation.log**
   - Log détaillé de toutes les opérations
   - Erreurs et avertissements
   - Horodatage de chaque action

2. **chatgpt_error_response.log** (créé uniquement en cas d'erreur)
   - Réponses brutes de ChatGPT en cas d'erreur de parsing JSON
   - Permet le débogage

### Consultation des logs

```bash
tail -f prestashop_generation.log
```

---

## ⚙️ Personnalisation

### Modifier le modèle OpenAI

Dans le fichier `generate_prestashop_products.py`, ligne ~50 :

```python
OPENAI_MODEL = "gpt-4o"  # Changez pour "gpt-3.5-turbo" si besoin
```

**Modèles disponibles :**
- `gpt-4o` : Recommandé, meilleure qualité
- `gpt-4o-mini` : Plus économique, qualité correcte
- `gpt-3.5-turbo` : Le moins cher, qualité acceptable

### Modifier les noms de colonnes

**Colonnes d'entrée (ligne ~44) :**
```python
REQUIRED_COLUMNS = ['code_article', 'description_technique']
```

**Colonnes de sortie (ligne ~47) :**
```python
OUTPUT_COLUMNS = [
    'nom_produit',
    'balise_title',
    # ... ajoutez vos colonnes personnalisées
]
```

### Personnaliser le prompt

La fonction `build_prompt()` (ligne ~128) contient le template du prompt.
Vous pouvez modifier :
- Le ton et le style
- Les contraintes
- Les exemples fournis à ChatGPT
- La structure demandée

---

## 🛡️ Gestion des erreurs

### Le script gère automatiquement :

✅ **Fichiers manquants** : Message d'erreur clair
✅ **Colonnes manquantes** : Indication des colonnes requises
✅ **Rate limiting API** : Retry automatique avec backoff exponentiel
✅ **Timeout API** : Nouvelle tentative (max 3 fois)
✅ **Erreurs de parsing JSON** : Sauvegarde dans le log pour analyse
✅ **Interruption utilisateur** : Sauvegarde propre avec Ctrl+C

### En cas de problème

1. **Vérifier les logs :**
   ```bash
   cat prestashop_generation.log | grep ERROR
   ```

2. **Vérifier la clé API :**
   ```bash
   echo $OPENAI_API_KEY
   ```

3. **Tester la connexion API :**
   ```bash
   python3 -c "from openai import OpenAI; client = OpenAI(); print('OK')"
   ```

4. **Vérifier les dépendances :**
   ```bash
   pip list | grep -E "pandas|openai|openpyxl|tqdm"
   ```

---

## 💰 Coûts API OpenAI

### Estimation des coûts (tarifs 2025)

**Avec GPT-4o :**
- Input : ~$2.50 / 1M tokens
- Output : ~$10.00 / 1M tokens
- **≈ $0.03 - $0.05 par produit**

**Avec GPT-4o-mini :**
- Input : ~$0.15 / 1M tokens
- Output : ~$0.60 / 1M tokens
- **≈ $0.002 - $0.005 par produit**

**Avec GPT-3.5-turbo :**
- Input : ~$0.50 / 1M tokens
- Output : ~$1.50 / 1M tokens
- **≈ $0.005 - $0.01 par produit**

💡 **Conseil :** Commencez avec `gpt-4o-mini` pour tester, puis passez à `gpt-4o` pour la production finale.

### Surveiller votre consommation

Consultez votre usage sur : [platform.openai.com/usage](https://platform.openai.com/usage)

---

## 📝 Exemple complet

```bash
# 1. Définir la clé API
export OPENAI_API_KEY='sk-votre-cle-api'

# 2. Installer les dépendances
pip install -r requirements.txt

# 3. Préparer votre fichier source
# Créez articles_source.xlsx avec les colonnes requises

# 4. Lancer le script
python3 generate_prestashop_products.py

# 5. Suivre les instructions à l'écran

# 6. Récupérer le fichier généré
# articles_source_prestashop_generated.xlsx
```

---

## 🔒 Conformité et éthique

### Respect des conditions d'utilisation OpenAI

Le script est configuré pour :
- ❌ **Interdire** tout contenu explicite ou pornographique
- ✅ **Privilégier** un vocabulaire orienté bien-être, qualité, confort
- ✅ **Adopter** un ton professionnel et élégant
- ✅ **Respecter** les politiques d'usage d'OpenAI

### Recommandations

- Vérifiez toujours le contenu généré avant publication
- Adaptez le prompt si nécessaire pour votre contexte spécifique
- Maintenez un ton respectueux et professionnel

---

## 🆘 Support et contribution

### Problèmes courants

**"OPENAI_API_KEY not found"**
→ Définissez la variable d'environnement (voir section Configuration)

**"Rate limit exceeded"**
→ Le script réessayera automatiquement. Si le problème persiste, attendez quelques minutes ou augmentez les délais dans le code.

**"Colonnes manquantes"**
→ Vérifiez que votre fichier Excel contient bien `code_article` et `description_technique`

**"JSON decode error"**
→ Consultez `chatgpt_error_response.log` pour voir la réponse brute. Le prompt peut nécessiter un ajustement.

### Amélioration continue

Ce script est conçu pour être facilement personnalisable. N'hésitez pas à :
- Adapter le prompt à votre secteur
- Modifier les colonnes de sortie
- Ajouter des validations
- Améliorer la gestion des erreurs

---

## 📄 Licence

Script développé pour usage interne.

---

## 📧 Contact

Pour toute question technique, consultez la documentation OpenAI :
- [Documentation API](https://platform.openai.com/docs)
- [Guide des bonnes pratiques](https://platform.openai.com/docs/guides/production-best-practices)

---

**Version :** 1.0.0
**Dernière mise à jour :** 2025-11-16
**Auteur :** AI SEO Product Generator
