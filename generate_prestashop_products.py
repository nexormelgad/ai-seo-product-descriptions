#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de génération automatique de fiches produits PrestaShop optimisées SEO
pour une boutique de produits érotiques / bien-être intime pour adultes.

Utilise l'API OpenAI ChatGPT pour générer du contenu élégant, non explicite,
orienté bien-être et qualité.

Auteur: AI SEO Product Generator
Date: 2025-11-16
Python: 3.10+
"""

import os
import sys
import json
import time
import logging
import pandas as pd
from pathlib import Path
from typing import Dict, Optional
from tqdm import tqdm
import openai
from openai import OpenAI

# Configuration du logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('prestashop_generation.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


# ==============================================================================
# CONFIGURATION
# ==============================================================================

# Colonnes minimales requises dans le fichier d'entrée
REQUIRED_COLUMNS = ['code_article', 'description_technique']

# Colonnes générées pour PrestaShop
OUTPUT_COLUMNS = [
    'nom_produit',
    'balise_title',
    'meta_description',
    'description_courte_html',
    'description_longue_html',
    'url_rewriting',
    'image_alt_principale',
    'mots_cles_secondaires'
]

# Configuration de l'API OpenAI
OPENAI_MODEL = "gpt-4o"  # Vous pouvez changer pour "gpt-3.5-turbo" si besoin
MAX_RETRIES = 3
RETRY_DELAY = 2  # secondes (sera multiplié exponentiellement)
API_TIMEOUT = 60  # secondes


# ==============================================================================
# FONCTIONS PRINCIPALES
# ==============================================================================

def load_input_file(file_path: str) -> pd.DataFrame:
    """
    Charge le fichier Excel source et vérifie la présence des colonnes requises.

    Args:
        file_path: Chemin vers le fichier Excel source

    Returns:
        DataFrame pandas avec les données

    Raises:
        FileNotFoundError: Si le fichier n'existe pas
        ValueError: Si des colonnes requises manquent
    """
    logger.info(f"Chargement du fichier source : {file_path}")

    # Vérification de l'existence du fichier
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Le fichier {file_path} n'existe pas.")

    # Détection du format et chargement
    file_extension = Path(file_path).suffix.lower()

    try:
        if file_extension in ['.xlsx', '.xls']:
            df = pd.read_excel(file_path)
        elif file_extension == '.csv':
            df = pd.read_csv(file_path, encoding='utf-8')
        else:
            raise ValueError(f"Format de fichier non supporté : {file_extension}. Utilisez .xlsx, .xls ou .csv")
    except Exception as e:
        logger.error(f"Erreur lors du chargement du fichier : {e}")
        raise

    # Vérification des colonnes requises
    missing_columns = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing_columns:
        raise ValueError(
            f"Colonnes manquantes dans le fichier source : {', '.join(missing_columns)}. "
            f"Colonnes requises : {', '.join(REQUIRED_COLUMNS)}"
        )

    logger.info(f"Fichier chargé avec succès : {len(df)} lignes, {len(df.columns)} colonnes")
    logger.info(f"Colonnes présentes : {', '.join(df.columns.tolist())}")

    return df


def build_prompt(row: pd.Series) -> str:
    """
    Construit le prompt pour ChatGPT à partir des données de la ligne.

    Args:
        row: Ligne du DataFrame contenant les informations du produit

    Returns:
        Prompt formaté pour l'API ChatGPT
    """
    # Récupération des informations disponibles
    code_article = row.get('code_article', 'N/A')
    description_technique = row.get('description_technique', '')
    categorie = row.get('categorie', '')
    marque = row.get('marque', '')
    couleur = row.get('couleur', '')
    matiere = row.get('matiere', '')
    taille = row.get('taille', '')

    # Construction du prompt
    prompt = f"""Tu es un expert en rédaction de fiches produits e-commerce optimisées SEO pour PrestaShop.

