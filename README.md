# django-dsfr-mail

`django-dsfr-mail` est un package Django utilisé pour créer des templates d'email au format DSFR.
Vous pouvez l'utiliser pour créer vos templates, puis les envoyer en tant qu'email de la façon qui vous convient.
Le package est uniquement utilisé pour créer le template, il ne l'envoie pas.
Le package est basé sur le projet [Template de Mail Gouvernemental - DSFR](https://github.com/GouvernementFR/dsfr-mail).

## Quick start

1. Ajoutez `django_dsfr_mail` à vos `INSTALLED_APPS` dans settings.py comme ceci:

```python
INSTALLED_APPS = [
    ...,
    "django_dsfr_mail",
    ...,
]
```

2. Créez vos templates d'email en héritant (`extends`) de `django_dsfr_mail/email-frame.html` comme ceci :

```html
{% extends "django_dsfr_mail/email-frame.html" %}

{% block body %}
    Ici, incluez tous les blocs dont vous avez besoin
{% endblock body %}
```

3. En utilisant le modèle générique de [Template de Mail Gouvernemental - DSFR](https://gouvernementfr.github.io/dsfr-mail/) comme exemple, remplissez le `{% block body %}` de votre template avec les blocs souhaités.
Le fichier docs/DOCS.md explique comment utiliser chaque bloc.
Par exemple :

```html
{% extends "django_dsfr_mail/email-frame.html" %}

{% block body %}
    {% include "django_dsfr_mail/blocks/3-header.html" %}

    {% include "django_dsfr_mail/blocks/12-text-blue.html" %}

    {% include "django_dsfr_mail/blocks/25-footer.html" %}
{% endblock body %}
```

Les différents "blocs" à inclure dans vos templates ont été numérotés selon l'ordre dans lequel ils apparaissent dans le modèle générique de [Template de Mail Gouvernemental - DSFR](https://gouvernementfr.github.io/dsfr-mail/).


## Licence et droit d'utilisation

L'utilisation de cette librairie est soumise aux règles d'utilisation du DSFR :
Le contenu de ce projet est placé sous licence MIT License. Voir [LICENSE.md](https://github.com/GouvernementFR/dsfr/blob/main/LICENSE.md).

#### ⚠️ Utilisation interdite en dehors des sites Internet de l'État

>Il est formellement interdit à tout autre acteur d’utiliser le Système de Design de l’État. Le Système de Design de l’État représente l’identité numérique de l’État. En cas d’usage à des fins trompeuses ou frauduleuses, l'État se réserve le droit d’entreprendre les actions nécessaires pour y mettre un terme.

Voir les [conditions générales d'utilisation](https://github.com/GouvernementFR/dsfr/blob/main/doc/legal/cgu.md).

#### ⚠️ Prohibited Use Outside Government Websites

>This Design System is only meant to be used by official French public services' websites and apps. Its main purpose is to make it easy to identify governmental websites for citizens. See terms.
