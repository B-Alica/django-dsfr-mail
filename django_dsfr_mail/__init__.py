# CONFIGS POUR LE TEMPLATE DE MAIL
# Pour bien comprendre chaque bloc, se référer à https://gouvernementfr.github.io/dsfr-mail/
config = {
    # <head> du fichier html
    "email_header_title": "Email envoyé par l'application",
    #########
    # 1-pre-header.html
    "email_pre_header": None,  # Pré-en-tête
    #########
    # 2-online-version.html
    "email_online_version": None,  # Lien vers la version en ligne du mail
    #########
    # 3-header.html
    # En-tête du mail. Peut avoir un logo opérateur ou non
    "email_marianne_light": "https://fichiers.numerique.gouv.fr/media/item/9ad7777d-b3b5-40d6-ae07-d4468e9a9eee/logo_Mariane.png",  # Chemin vers l'image du logo Marianne en mode clair
    "email_marianne_dark": "https://fichiers.numerique.gouv.fr/media/item/9ad7777d-b3b5-40d6-ae07-d4468e9a9eee/logo_Mariane.png",  # Chemin vers l'image du logo Marianne en mode sombre
    "email_alt_text_for_marianne": "Préfet de la Région Hauts-de-France",  # Texte alternatif pour l'image de la Marianne
    "email_service": "Tactick - DREAL Hauts-de-France",  # Nom du site/service pour l'entête de l'email
    "email_operator_logo": None,  # Chemin vers le logo de l'opérateur, si email_header_with_operator_logo=True
    "email_alt_text_for_operator_logo": None,  # Texte alternatif pour le logo de l'opérateur
    #########
    # 4-yellow-sub-header.html
    # Bloc jaune avec une image et un message textuel, juste sous l'en-tête
    "email_image_under_header": None,  # Chemin pour l'image du bloc jaune avec image sous l'en-tête
    "email_alt_text_image_under_header": None,  # Texte alternatif pour l'image du bloc jaune sous l'en-tête
    "email_image_under_header_message": None,  # Message textuel accompagnant l'image dans le bloc jaune sous l'en-tête
    #########
    # 5-main-title.html
    # Peut avoir une image associée ou non
    "email_title": "Nouveau message",  # Titre principal de l'email
    "email_title_image": None,  # Chemin vers l'image accompagnant le titre, si besoin
    "email_title_alt_text_for_image": None,  # Texte alternatif pour l'image accompagnant le titre
    #########
    # 6-text-before-content.html
    "email_text_before_content": None,  # Bloc de texte précédant le contenu principal du mail
    #########
    # 7-lead.html
    # Chapô de l'email. Peut contenir soit un prénom, nom, titre, fonction, département, soit juste un département
    # Le département est donc obligatoire
    "email_lead": None,  # Chapô du mail
    "email_lead_first_name": None,  # Prénom sous le chapô
    "email_lead_last_name": None,  # Nom de famille sous le chapô
    "email_lead_title": None,  # Titre de la personne sous le chapô
    "email_lead_function": None,  # Fonction de la personne sous le chapô
    "email_lead_department": None,  # Département sous le chapô
    #########
    # 8-section-title-blue.html OU 9-section-title-white.html
    # Peut être sur fond bleu ou blanc, selon vos besoins.
    # Peut s'accompagner d'une accroche ou non
    # Vous pouvez inclure plusieurs sections en renseignant les variables directement
    # dans le tag {% include %}
    # Comme ceci :
    # {% include "blocks/9-section-title-white" with email_section_title="Titre de la section" email_section_title_hook="Texte d'accroche" %}
    "email_section_title": None,  # Titre de section
    "email_section_title_hook": None,  # Accroche sous le titre de la section
    #########
    # 10-part-title-blue.html OU 11-part-title-white.html
    # Peut être sur fond bleu ou blanc, selon vos besoins.
    # Peut s'accompagner d'une accroche ou non
    # Vous pouvez inclure plusieurs parties en renseignant les variables directement
    # dans le tag {% include %} (cf commentaires sur les sections ci-dessus)
    "email_part_title": None,  # Titre de partie
    "email_part_title_hook": None,  # Accroche sous le titre de la partie
    #########
    # 12-text-blue.html OU 13-text-white.html
    # Peut être sur fond bleu ou blanc, selon vos besoins.
    # Vous pouvez inclure plusieurs blocs de texte en renseignant les variables directement
    # dans le tag {% include %} (cf commentaires sur les sections ci-dessus)
    # Le contenu du texte est une string qui peut contenir du HTML.
    # Pour voir comment inclure une liste (par exemple) dans le bloc de texte,
    # recopiez le code html souhaité à partir de https://gouvernementfr.github.io/dsfr-mail/
    "email_text": None,  # Contenu du texte
    #########
    # 14-image-blue.html OU 15-image-white.html
    # Peut être sur fond bleu ou blanc, selon vos besoins.
    # Vous pouvez inclure plusieurs images en renseignant les variables directement
    # dans le tag {% include %} (cf commentaires sur les sections ci-dessus)
    "email_image": None,  # Chemin vers l'image
    "email_image_alt_text": None,  # Texte alternatif pour l'image
    "email_image_description": None,  # Description ou source de l'image
    #########
    # 16-big-image-blue.html OU 17-big-image-white.html
    # Image plus grande
    # Peut être sur fond bleu ou blanc, selon vos besoins.
    # Vous pouvez inclure plusieurs images en renseignant les variables directement
    # dans le tag {% include %} (cf commentaires sur les sections ci-dessus)
    "email_big_image": None,  # Chemin vers l'image
    "email_big_image_alt_text": None,  # Texte alternatif pour l'image
    "email_big_image_description": None,  # Description ou source de l'image
    #########
    # 18-small-image-with-details.html
    # Ce bloc n'existe qu'en fond blanc (cf https://gouvernementfr.github.io/dsfr-mail/)
    # Ce bloc peut avoir un titre cliquable
    "email_small_image": None,  # Chemin vers l'image
    "email_small_image_alt_text": None,  # Texte alternatif pour l'image
    "email_small_image_details": None,  # Texte détaillant l'image
    "email_small_image_title": None,  # Titre de l'image
    "email_small_image_title_link": None,  # Lien de redirection pour titre cliquable
    "email_small_image_author": None,  # Auteur de l'image
    "email_small_image_date": None,  # Date de l'image
    "email_small_image_duration": None,  # Durée de l'image (quoique cela veuille dire. cf https://gouvernementfr.github.io/dsfr-mail/)
    #########
    # 19-your-turn.html
    # Bloc "à votre tour" (cf https://gouvernementfr.github.io/dsfr-mail/)
    # Ce bloc n'existe que sur fond bleu
    # Peut contenir un bouton
    "email_your_turn_title": None,  # Titre du bloc
    "email_your_turn_text": None,  # Texte du bloc
    "email_your_turn_image": None,  # Chemin vers l'image pour ce bloc
    "email_your_turn_image_alt_text": None,  # Texte alternatif pour l'image
    "email_your_turn_button_label": None,  # Libelé du bouton si besoin
    "email_your_turn_button_link": None,  # Lien de redirection pour le bouton
    ##########
    # 20-highlight-blue.html OU 21-highlight-grey.html
    # Bloc de mise en avant
    # Peut avoir un titre et/ou du texte
    "email_hightlight_title": None,  # Titre de la mise en avant
    "email_hightlight_text": None,  # Texte de la mise en avant
    ##########
    # 22-button-primary.html OU 23-button-secondary.html OU 24-button-tertiary.html
    "email_button_label": None,  # Libelé du bouton
    "email_button_link": None,  # Lien de redirection pour le bouton
    #########
    # 25-footer.html
    # Pied du mail
    # Peut contenir un texte le précédant, indiquant pourquoi l'utilisateur
    # reçoit ce mail
    # Peut contenir un logo opérateur
    "email_footer_text": None,  # Texte explicatif précédant le footer
    "email_footer_marianne_light": None,  # Chemin vers l'image du logo Marianne en mode clair
    "email_footer_marianne_dark": None,  # Chemin vers l'image du logo Marianne en mode sombre
    "email_footer_alt_text_for_marianne": None,  # Texte alternatif pour l'image de la Marianne
    "email_footer_service": None,  # Nom du site/service pour l'entête de l'email
    "email_footer_operator_logo": None,  # Chemin vers le logo de l'opérateur, si email_header_with_operator_logo=True
    "email_footer_alt_text_for_operator_logo": None,  # Texte alternatif pour le logo de l'opérateur
    #########
    # 26-unsubscribe.html
    # Lien de désabonnement aux mails
    "email_unsubscribe_link": None,  # Lien de désabonnement
    # 27-modify-subscription.html
    # Lien permettant de modifier ses abonnements
    "email_modify_subscription_link": None,  # Lien pour modifier ses abonnements
    #########
    # 28-post-footer-text.html
    # Texte situé après le pied du mail
    "email_post_footer_text": None,  # Contenu du texte
}