CONTEXTE :
- Site : Boutique en ligne de produits de bien-être intime et érotiques pour adultes
- Public : Adultes recherchant des produits de qualité pour leur intimité et bien-être
- Ton requis : Élégant, raffiné, rassurant, orienté bien-être, confort, qualité et design
- Style : Sensuel mais jamais vulgaire, professionnel, positif

CONTRAINTES ABSOLUES (À RESPECTER IMPÉRATIVEMENT) :
❌ INTERDICTIONS :
- Aucune description explicite d'actes sexuels
- Aucune description détaillée de parties génitales
- Aucune mention de mineurs, inceste, non-consentement ou violence
- Aucun langage vulgaire ou pornographique
- Aucun contenu qui violerait les conditions d'utilisation d'OpenAI

✅ À PRIVILÉGIER :
- Vocabulaire du bien-être, du confort, de la relaxation
- Mentions de qualité des matériaux, design, ergonomie
- Aspects hygiène, discrétion, élégance
- Bénéfices pour le bien-être personnel et l'épanouissement
- Ton professionnel comme pour des produits de cosmétique ou bien-être

INFORMATIONS DU PRODUIT :
- Code article : {code_article}
- Description technique : {description_technique}
"""

    # Ajout des informations optionnelles si disponibles
    if categorie:
        prompt += f"- Catégorie : {categorie}\n"
    if marque:
        prompt += f"- Marque : {marque}\n"
    if couleur:
        prompt += f"- Couleur : {couleur}\n"
    if matiere:
        prompt += f"- Matière : {matiere}\n"
    if taille:
        prompt += f"- Taille : {taille}\n"

    prompt += """
TÂCHE :
Génère une fiche produit PrestaShop complète et optimisée SEO en respectant STRICTEMENT le format JSON suivant.

EXIGENCES PAR CHAMP :

1. nom_produit :
   - En français, professionnel
   - Inclure : type de produit + caractéristique clé + éventuellement marque
   - Exemple : "Accessoire de massage relaxant en silicone premium"

2. balise_title :
   - 50-60 caractères maximum
   - Mot-clé principal au début
   - Pas de mots superflus
   - Exemple : "Accessoire Bien-être Silicone | Marque"

3. meta_description :
   - 130-160 caractères
   - Résumer bénéfice principal + réassurance
   - Intégrer 1-2 mots-clés naturellement
   - Exemple : "Découvrez notre accessoire de bien-être en silicone médical. Design élégant, discret. Livraison rapide et emballage neutre."

4. description_courte_html :
   - 2-3 phrases courtes + une liste <ul><li> optionnelle
   - Style commercial, orienté bénéfices
   - Format HTML simple
   - Exemple : "<p>Découvrez cet accessoire de bien-être conçu pour votre confort...</p><ul><li>Matériau premium</li><li>Design ergonomique</li></ul>"

5. description_longue_html :
   - Structure en plusieurs sections avec <h2>, <p>, <ul>, <li>
   - Sections suggérées :
     * Introduction (3-4 lignes)
     * Matériaux et qualité
     * Confort et ergonomie
     * Utilisation et contexte (sans détails explicites)
     * Liste de 4-6 caractéristiques clés
   - Minimum 200 mots
   - HTML valide, sans images ni tableaux

6. url_rewriting :
   - Basée sur le nom du produit
   - Minuscules, sans accents
   - Espaces → tirets (-)
   - Sans caractères spéciaux
   - Exemple : "accessoire-bien-etre-silicone-premium"

7. image_alt_principale :
   - Courte phrase descriptive neutre
   - Exemple : "Accessoire de bien-être intime en silicone, coloris rose"

8. mots_cles_secondaires :
   - 3-7 mots-clés séparés par des virgules
   - Termes génériques, non explicites
   - Exemple : "bien-être intime, accessoire massage, silicone médical, design élégant"

