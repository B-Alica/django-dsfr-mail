# Documentation

Le package `django-dsfr-mail` est basé sur le projet [Template de Mail Gouvernemental - DSFR](https://github.com/GouvernementFR/dsfr-mail). Vous pouvez consulter leur modèle générique ici : [Template de Mail Gouvernemental - DSFR](https://gouvernementfr.github.io/dsfr-mail/), contenant un exemple complet de tous les blocs possibles.

## Votre template d'email

Créez vos templates d'email en héritant (`extends`) de `django_dsfr_mail/email-frame.html` comme ceci :

```html
{% extends "django_dsfr_mail/email-frame.html" %}

{% block body %}
    Ici, incluez tous les blocs dont vous avez besoin
{% endblock body %}
```

## Principes généraux

Dans le `{% block body %}` de votre template d'email, vous incluez tous les blocs souhaités comme ceci :
```html
{% block body %}
    {% include "django_dsfr_mail/blocks/3-header.html" %}

    {% include "django_dsfr_mail/blocks/9-section-title-white.html" with email_section_title="Titre de la section" email_section_title_hook="Texte d'accroche" %}

    {% include "django_dsfr_mail/blocks/25-footer.html" %}
{% endblock body %}
```

Le contenu des blocs (texte, images, etc.) est défini par des variables. Vous pouvez définir ces variables de trois façons différentes :
- Dans le `context` de votre vue :
```python
context = {
    ...,
    "email_title": "Nouveau message",  # Titre principal de l'email
    "email_title_image": "chemin/vers/image",  # Chemin vers l'image accompagnant le titre, si besoin
    "email_title_alt_text_for_image": "Texte alternatif",  # Texte alternatif pour l'image accompagnant le titre
    ...,
}
```
- Directement dans le template, dans le `include` :
```html
{% include "django_dsfr_mail/blocks/5-main-title.html" with email_title="Nouveau message" email_title_image="chemin/vers/image" email_title_alt_text_for_image="Texte alternatif" %}
```
- Via une variable de contexte, passée au `include` :
```python
context = {
    ...,
    "email_title": "Nouveau message",  # Titre principal de l'email
    "email_title_image": "chemin/vers/image",  # Chemin vers l'image accompagnant le titre, si besoin
    "email_title_alt_text_for_image": "Texte alternatif",  # Texte alternatif pour l'image accompagnant le titre
    ...,
}
```
```html
{% include "django_dsfr_mail/blocks/5-main-title.html" with email_title=email_title email_title_image=email_title_image email_title_alt_text_for_image=email_title_alt_text_for_image %}
```

Passer les variables directement dans le `include` est intéressant si vous avez plusieurs blocs identiques. Par exemple plusieurs blocs de texte. Chacue bloc doit avoir son propre texte. Vous pouvez alors passer au contexte par exemple des variables "text_1" et "text_2" et les passer aux `include` correspondants.

**Point de vigilance** : Si vos variables contiennent du code HTML, ne pas oublier de couper l'**autoescape** de Django, comme ceci :
```html
{% block body %}
    {% autoescape off %}

    {% include "django_dsfr_mail/blocks/3-header.html" %}

    {% include "django_dsfr_mail/blocks/9-section-title-white.html" with email_section_title="Titre de la section" email_section_title_hook="Texte d'accroche" %}

    {% include "django_dsfr_mail/blocks/25-footer.html" %}

    {% endautoescape %}
{% endblock body %}
```

Ou bien juste autour du bloc `include` pour lequel vous avez besoin d'inclure du code HTML.

## L'élément <head> du fichier html produit

`django_dsfr_mail/email-frame.html` contient un élément `<head>` identique à celui de [Template de Mail Gouvernemental - DSFR](https://gouvernementfr.github.io/dsfr-mail/), contenant notamment le style css du DSFR.
Vous pouvez personnaliser l'élément `<title>` en passant à votre `context` une variable `email_header_title`. En l'absence de cette variable, le `<title>` par défaut est `Email envoyé par l'application`.


## Les différents blocs

### 1. Pré-en-tête

![Exemple de pré-en-tête sur le template générique de Template de Mail Gouvernemental - DSFR](./images/1-pre-header.png)

Le bloc de pré-en-tête peut être inclus dans votre template comme ceci :
```html
{% include "django_dsfr_mail/blocks/1-pre-header.html" %}
```

**Obligatoire** : Si vous incluez ce bloc, le texte affiché doit être renseigné dans une variable `email_pre_header`.

### 2. Lien vers la version en ligne de l'email

![Exemple de lien vers la version en ligne sur le template générique de Template de Mail Gouvernemental - DSFR](./images/2-online-version.png)

Le bloc de lien vers la version en ligne de l'email peut être inclus dans votre template comme ceci :
```html
{% include "django_dsfr_mail/blocks/2-online-version.html" %}
```

**Obligatoire** : Si vous incluez ce bloc, le lien vers la version en ligne de l'email doit être renseigné dans une variable `email_online_version`.

### 3. En-tête

L'en-tête existe en deux versions : sans ou avec un logo opérateur.

![Exemples d'en-têtes sur le template générique de Template de Mail Gouvernemental - DSFR](./images/3-header.png)

Le bloc de lien d'en-tête peut être inclus dans votre template comme ceci :
```html
{% include "django_dsfr_mail/blocks/3-header.html" %}
```

**Obligatoire** : Si vous incluez ce bloc, vous devez renseigner les variables suivantes :
- `email_marianne_light`: Chemin vers l'image du logo Marianne en mode clair
- `email_marianne_dark`: Chemin vers l'image du logo Marianne en mode sombre
- `email_alt_text_for_marianne`: Texte alternatif pour l'image de la Marianne
- `email_service`: Nom du site/service

**Facultatif** :
- `email_operator_logo`: Chemin vers le logo de l'opérateur
- `email_alt_text_for_operator_logo`: Texte alternatif pour le logo de l'opérateur. **Attention**, si vous incluez un logo, alors la variable `email_alt_text_for_operator_logo` est obligatoire. Si vous ne souhaitez pas mettre de texte alternatif, vous pouvez déclarer la variable comme une chaîne de caractères vide.

### 4. Bloc jaune de "sous-en-tête" avec image et texte

![Exemple de bloc jaune sur le template générique de Template de Mail Gouvernemental - DSFR](./images/4-yellow-sub-header.png)

Le bloc jaune peut être inclus dans votre template comme ceci :
```html
{% include "django_dsfr_mail/blocks/4-yellow-sub-header.html" %}
```

**Obligatoire** : Si vous incluez ce bloc, vous devez renseigner les variables suivantes :
- `email_image_under_header`: Chemin pour l'image
- `email_alt_text_image_under_header`: Texte alternatif. Vous pouvez le déclarer comme une chaine vide
- `email_image_under_header_message`: Message textuel

### 5. Titre principal

Le titre principal de l'email peut être accompagné d'une image.

![Exemple de titre principal sur le template générique de Template de Mail Gouvernemental - DSFR](./images/5-main-title.png)

Le bloc de titre principal peut être inclus dans votre template comme ceci :
```html
{% include "django_dsfr_mail/blocks/5-main-title.html" %}
```

**Obligatoire** : Si vous incluez ce bloc, vous devez renseigner les variables suivantes :
- `email_title`: Titre principal de l'email

**Facultatif** :
- `email_title_image`: Chemin vers l'image accompagnant le titre. 
- `email_title_alt_text_for_image`: Texte alternatif pour l'image accompagnant le titre. **Attention**, si vous incluez une image, alors la variable `email_title_alt_text_for_image` est obligatoire. Si vous ne souhaitez pas mettre de texte alternatif, vous pouvez déclarer la variable comme une chaîne de caractères vide.

### 6. Texte précédant le contenu du mail

![Exemple de texte précédant le contenu sur le template générique de Template de Mail Gouvernemental - DSFR](./images/6-text-before-content.png)

Le bloc de texte précédant le contenu peut être inclus dans votre template comme ceci :
```html
{% include "django_dsfr_mail/blocks/6-text-before-content.html" %}
```

**Obligatoire** : Si vous incluez ce bloc, vous devez renseigner les variables suivantes :
- `email_text_before_content`: Contenu du texte

### 7. Chapô

Le chapô peut être accompagné soit :
- d'un prénom, nom, titre, fonction, département
- d'un département

![Exemples de chapô sur le template générique de Template de Mail Gouvernemental - DSFR](./images/7-lead.png)

Le bloc de chapô peut être inclus dans votre template comme ceci :
```html
{% include "django_dsfr_mail/blocks/7-lead.html" %}
```

**Obligatoire** : Si vous incluez ce bloc, vous devez renseigner les variables suivantes :
- `email_lead`: Chapô
- `email_lead_department`: Département sous le chapô

**Facultatif** :
- `email_lead_first_name`: Prénom sous le chapô
- `email_lead_last_name`: Nom de famille sous le chapô
- `email_lead_title`: Titre de la personne sous le chapô
- `email_lead_function`: Fonction de la personne sous le chapô

### 8. Titre de section

Le titre de section existe sur fond bleu ou blanc. Il peut être accompagné ou non d'une accroche.

![Exemples de titre de section sur le template générique de Template de Mail Gouvernemental - DSFR](./images/8-section-title.png)

Le bloc de titre de section peut être inclus dans votre template comme ceci :
```html
<!-- Titre sur fond bleu -->
{% include "django_dsfr_mail/blocks/8-section-title-blue.html" %}

<!-- Titre sur fond blanc -->
{% include "django_dsfr_mail/blocks/9-section-title-white.html" %}
```

**Obligatoire** : Si vous incluez ce bloc, vous devez renseigner les variables suivantes :
- `email_section_title`: Titre de la section

**Facultatif** :
- `email_section_title_hook`: Accroche sous le titre de la section

### 9. Titre de partie

Le titre de partie existe sur fond bleu ou blanc. Il peut être accompagné ou non d'une accroche.

![Exemples de titre de partie sur le template générique de Template de Mail Gouvernemental - DSFR](./images/9-part-title.png)

Le bloc de titre de partie peut être inclus dans votre template comme ceci :
```html
<!-- Titre sur fond bleu -->
{% include "django_dsfr_mail/blocks/10-part-title-blue.html" %}

<!-- Titre sur fond blanc -->
{% include "django_dsfr_mail/blocks/11-part-title-white.html" %}
```

**Obligatoire** : Si vous incluez ce bloc, vous devez renseigner les variables suivantes :
- `email_part_title`: Titre de la partie

**Facultatif** :
- `email_part_title_hook`: Accroche sous le titre de la partie

### 10. Texte

Le bloc de texte existe sur fond bleu ou blanc.

![Exemples de texte sur le template générique de Template de Mail Gouvernemental - DSFR](./images/10-text.png)

Le bloc de texte peut être inclus dans votre template comme ceci :
```html
<!-- Texte sur fond bleu -->
{% include "django_dsfr_mail/blocks/12-text-blue.html" %}

<!-- Titre sur fond blanc -->
{% include "django_dsfr_mail/blocks/13-text-white.html" %}
```

**Obligatoire** : Si vous incluez ce bloc, vous devez renseigner les variables suivantes :
- `email_text`: Contenu du texte. La variable `email_text` est une chaîne de caractères qui peut contenir du code HTML, afin par exemple de faire des listes ou d'intégrer des liens. **Attention** : si votre variable `email_text` contient du HTML, ne pas oublier de désactiver l'`autoescape` de Django, comme ceci :
```html
{% autoescape off %}
    {% include "django_dsfr_mail/blocks/12-text-blue.html" with email_text="<strong>Du texte avec du HTML</strong>" %}
{% endautoescape %}
```

### 11. Image

Le bloc d'image existe sur fond bleu ou blanc.
Il y a deux blocs différents selon la taille souhaitée de l'image.

Image de taille standard :
![Exemples d'image sur le template générique de Template de Mail Gouvernemental - DSFR](./images/11-image.png)

Grande image :
![Exemples de grande image sur le template générique de Template de Mail Gouvernemental - DSFR](./images/11-big-image.png)

Le bloc d'image peut être inclus dans votre template comme ceci :
```html
<!-- Image standard sur fond bleu -->
{% include "django_dsfr_mail/blocks/14-image-blue.html" %}

<!-- Image standard sur fond blanc -->
{% include "django_dsfr_mail/blocks/15-image-white.html" %}

<!-- Grande image sur fond bleu -->
{% include "django_dsfr_mail/blocks/16-big-image-blue.html" %}

<!-- Grande image sur fond blanc -->
{% include "django_dsfr_mail/blocks/17-big-image-white.html" %}
```

**Obligatoire** : Si vous incluez le bloc d'image de taille standard, vous devez renseigner les variables suivantes :
- `email_image`: Chemin vers l'image
- `email_image_alt_text` : Texte alternatif pour l'image. S'il ne doit pas y avoir de texte alternatif (pour une image d'illustration uniquement), déclarez la variable comme une chaine vide.
- `email_image_description` : Description ou source de l'image

**Obligatoire** : Si vous incluez le bloc d'image de grande taille, vous devez renseigner les variables suivantes :
- `email_big_image`: Chemin vers l'image
- `email_big_image_alt_text` : Texte alternatif pour l'image. S'il ne doit pas y avoir de texte alternatif (pour une image d'illustration uniquement), déclarez la variable comme une chaine vide.
- `email_big_image_description` : Description ou source de l'image

### 12. Petite image avec détails

Ce bloc contient une image et les détails associés : titre (cliquable ou non), auteur, date, durée.
Ce bloc n'existe que sur fond blanc.

![Exemples de petite image avec détails sur le template générique de Template de Mail Gouvernemental - DSFR](./images/12-small-image-with-details.png)

Ce bloc peut être inclus dans votre template comme ceci :
```html
{% include "django_dsfr_mail/blocks/18-small-image-with-details.html" %}
```

**Obligatoire** : Si vous incluez ce bloc, vous devez renseigner les variables suivantes :
- `email_small_image`: Chemin vers l'image
- `email_small_image_alt_text`: Texte alternatif pour l'image. S'il ne doit pas y avoir de texte alternatif (pour une image d'illustration uniquement), déclarez la variable comme une chaine vide.
- `email_small_image_details` : Texte détaillant l'image
- `email_small_image_title` : Titre de l'image

**Facultatif** :
- `email_small_image_title_link`: Lien de redirection pour titre cliquable
- `email_small_image_author` : Auteur de l'image
- `email_small_image_date` : Date de l'image
- `email_small_image_duration` : Durée de l'image (quoique cela veuille dire. cf https://gouvernementfr.github.io/dsfr-mail/)

### 13. Bloc "à votre tour"

Le bloc "à votre tour" contient un texte invitant l'utilisateur à interagir. 
Il contient une image.
Il peut contenir un bouton.
Ce bloc n'existe que sur fond bleu.

![Exemples de bloc "à votre tour" sur le template générique de Template de Mail Gouvernemental - DSFR](./images/13-your-turn.png)

Ce bloc peut être inclus dans votre template comme ceci :
```html
{% include "django_dsfr_mail/blocks/19-your-turn.html" %}
```

**Obligatoire** : Si vous incluez ce bloc, vous devez renseigner les variables suivantes :
- `email_your_turn_title`: Titre du bloc
- `email_your_turn_text`: Texte du bloc
- `email_your_turn_image` : Chemin vers l'image
- `email_your_turn_image_alt_text` : Texte alternatif pour l'image. S'il ne doit pas y avoir de texte alternatif (pour une image d'illustration uniquement), déclarez la variable comme une chaine vide.

**Facultatif** :
- `email_your_turn_button_label`: Libelé du bouton
- `email_your_turn_button_link` : Lien de redirection pour le bouton

### 14. Mise en avant

Le bloc de mise en avant existe sur fond bleu ou sur fond gris.

![Exemples de bloc de mise en avant sur le template générique de Template de Mail Gouvernemental - DSFR](./images/14-highlight.png)

Ce bloc peut être inclus dans votre template comme ceci :
```html
<!-- Mise en avant sur fond bleu -->
{% include "django_dsfr_mail/blocks/20-highlight-blue.html" %}

<!-- Mise en avant sur fond gris -->
{% include "django_dsfr_mail/blocks/21-highlight-grey.html" %}
```

**Facultatif** :
- `email_hightlight_title`: Titre de la mise en avant
- `email_hightlight_text` : Texte de la mise en avant

### 15. Bouton

Un bouton peut être intégré pour rediriger vers un contenu.
Un bouton peut être primaire, secondaire ou tertiaire (cf la page du [composant "bouton" du DSFR](https://www.systeme-de-design.gouv.fr/version-courante/fr/composants/bouton)).

![Exemples de boutons sur le template générique de Template de Mail Gouvernemental - DSFR](./images/15-button.png)

Un bouton peut être inclus dans votre template comme ceci :
```html
<!-- Bouton primaire -->
{% include "django_dsfr_mail/blocks/22-button-primary.html" %}

<!-- Bouton secondaire -->
{% include "django_dsfr_mail/blocks/23-button-secondary.html" %}

<!-- Bouton tertiaire -->
{% include "django_dsfr_mail/blocks/24-button-tertiary.html" %}
```

**Obligatoire** : Si vous incluez ce bloc, vous devez renseigner les variables suivantes :
- `email_button_label`: Libelé du bouton
- `email_button_link`: Lien de redirection pour le bouton

### 16. Pied de page

Le bloc de pied de page n'existe qu'en fond blanc.
Il peut être précédé d'un texte explicatif.
Il peut contenir un logo opérateur.

![Exemples de pied de page sur le template générique de Template de Mail Gouvernemental - DSFR](./images/16-footer.png)

Ce bloc peut être inclus dans votre template comme ceci :
```html
{% include "django_dsfr_mail/blocks/25-footer.html" %}
```

**Obligatoire** : Si vous incluez ce bloc, vous devez renseigner les variables suivantes :
- `email_footer_marianne_light`: Chemin vers l'image du logo Marianne en mode clair
- `email_footer_marianne_dark`: Chemin vers l'image du logo Marianne en mode sombre
- `email_footer_alt_text_for_marianne` : Texte alternatif pour l'image de la Marianne
- `email_footer_service` : Nom du site/service

**Facultatif** :
- `email_footer_text`: Texte explicatif précédant le pied de page
- `email_footer_operator_logo` : Chemin vers le logo de l'opérateur
- `email_footer_alt_text_for_operator_logo` : Texte alternatif pour le logo de l'opérateur

### 17. Désabonnement

Ce bloc situé sous le pied de page contient un lien pour se désabonner des emails.

![Exemples de bloc de désabonnement sur le template générique de Template de Mail Gouvernemental - DSFR](./images/17-unsubscribe.png)

Ce bloc peut être inclus dans votre template comme ceci :
```html
{% include "django_dsfr_mail/blocks/26-unsubscribe.html" %}
```

**Obligatoire** : Si vous incluez ce bloc, vous devez renseigner les variables suivantes :
- `email_unsubscribe_link`: Lien vers la page de désabonnement

### 18. Modification d'abonnement

Ce bloc situé sous le pied de page contient un lien pour modifier ses abonnements.

![Exemples de bloc de modification d'abonnement sur le template générique de Template de Mail Gouvernemental - DSFR](./images/18-modify-subscription.png)

Ce bloc peut être inclus dans votre template comme ceci :
```html
{% include "django_dsfr_mail/blocks/27-modify-subscription.html" %}
```

**Obligatoire** : Si vous incluez ce bloc, vous devez renseigner les variables suivantes :
- `email_modify_subscription_link`: Lien vers la page de désabonnement

### 19. Texte sous le pied de page

Vous pouvez intégrer un bloc de texte sous le pied de page.

![Exemples de bloc de texte sous le pied de page sur le template générique de Template de Mail Gouvernemental - DSFR](./images/19-post-footer-text.png)

Ce bloc peut être inclus dans votre template comme ceci :
```html
{% include "django_dsfr_mail/blocks/28-post-footer-text.html" %}
```

**Obligatoire** : Si vous incluez ce bloc, vous devez renseigner les variables suivantes :
- `email_post_footer_text`: Lien vers la page de désabonnement
