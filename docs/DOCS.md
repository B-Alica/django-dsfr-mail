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
    {% include "blocks/3-header.html" %}

    {% include "blocks/9-section-title-white.html" with email_section_title="Titre de la section" email_section_title_hook="Texte d'accroche" %}

    {% include "blocks/25-footer.html" %}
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

    {% include "blocks/3-header.html" %}

    {% include "blocks/9-section-title-white.html" with email_section_title="Titre de la section" email_section_title_hook="Texte d'accroche" %}

    {% include "blocks/25-footer.html" %}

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
