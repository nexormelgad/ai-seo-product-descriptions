# 🚀 Démarrage Rapide

Guide ultra-rapide pour générer vos fiches produits PrestaShop en 5 minutes.

## ⚡ Installation Express (3 commandes)

```bash
# 1. Installer les dépendances
pip install pandas openpyxl openai tqdm

# 2. Définir votre clé API OpenAI
export OPENAI_API_KEY='sk-votre-cle-api-ici'

# 3. Lancer le script
python3 generate_prestashop_products.py
```

## 📋 Fichier source requis

Créez un fichier Excel ou CSV avec **minimum 2 colonnes** :

| code_article | description_technique |
|--------------|----------------------|
| PROD-001 | Votre description technique ici |
| PROD-002 | Autre description... |

**Colonnes optionnelles (mais utiles) :** `categorie`, `marque`, `couleur`, `matiere`, `taille`

➡️ **Un fichier exemple est fourni :** `articles_source_exemple.csv`

## 🎯 Utilisation

```bash
python3 generate_prestashop_products.py
```

Suivez les instructions :
1. Indiquez le chemin de votre fichier source
2. Choisissez le format de sortie (Excel ou CSV)
3. Confirmez et patientez

## 📤 Résultat

Un nouveau fichier est créé : `votre_fichier_prestashop_generated.xlsx`

Il contient toutes vos colonnes d'origine **+** 8 nouvelles colonnes :
- nom_produit
- balise_title
- meta_description
- description_courte_html
- description_longue_html
- url_rewriting
- image_alt_principale
- mots_cles_secondaires

## 💰 Coût

Environ **0,002€ à 0,05€ par produit** selon le modèle :
- `gpt-4o-mini` : ~0,002€/produit (recommandé pour débuter)
- `gpt-4o` : ~0,03€/produit (meilleure qualité)

Pour 100 produits avec gpt-4o-mini : **~0,20€**

## ⚙️ Changer de modèle

Éditez `generate_prestashop_products.py` ligne 50 :

```python
OPENAI_MODEL = "gpt-4o-mini"  # Économique
# ou
OPENAI_MODEL = "gpt-4o"       # Haute qualité
```

## 🆘 Problèmes ?

**"OPENAI_API_KEY not found"**
```bash
export OPENAI_API_KEY='sk-votre-cle-ici'
echo $OPENAI_API_KEY  # Vérifier
```

**"No module named 'pandas'"**
```bash
pip install -r requirements.txt
```

**"Colonnes manquantes"**
→ Assurez-vous d'avoir `code_article` et `description_technique`

## 📖 Documentation complète

Consultez **README.md** pour tous les détails.

---

**Prêt à générer vos fiches produits ? C'est parti ! 🎉**