FORMAT DE RÉPONSE OBLIGATOIRE (JSON strict) :
{
  "nom_produit": "...",
  "balise_title": "...",
  "meta_description": "...",
  "description_courte_html": "...",
  "description_longue_html": "...",
  "url_rewriting": "...",
  "image_alt_principale": "...",
  "mots_cles_secondaires": "..."
}

IMPORTANT : Réponds UNIQUEMENT avec le JSON, sans texte avant ou après. Le JSON doit être valide et parsable.
"""

    return prompt


def call_chatgpt(prompt: str, client: OpenAI) -> Optional[Dict]:
    """
    Appelle l'API ChatGPT avec gestion des erreurs et retry logic.

    Args:
        prompt: Le prompt à envoyer à ChatGPT
        client: Instance du client OpenAI

    Returns:
        Dictionnaire contenant les données générées ou None en cas d'erreur
    """
    for attempt in range(MAX_RETRIES):
        try:
            logger.debug(f"Appel API OpenAI (tentative {attempt + 1}/{MAX_RETRIES})")

            response = client.chat.completions.create(
                model=OPENAI_MODEL,
                messages=[
                    {
                        "role": "system",
                        "content": "Tu es un expert en rédaction de fiches produits e-commerce SEO. Tu réponds UNIQUEMENT en JSON valide, sans texte supplémentaire."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.7,
                max_tokens=2000,
                timeout=API_TIMEOUT
            )

            # Extraction du contenu de la réponse
            content = response.choices[0].message.content.strip()

            # Nettoyage du contenu (suppression des balises markdown si présentes)
            if content.startswith("```json"):
                content = content.replace("```json", "").replace("```", "").strip()
            elif content.startswith("```"):
                content = content.replace("```", "").strip()

            # Parsing du JSON
            try:
                data = json.loads(content)
                logger.debug("Réponse JSON parsée avec succès")
                return data
            except json.JSONDecodeError as e:
                logger.error(f"Erreur de parsing JSON : {e}")
                logger.error(f"Contenu reçu : {content[:500]}...")

                # Sauvegarde de la réponse brute pour analyse
                with open('chatgpt_error_response.log', 'a', encoding='utf-8') as f:
                    f.write(f"\n\n=== Erreur parsing JSON - {time.strftime('%Y-%m-%d %H:%M:%S')} ===\n")
                    f.write(f"Prompt: {prompt[:200]}...\n")
                    f.write(f"Réponse: {content}\n")

                if attempt < MAX_RETRIES - 1:
                    logger.info(f"Nouvelle tentative dans {RETRY_DELAY * (2 ** attempt)} secondes...")
                    time.sleep(RETRY_DELAY * (2 ** attempt))
                    continue
                else:
                    return None

        except openai.RateLimitError as e:
            logger.warning(f"Rate limit atteint : {e}")
            if attempt < MAX_RETRIES - 1:
                wait_time = RETRY_DELAY * (2 ** attempt)
                logger.info(f"Attente de {wait_time} secondes avant nouvelle tentative...")
                time.sleep(wait_time)
            else:
                logger.error("Rate limit : nombre maximum de tentatives atteint")
                return None

        except openai.APITimeoutError as e:
            logger.warning(f"Timeout de l'API : {e}")
            if attempt < MAX_RETRIES - 1:
                wait_time = RETRY_DELAY * (2 ** attempt)
                logger.info(f"Nouvelle tentative dans {wait_time} secondes...")
                time.sleep(wait_time)
            else:
                logger.error("Timeout : nombre maximum de tentatives atteint")
                return None

        except openai.APIError as e:
            logger.error(f"Erreur API OpenAI : {e}")
            if attempt < MAX_RETRIES - 1:
                wait_time = RETRY_DELAY * (2 ** attempt)
                logger.info(f"Nouvelle tentative dans {wait_time} secondes...")
                time.sleep(wait_time)
            else:
                logger.error("Erreur API : nombre maximum de tentatives atteint")
                return None

        except Exception as e:
            logger.error(f"Erreur inattendue lors de l'appel API : {e}")
            if attempt < MAX_RETRIES - 1:
                wait_time = RETRY_DELAY * (2 ** attempt)
                time.sleep(wait_time)
            else:
                return None

    return None


def process_row(row: pd.Series, client: OpenAI) -> Dict:
    """
    Traite une ligne du DataFrame et génère le contenu via ChatGPT.

    Args:
        row: Ligne du DataFrame
        client: Instance du client OpenAI

    Returns:
        Dictionnaire avec les nouvelles colonnes générées
    """
    logger.info(f"Traitement du produit : {row.get('code_article', 'N/A')}")

    # Construction du prompt
    prompt = build_prompt(row)

    # Appel à ChatGPT
    result = call_chatgpt(prompt, client)

    # Si échec, retourner des valeurs par défaut
    if result is None:
        logger.warning(f"Échec de génération pour {row.get('code_article', 'N/A')}. Utilisation de valeurs par défaut.")
        return {
            'nom_produit': f"Produit {row.get('code_article', 'N/A')}",
            'balise_title': "Produit de bien-être",
            'meta_description': "Découvrez notre sélection de produits de bien-être de qualité.",
            'description_courte_html': "<p>Description non disponible.</p>",
            'description_longue_html': "<p>Description complète non disponible.</p>",
            'url_rewriting': f"produit-{row.get('code_article', 'na')}".lower(),
            'image_alt_principale': "Produit de bien-être",
            'mots_cles_secondaires': "bien-être, qualité"
        }

    # Vérification que toutes les clés attendues sont présentes
    for key in OUTPUT_COLUMNS:
        if key not in result:
            logger.warning(f"Clé manquante dans la réponse : {key}")
            result[key] = ""

    return result


def save_output(df: pd.DataFrame, output_path: str, output_format: str = 'xlsx'):
    """
    Sauvegarde le DataFrame final dans le format souhaité.

    Args:
        df: DataFrame à sauvegarder
        output_path: Chemin du fichier de sortie
        output_format: Format ('xlsx' ou 'csv')
    """
    logger.info(f"Sauvegarde des résultats dans {output_path}")

    try:
        if output_format.lower() == 'csv':
            df.to_csv(output_path, index=False, encoding='utf-8-sig')
        else:  # xlsx par défaut
            df.to_excel(output_path, index=False, engine='openpyxl')

        logger.info(f"Fichier sauvegardé avec succès : {output_path}")
    except Exception as e:
        logger.error(f"Erreur lors de la sauvegarde : {e}")
        raise


# ==============================================================================
# FONCTION PRINCIPALE
# ==============================================================================

def main():
    """
    Fonction principale du script.
    """
    print("=" * 80)
    print("GÉNÉRATEUR DE FICHES PRODUITS PRESTASHOP - SEO OPTIMISÉ")
    print("Produits de bien-être intime pour adultes")
    print("=" * 80)
    print()

    # Vérification de la clé API
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        logger.error("ERREUR : La variable d'environnement OPENAI_API_KEY n'est pas définie.")
        print("\n❌ ERREUR : Clé API OpenAI manquante.")
        print("Veuillez définir la variable d'environnement OPENAI_API_KEY.")
        print("Exemple : export OPENAI_API_KEY='votre-clé-api'")
        sys.exit(1)

    # Initialisation du client OpenAI
    client = OpenAI(api_key=api_key)
    logger.info("Client OpenAI initialisé")

    # Demande du fichier source
    print("📁 Fichier source")
    print("-" * 80)
    input_file = input("Chemin du fichier Excel/CSV source (ex: articles_source.xlsx) : ").strip()

    if not input_file:
        logger.error("Aucun fichier spécifié")
        print("❌ Erreur : Veuillez spécifier un fichier.")
        sys.exit(1)

    # Chargement du fichier
    try:
        df_input = load_input_file(input_file)
    except Exception as e:
        print(f"\n❌ Erreur lors du chargement du fichier : {e}")
        sys.exit(1)

    print(f"\n✅ {len(df_input)} produits chargés")
    print()

    # Demande du format de sortie
    print("💾 Format de sortie")
    print("-" * 80)
    print("1. Excel (.xlsx) - Recommandé")
    print("2. CSV (.csv)")
    choice = input("Votre choix (1 ou 2) [défaut: 1] : ").strip()

    output_format = 'xlsx'
    if choice == '2':
        output_format = 'csv'

    # Génération du nom de fichier de sortie
    input_path = Path(input_file)
    output_filename = f"{input_path.stem}_prestashop_generated.{output_format}"
    output_path = str(input_path.parent / output_filename)

    print(f"\n📤 Fichier de sortie : {output_path}")
    print()

    # Confirmation
    print("🚀 Lancement du traitement")
    print("-" * 80)
    proceed = input(f"Traiter {len(df_input)} produits ? (o/n) [défaut: o] : ").strip().lower()

    if proceed and proceed not in ['o', 'y', 'yes', 'oui', '']:
        print("❌ Traitement annulé")
        sys.exit(0)

    print()
    logger.info("Début du traitement des produits")

    # Traitement de chaque ligne
    results = []
    failed_products = []

    for idx, row in tqdm(df_input.iterrows(), total=len(df_input), desc="Génération des fiches"):
        try:
            generated_data = process_row(row, client)

            # Fusion des données originales et générées
            row_dict = row.to_dict()
            row_dict.update(generated_data)
            results.append(row_dict)

            # Petit délai pour éviter de surcharger l'API
            time.sleep(0.5)

        except Exception as e:
            logger.error(f"Erreur lors du traitement de la ligne {idx} : {e}")
            failed_products.append({
                'index': idx,
                'code_article': row.get('code_article', 'N/A'),
                'error': str(e)
            })
            # Ajouter quand même la ligne avec données partielles
            row_dict = row.to_dict()
            for col in OUTPUT_COLUMNS:
                row_dict[col] = ""
            results.append(row_dict)

    # Création du DataFrame final
    df_output = pd.DataFrame(results)

    # Réorganisation des colonnes (colonnes originales + nouvelles colonnes)
    original_columns = df_input.columns.tolist()
    new_columns = original_columns + [col for col in OUTPUT_COLUMNS if col not in original_columns]
    df_output = df_output[new_columns]

    # Sauvegarde
    try:
        save_output(df_output, output_path, output_format)
    except Exception as e:
        print(f"\n❌ Erreur lors de la sauvegarde : {e}")
        sys.exit(1)

    # Résumé
    print()
    print("=" * 80)
    print("✅ TRAITEMENT TERMINÉ")
    print("=" * 80)
    print(f"📊 Produits traités : {len(results)}")
    print(f"✅ Succès : {len(results) - len(failed_products)}")
    print(f"❌ Échecs : {len(failed_products)}")
    print(f"💾 Fichier généré : {output_path}")
    print()

    if failed_products:
        print("⚠️  Produits en échec :")
        for fp in failed_products[:10]:  # Afficher max 10 échecs
            print(f"   - Ligne {fp['index']}, Code: {fp['code_article']}")
        if len(failed_products) > 10:
            print(f"   ... et {len(failed_products) - 10} autres")
        print()

    logger.info("Traitement terminé avec succès")
    print("📋 Consultez le fichier prestashop_generation.log pour plus de détails.")
    print()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Traitement interrompu par l'utilisateur")
        logger.warning("Traitement interrompu par l'utilisateur")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Erreur fatale : {e}", exc_info=True)
        print(f"\n❌ Erreur fatale : {e}")
        sys.exit(1)
