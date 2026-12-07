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
