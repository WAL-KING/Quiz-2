import random
import threading
from telebot import TeleBot, types
from datetime import datetime, timedelta
import time

API_TOKEN = '7479786893:AAE50ohnTXNINAqp5bYduHgSe3H93S2F8ww'
bot = TeleBot(API_TOKEN)

# Variables globales
players = {}
quiz_players = {}
quiz_started = False
questions_asked = 0
asked_questions = set()
current_question = {}
answered_users = {}
max_questions = 20
question_history = {}
question_timers = {}

quiz_questions = [
    {
        "question": "Quel est le nom complet du jutsu de téléportation utilisé par Minato Namikaze ?",
        "choices": ["Hiraishin no Jutsu", "Rasengan", "Shiki Fujin", "Kage Bunshin no Jutsu"],
        "correct_answer": "Hiraishin no Jutsu"
    },
    {
        "question": "Quel est le clan d'origine de Neji Hyuga ?",
        "choices": ["Uchiha", "Hyuga", "Nara", "Inuzuka"],
        "correct_answer": "Hyuga"
    },
    {
        "question": "Qui tue Hiruzen Sarutobi, le 3e Hokage ?",
        "choices": ["Itachi Uchiwa", "Orochimaru", "Pain", "Madara Uchiwa"],
        "correct_answer": "Orochimaru"
    },
    {
        "question": "Quelle est la capacité principale du Mangekyō Sharingan d’Itachi ?",
        "choices": ["Amaterasu", "Susanoo", "Kamui", "Byakugou"],
        "correct_answer": "Amaterasu"
    },
    {
        "question": "Quelle bête à queue est scellée dans Gaara ?",
        "choices": ["Kurama", "Shukaku", "Matatabi", "Isobu"],
        "correct_answer": "Shukaku"
    },
    {
        "question": "Comment s'appelle le père de Kakashi Hatake ?",
        "choices": ["Sakumo Hatake", "Fugaku Hatake", "Minato Namikaze", "Jiraiya"],
        "correct_answer": "Sakumo Hatake"
    },
    {
        "question": "Quel est le nom du démon renard à neuf queues ?",
        "choices": ["Gyuki", "Shukaku", "Kurama", "Chomei"],
        "correct_answer": "Kurama"
    },
    {
        "question": "Quel est le vrai nom de Tobi ?",
        "choices": ["Madara Uchiwa", "Obito Uchiwa", "Zetsu Noir", "Kabuto Yakushi"],
        "correct_answer": "Obito Uchiwa"
    },
    {
        "question": "Qui a tué Asuma Sarutobi ?",
        "choices": ["Itachi", "Hidan", "Kisame", "Kakuzu"],
        "correct_answer": "Hidan"
    },
    {
        "question": "Quelle est la spécialité du clan Nara ?",
        "choices": ["Contrôle des ombres", "Manipulation de sable", "Illusions", "Clonage"],
        "correct_answer": "Contrôle des ombres"
    },
    {
        "question": "Quel ninja est connu comme 'le Génie des Uchiwa' ?",
        "choices": ["Sasuke", "Itachi", "Madara", "Shisui"],
        "correct_answer": "Itachi"
    },
    {
        "question": "Quel est le nom du créateur du Rasengan ?",
        "choices": ["Jiraiya", "Minato", "Naruto", "Tobirama"],
        "correct_answer": "Minato"
    },
    {
        "question": "Quel était le rêve de Naruto ?",
        "choices": ["Être le plus fort", "Être Hokage", "Vaincre Sasuke", "Trouver ses parents"],
        "correct_answer": "Être Hokage"
    },
    {
        "question": "Quel bijû possède 8 queues ?",
        "choices": ["Kurama", "Gyuki", "Chomei", "Isobu"],
        "correct_answer": "Gyuki"
    },
    {
        "question": "Comment s'appelle le père de Naruto ?",
        "choices": ["Kushina", "Jiraiya", "Minato", "Hiruzen"],
        "correct_answer": "Minato"
    },
    {
        "question": "Quelle organisation porte des manteaux noirs à nuages rouges ?",
        "choices": ["ANBU", "Akatsuki", "Oto", "Root"],
        "correct_answer": "Akatsuki"
    },
    {
        "question": "Quel est le Kekkei Genkai du clan Uchiwa ?",
        "choices": ["Byakugan", "Rinnegan", "Sharingan", "Tenseigan"],
        "correct_answer": "Sharingan"
    },
    {
        "question": "Qui est le chef de l’équipe 7 au début ?",
        "choices": ["Iruka", "Asuma", "Kakashi", "Yamato"],
        "correct_answer": "Kakashi"
    },
    {
        "question": "Quel est le vrai but de l’Akatsuki selon Nagato ?",
        "choices": ["Récolter les bijûs", "Créer une paix par la peur", "Dominer le monde", "Tuer les Hokage"],
        "correct_answer": "Créer une paix par la peur"
    },
    {
        "question": "Quel est le nom de la technique interdite de Rock Lee ?",
        "choices": ["Chidori", "Ouverture des Portes", "Byakugan", "Rasengan"],
        "correct_answer": "Ouverture des Portes"
    },
    {
        "question": "Quel est le vrai nom de Pain ?",
        "choices": ["Yahiko", "Nagato", "Konan", "Jiraiya"],
        "correct_answer": "Nagato"
    },
    {
        "question": "Quel Hokage a créé les clones d’ombre ?",
        "choices": ["Hashirama", "Tobirama", "Hiruzen", "Minato"],
        "correct_answer": "Tobirama"
    },
    {
        "question": "Quel est le nom du mode que Naruto atteint grâce à Kurama ?",
        "choices": ["Mode Sennin", "Mode Bijû", "Mode Sage des Six Chemins", "Mode de Kurama"],
        "correct_answer": "Mode Bijû"
    },
    {
        "question": "Qui tue Itachi Uchiwa ?",
        "choices": ["Kakashi", "Sasuke", "Naruto", "Pain"],
        "correct_answer": "Sasuke"
    },
    {
        "question": "Quel est le nom du frère de Sasuke ?",
        "choices": ["Shisui", "Madara", "Itachi", "Fugaku"],
        "correct_answer": "Itachi"
    },
    {
        "question": "Quelle est la capacité spéciale du Byakugan ?",
        "choices": ["Contrôle des ombres", "Vision à 360°", "Illusions", "Téléportation"],
        "correct_answer": "Vision à 360°"
    },
    {
        "question": "Quel est le nom du plus puissant jutsu de Naruto ?",
        "choices": ["Rasengan", "Fūton: Rasen Shuriken", "Chidori", "Bijûdama"],
        "correct_answer": "Fūton: Rasen Shuriken"
    },
    {
        "question": "Qui a entraîné Naruto pour maîtriser le Rasenshuriken ?",
        "choices": ["Kakashi", "Yamato", "Jiraiya", "Kurenai"],
        "correct_answer": "Yamato"
    },
    {
        "question": "Quel est le nom du village de Naruto ?",
        "choices": ["Suna", "Kiri", "Konoha", "Iwa"],
        "correct_answer": "Konoha"
    },
    {
        "question": "Quel est le vrai nom de l’organisation 'Root' ?",
        "choices": ["Ne", "Danzo", "Anbu Black Ops", "Section Ombre"],
        "correct_answer": "Ne"
    },
    {
        "question": "Qui est la mère de Naruto ?",
        "choices": ["Hinata", "Tsunade", "Kushina", "Konan"],
        "correct_answer": "Kushina"
    },
    {
        "question": "Qui est le sensei de Shikamaru ?",
        "choices": ["Kurenai", "Kakashi", "Asuma", "Gai"],
        "correct_answer": "Asuma"
    },
    {
        "question": "Qui possède le Rinnegan à l’origine ?",
        "choices": ["Naruto", "Sasuke", "Hagoromo", "Nagato"],
        "correct_answer": "Hagoromo"
    },
    {
        "question": "Quel bijû a été scellé dans Rin ?",
        "choices": ["Kurama", "Isobu", "Shukaku", "Matatabi"],
        "correct_answer": "Isobu"
    },
    {
        "question": "Quel membre d’Akatsuki utilise un requin comme invocation ?",
        "choices": ["Sasori", "Itachi", "Deidara", "Kisame"],
        "correct_answer": "Kisame"
    },
    {
        "question": "Quelle est la première invocation de Naruto ?",
        "choices": ["Gamakichi", "Gamabunta", "Kuchiyose: Grenouille", "Pakkun"],
        "correct_answer": "Gamabunta"
    },
    {
        "question": "Quel est le nom du clan de Kiba ?",
        "choices": ["Inuzuka", "Aburame", "Yamanaka", "Uchiwa"],
        "correct_answer": "Inuzuka"
    },
    {
        "question": "Qui tue Danzo ?",
        "choices": ["Naruto", "Sasuke", "Itachi", "Killer Bee"],
        "correct_answer": "Sasuke"
    },
    {
        "question": "Quel est le jutsu signature de Kakashi ?",
        "choices": ["Chidori", "Kamui", "Raikiri", "Sharingan"],
        "correct_answer": "Raikiri"
    },
    {
        "question": "Comment s'appelle l’épée de Zabuza ?",
        "choices": ["Kubikiribōchō", "Samehada", "Kusanagi", "Hiramekarei"],
        "correct_answer": "Kubikiribōchō"
    },
    {
        "question": "Quel ninja possède des insectes dans son corps ?",
        "choices": ["Kankuro", "Shino", "Neji", "Sai"],
        "correct_answer": "Shino"
    },
    {
        "question": "Quelle est la particularité du mode Sennin ?",
        "choices": ["Contrôle des éléments", "Fusion avec la nature", "Création de clones", "Transformation en bijû"],
        "correct_answer": "Fusion avec la nature"
    },
    {
        "question": "Qui est le sensei de l’équipe de Neji, Tenten et Lee ?",
        "choices": ["Asuma", "Kurenai", "Gai", "Kakashi"],
        "correct_answer": "Gai"
    },
    {
        "question": "Quel est le nom de la sœur de Killer Bee ?",
        "choices": ["Karin", "Samui", "Yugito", "Il n’en a pas"],
        "correct_answer": "Il n’en a pas"
    },
    {
        "question": "Qui est le dernier jinchūriki en vie à la fin de la guerre ?",
        "choices": ["Killer Bee", "Naruto", "Gaara", "Yugito"],
        "correct_answer": "Naruto"
    },
    {
        "question": "Qui est le deuxième Hokage ?",
        "choices": ["Hashirama", "Tobirama", "Hiruzen", "Minato"],
        "correct_answer": "Tobirama"
    },
    {
        "question": "Quel est le nom de la technique de scellement utilisée par le 4e Hokage ?",
        "choices": ["Shiki Fujin", "Fūinjutsu: Reaper Death Seal", "Fūka Hōin", "Shikokumujin"],
        "correct_answer": "Shiki Fujin"
    },
    {
        "question": "Quel est le nom complet du protagoniste de Blue Exorcist ?",
        "choices": ["Yukio Okumura", "Rin Okumura", "Shiro Fujimoto", "Mephisto Pheles"],
        "correct_answer": "Rin Okumura"
    },
    {
        "question": "Qui est le père adoptif de Rin et Yukio ?",
        "choices": ["Shura Kirigakure", "Shiro Fujimoto", "Mephisto Pheles", "Satan"],
        "correct_answer": "Shiro Fujimoto"
    },
    {
        "question": "Quelle est la véritable identité de Rin Okumura ?",
        "choices": ["Un démon mineur", "Le fils de Satan", "Un exorciste ordinaire", "Un clone de Mephisto"],
        "correct_answer": "Le fils de Satan"
    },
    {
        "question": "Quel type d’arme Rin utilise-t-il pour libérer son pouvoir démoniaque ?",
        "choices": ["Une lance", "Une épée", "Un katana", "Un pistolet"],
        "correct_answer": "Un katana"
    },
    {
        "question": "Comment s'appelle le katana de Rin ?",
        "choices": ["Kurikara", "Koumaken", "Kegare", "Shura"],
        "correct_answer": "Kurikara"
    },
    {
        "question": "Quelle est la fonction de Mephisto Pheles dans l’Ordre ?",
        "choices": ["Exorciste débutant", "Professeur", "Directeur de l’Académie", "Chevalier d’or"],
        "correct_answer": "Directeur de l’Académie"
    },
    {
        "question": "Quel est le nom complet de Mephisto ?",
        "choices": ["Johann Faust V", "Amaimon", "Samael", "Lúcifer Pheles"],
        "correct_answer": "Johann Faust V"
    },
    {
        "question": "Qui est le frère cadet de Rin ?",
        "choices": ["Mephisto", "Yukio", "Amaimon", "Shima"],
        "correct_answer": "Yukio"
    },
    {
        "question": "Quel est le grade d’exorciste que Yukio détient au début de la série ?",
        "choices": ["Page", "Aria", "Dragoon", "Exorciste de première classe"],
        "correct_answer": "Exorciste de première classe"
    },
    {
        "question": "Quel personnage est spécialisé dans les incantations ?",
        "choices": ["Konekomaru", "Renzou", "Izumo", "Shiemi"],
        "correct_answer": "Izumo"
    },
    {
        "question": "Qui est le démon du vent, frère d’un autre Roi Démon ?",
        "choices": ["Satan", "Amaimon", "Azazel", "Lucifer"],
        "correct_answer": "Amaimon"
    },
    {
        "question": "Comment s’appelle l’ordre auquel appartiennent les exorcistes ?",
        "choices": ["L’Ordre de la Vérité", "Les Chevaliers de la Croix Vraie", "La Sainte Église", "L’Organisation Impure"],
        "correct_answer": "Les Chevaliers de la Croix Vraie"
    },
    {
        "question": "Quel est le rôle de Shura Kirigakure dans l’organisation ?",
        "choices": ["Professeur", "Espionne", "Inspectrice", "Chevalier supérieur"],
        "correct_answer": "Inspectrice"
    },
    {
        "question": "Quel démon majeur cause la mort de Shiro Fujimoto ?",
        "choices": ["Lucifer", "Satan", "Amaimon", "Belial"],
        "correct_answer": "Satan"
    },
    {
        "question": "Qui est Shiemi Moriyama ?",
        "choices": ["Une démoniste", "Une invocatrice", "Une médecin", "Une instructrice"],
        "correct_answer": "Une invocatrice"
    },
    {
        "question": "Quel esprit accompagne Shiemi ?",
        "choices": ["Kuro", "Nee", "Ginkaku", "Uriel"],
        "correct_answer": "Nee"
    },
    {
        "question": "Qui est Kuro ?",
        "choices": ["Un démon renard", "Un chat démoniaque", "Une invocation de Yukio", "Un familier de Lucifer"],
        "correct_answer": "Un chat démoniaque"
    },
    {
        "question": "Quelle est la race de Mephisto ?",
        "choices": ["Demi-dieu", "Humain", "Démon", "Esprit élémentaire"],
        "correct_answer": "Démon"
    },
    {
        "question": "Quel est le rôle de Konekomaru ?",
        "choices": ["Page", "Aria", "Dragoon", "Médecin"],
        "correct_answer": "Aria"
    },
    {
        "question": "Quel élève est issu d’un temple bouddhiste ?",
        "choices": ["Renzou", "Konekomaru", "Suguro", "Yukio"],
        "correct_answer": "Suguro"
    },
    {
        "question": "Qui est le traître de l’Académie dans l’arc de l’Impureté ?",
        "choices": ["Izumo", "Shiemi", "Renzou", "Suguro"],
        "correct_answer": "Renzou"
    },
    {
        "question": "Quel roi démon est surnommé 'Roi de l'Impureté' ?",
        "choices": ["Lucifer", "Satan", "Azazel", "Impure King"],
        "correct_answer": "Impure King"
    },
    {
        "question": "Dans quelle ville se déroule la plupart de l’intrigue ?",
        "choices": ["Tokyo", "Kyoto", "Okinojima", "Gehena"],
        "correct_answer": "Tokyo"
    },
    {
        "question": "Quelle est la double nature de Yukio révélée plus tard ?",
        "choices": ["Démon et exorciste", "Hybride ange", "Pur démon", "Aucune"],
        "correct_answer": "Démon et exorciste"
    },
    {
        "question": "Quelle est la couleur des flammes démoniaques de Rin ?",
        "choices": ["Rouge", "Bleu", "Noir", "Blanche"],
        "correct_answer": "Bleu"
    },
    {
        "question": "Qui scelle les pouvoirs de Rin dans son épée ?",
        "choices": ["Satan", "Shiro Fujimoto", "Mephisto", "Lucifer"],
        "correct_answer": "Shiro Fujimoto"
    },
    {
        "question": "Quel est le nom du monde démoniaque ?",
        "choices": ["Assiah", "Gehena", "Purgatoire", "Tenebris"],
        "correct_answer": "Gehena"
    },
    {
        "question": "Quel est le nom du monde des humains ?",
        "choices": ["Gehena", "Assiah", "Terra", "Ningenkai"],
        "correct_answer": "Assiah"
    },
    {
        "question": "Quel est le pouvoir démoniaque de Yukio ?",
        "choices": ["Illusion", "Flammes bleues", "Éclairs", "Invocation"],
        "correct_answer": "Flammes bleues"
    },
    {
        "question": "Quelle créature est Nee, l’invocation de Shiemi ?",
        "choices": ["Esprit de la nature", "Fée", "Démon des plantes", "Esprit de jardin"],
        "correct_answer": "Esprit de la nature"
    },
    {
        "question": "Comment s'appelle le grand temple de Suguro ?",
        "choices": ["Temple Myoda", "Temple Kyoto", "Temple du Sud", "Temple Fujiwara"],
        "correct_answer": "Temple Myoda"
    },
    {
        "question": "Quelle est la principale faiblesse des exorcistes contre les démons majeurs ?",
        "choices": ["Manque de foi", "Manque de pouvoir spirituel", "Absence de pacte", "Peur"],
        "correct_answer": "Manque de pouvoir spirituel"
    },
    {
        "question": "Quel est le nom du père biologique de Rin et Yukio ?",
        "choices": ["Shiro", "Lucifer", "Satan", "Amaimon"],
        "correct_answer": "Satan"
    },
    {
        "question": "Quelle organisation veut fusionner Assiah et Gehena ?",
        "choices": ["Les Illuminati", "L’Église Noire", "Le Culte de Satan", "Le Cercle d’argent"],
        "correct_answer": "Les Illuminati"
    },
    {
        "question": "Qui est le chef des Illuminati ?",
        "choices": ["Mephisto", "Lucifer", "Ernst", "Shiro"],
        "correct_answer": "Lucifer"
    },
    {
        "question": "Quelle est la mission principale des exorcistes ?",
        "choices": ["Entraîner les démons", "Protéger les démons", "Éliminer les démons", "Éduquer les humains"],
        "correct_answer": "Éliminer les démons"
    },
    {
        "question": "Quel est le lien entre Mephisto et Rin ?",
        "choices": ["Il est son oncle", "Il est son professeur", "Il est son geôlier", "Il est son frère"],
        "correct_answer": "Il est son geôlier"
    },
    {
        "question": "Quel est le nom du rituel utilisé pour sceller les puissants démons ?",
        "choices": ["Fuda", "Aria", "Clé de Salomon", "Rituel de purification"],
        "correct_answer": "Clé de Salomon"
    },
    {
        "question": "Que représente le symbole sur l'épée de Rin ?",
        "choices": ["Croix sacrée", "Sceau démoniaque", "Emblème du Vatican", "Blason de Satan"],
        "correct_answer": "Sceau démoniaque"
    },
    {
        "question": "Quel est le rôle de Lewin Light dans l’anime ?",
        "choices": ["Médecin", "Scientifique", "Démoniste", "Instructeur"],
        "correct_answer": "Scientifique"
    },
    {
        "question": "Quel personnage est lié à la tragédie du passé d’Izumo ?",
        "choices": ["Sa mère", "Amaimon", "Lucifer", "Nee"],
        "correct_answer": "Sa mère"
    },
    {
        "question": "Quel est le rôle principal de Rin dans le groupe d’exorcistes ?",
        "choices": ["Soigneur", "Combat rapproché", "Support magique", "Éclaireur"],
        "correct_answer": "Combat rapproché"
    },
    {
        "question": "Quelle est la plus grande peur de Yukio ?",
        "choices": ["Devenir démon", "Perdre Rin", "Être faible", "Être rejeté"],
        "correct_answer": "Devenir démon"
    },
    {
        "question": "Que veut dire 'Ao no Exorcist' ?",
        "choices": ["Exorciste démoniaque", "L'exorciste noir", "L'exorciste bleu", "Exorciste du feu"],
        "correct_answer": "L'exorciste bleu"
    },
    {
        "question": "Comment s’appelle l’unité secrète d’élite de l’ordre ?",
        "choices": ["Paladins", "Arbitres", "Crimson Guard", "Templiers"],
        "correct_answer": "Paladins"
    },
    {
        "question": "Quelle est la couleur des yeux de Rin quand il active son pouvoir ?",
        "choices": ["Rouge", "Bleu", "Jaune", "Violet"],
        "correct_answer": "Bleu"
    },
    {
        "question": "Qui est la figure paternelle que Rin respecte le plus ?",
        "choices": ["Satan", "Yukio", "Shiro", "Mephisto"],
        "correct_answer": "Shiro"
    },
    {
        "question": "Qui tue Freezer sur Namek dans Dragon Ball Z ?",
        "choices": ["Goku", "Vegeta", "Trunks", "Il ne meurt pas"],
        "correct_answer": "Il ne meurt pas"
    },
    {
        "question": "Quel est le nom de la transformation de Gohan contre Cell ?",
        "choices": ["Super Saiyan", "Super Saiyan 2", "Ultra Instinct", "Great Saiyaman"],
        "correct_answer": "Super Saiyan 2"
    },
    {
        "question": "Quelle est la planète d’origine des Saiyans ?",
        "choices": ["Terre", "Namek", "Vampa", "Végéta"],
        "correct_answer": "Végéta"
    },
    {
        "question": "Qui est le créateur des Dragon Balls sur Namek ?",
        "choices": ["Kami-sama", "Dende", "Guru", "Piccolo"],
        "correct_answer": "Guru"
    },
    {
        "question": "Quel est le nom de l'attaque signature de Vegeta ?",
        "choices": ["Kamehameha", "Big Bang Attack", "Final Flash", "Galick Gun"],
        "correct_answer": "Galick Gun"
    },
    {
        "question": "Comment s'appelle le frère de Goku ?",
        "choices": ["Nappa", "Raditz", "Turles", "Bardock"],
        "correct_answer": "Raditz"
    },
    {
        "question": "Qui absorbe Gotenks dans l’arc Buu ?",
        "choices": ["Majin Buu", "Super Buu", "Kid Buu", "Babidi"],
        "correct_answer": "Super Buu"
    },
    {
        "question": "Qui tue Cell ?",
        "choices": ["Vegeta", "Gohan", "Goku", "Trunks"],
        "correct_answer": "Gohan"
    },
    {
        "question": "Quel est le nom de la fusion entre Goku et Vegeta avec les Potaras ?",
        "choices": ["Vegito", "Gogeta", "Kakarotgeta", "Potaruto"],
        "correct_answer": "Vegito"
    },
    {
        "question": "Qui est Beerus ?",
        "choices": ["Un Saiyan", "Le Dieu de la destruction", "Un ange", "Un démon"],
        "correct_answer": "Le Dieu de la destruction"
    },
    {
        "question": "Quelle technique Goku apprend à utiliser dans le Tournoi du Pouvoir ?",
        "choices": ["Final Flash", "Kaioken", "Ultra Instinct", "Destruction"],
        "correct_answer": "Ultra Instinct"
    },
    {
        "question": "Comment s'appelle l'ange qui accompagne Beerus ?",
        "choices": ["Whis", "Vados", "Mojito", "Merus"],
        "correct_answer": "Whis"
    },
    {
        "question": "Qui est le roi de tous les univers dans Dragon Ball Super ?",
        "choices": ["Beerus", "Zeno", "Grand Prêtre", "Jiren"],
        "correct_answer": "Zeno"
    },
    {
        "question": "Quel guerrier de l'univers 11 affronte Goku dans le Tournoi du Pouvoir ?",
        "choices": ["Toppo", "Dyspo", "Jiren", "Kefla"],
        "correct_answer": "Jiren"
    },
    {
        "question": "Comment s'appelle la fusion entre Caulifla et Kale ?",
        "choices": ["Kafla", "Kefla", "Kaile", "Cala"],
        "correct_answer": "Kefla"
    },
    {
        "question": "Quel est le nom de la forme divine de Goku rouge ?",
        "choices": ["Super Saiyan Blue", "Super Saiyan God", "Ultra Instinct", "Saiyan Rouge"],
        "correct_answer": "Super Saiyan God"
    },
    {
        "question": "Qui est le fils de Vegeta ?",
        "choices": ["Gohan", "Trunks", "Goten", "Broly"],
        "correct_answer": "Trunks"
    },
    {
        "question": "Quel est le nom du père de Goku ?",
        "choices": ["Raditz", "Bardock", "Tora", "Paragus"],
        "correct_answer": "Bardock"
    },
    {
        "question": "Qui est le clone maléfique de Goku dans Dragon Ball Super ?",
        "choices": ["Turles", "Black Goku", "Zamasu", "Cumber"],
        "correct_answer": "Black Goku"
    },
    {
        "question": "Quelle est la fusion de Zamasu et Black Goku ?",
        "choices": ["Zamasu Noir", "Fusion Zamasu", "Gofused", "Dark Goku"],
        "correct_answer": "Fusion Zamasu"
    },
    {
        "question": "Quelle attaque Vegeta utilise contre Toppo Dieu de la destruction ?",
        "choices": ["Final Explosion", "Big Bang Attack", "Galick Gun", "Hakai"],
        "correct_answer": "Final Explosion"
    },
    {
        "question": "Quel est le nom du mentor de Whis ?",
        "choices": ["Zeno", "Grand Prêtre", "Beerus", "Daishinkan"],
        "correct_answer": "Grand Prêtre"
    },
    {
        "question": "Quel est le nom du film où Broly apparaît dans le canon de Super ?",
        "choices": ["Dragon Ball Super: Broly", "Broly le légendaire", "La revanche de Broly", "DBZ: Broly"],
        "correct_answer": "Dragon Ball Super: Broly"
    },
    {
        "question": "Qui est Pan ?",
        "choices": ["La fille de Goku", "La fille de Gohan", "La sœur de Goten", "La femme de Trunks"],
        "correct_answer": "La fille de Gohan"
    },
    {
        "question": "Quelle organisation crée Cell ?",
        "choices": ["Red Ribbon", "Capsule Corp", "Patrouille Galactique", "Saiyan Elite"],
        "correct_answer": "Red Ribbon"
    },
    {
        "question": "Quel est le nom du robot antagoniste principal dans le film Super Hero ?",
        "choices": ["Cell Max", "Alpha", "Android 21", "Omega Cell"],
        "correct_answer": "Cell Max"
    },
    {
        "question": "Quelle nouvelle transformation Gohan utilise-t-il dans le film Super Hero ?",
        "choices": ["Ultimate Gohan", "Beast Gohan", "God Gohan", "Omega Gohan"],
        "correct_answer": "Beast Gohan"
    },
    {
        "question": "Dans Dragon Ball Daima, que devient Goku ?",
        "choices": ["Plus vieux", "Transformé en enfant", "Fusionné avec Vegeta", "Il meurt"],
        "correct_answer": "Transformé en enfant"
    },
    {
        "question": "Qui est responsable de la transformation en enfants dans Daima ?",
        "choices": ["Zeno", "Une entité inconnue", "Pilaf", "Dende"],
        "correct_answer": "Une entité inconnue"
    },
    {
        "question": "Dans DBZ, comment s’appelle l’attaque signature de Goku ?",
        "choices": ["Kikoho", "Kamehameha", "Big Bang", "Galick Gun"],
        "correct_answer": "Kamehameha"
    },
    {
        "question": "Qui entraîne Goku après sa mort contre Raditz ?",
        "choices": ["Roshi", "Kaio du Nord", "Kami", "Yardrats"],
        "correct_answer": "Kaio du Nord"
    },
    {
        "question": "Quel personnage apprend la téléportation instantanée à Goku ?",
        "choices": ["Kaio", "Kami", "Les Yardrats", "Whis"],
        "correct_answer": "Les Yardrats"
    },
    {
        "question": "Comment s’appelle la transformation divine bleue ?",
        "choices": ["Super Saiyan Blue", "Super Saiyan God", "Ultra Instinct", "Saiyan Divin"],
        "correct_answer": "Super Saiyan Blue"
    },
    {
        "question": "Qui est le rival principal de Goku dans Dragon Ball Z ?",
        "choices": ["Frieza", "Vegeta", "Cell", "Buu"],
        "correct_answer": "Vegeta"
    },
    {
        "question": "Qui est le chef du commando Ginyu ?",
        "choices": ["Recoome", "Burter", "Ginyu", "Jeice"],
        "correct_answer": "Ginyu"
    },
    {
        "question": "Quel est le souhait final utilisé pour ressusciter tout le monde après Cell ?",
        "choices": ["Avec les Dragon Balls de Namek", "Avec Porunga", "Avec Shenron", "Il n'y en a pas"],
        "correct_answer": "Avec Porunga"
    },
    {
        "question": "Comment s'appelle la fusion danse entre Goku et Vegeta ?",
        "choices": ["Gogeta", "Vegito", "Goteta", "Gojita"],
        "correct_answer": "Gogeta"
    },
    {
        "question": "Qui entraîne Gohan dans l’hyperbolic time chamber ?",
        "choices": ["Goku", "Piccolo", "Vegeta", "Yamcha"],
        "correct_answer": "Goku"
    },
    {
        "question": "Qui est le plus fort des anges ?",
        "choices": ["Zeno", "Grand Prêtre", "Whis", "Mojito"],
        "correct_answer": "Grand Prêtre"
    },
    {
        "question": "Quel est le nom du chien dans Dragon Ball Daima ?",
        "choices": ["Icarus", "Bee", "Inconnu pour l’instant", "Koro"],
        "correct_answer": "Inconnu pour l’instant"
    },
    {
        "question": "Qui est la mère de Gohan ?",
        "choices": ["Bulma", "Chi-Chi", "Videl", "Pan"],
        "correct_answer": "Chi-Chi"
    },
    {
        "question": "Dans Super, qui est l’ami extraterrestre de Goku enfant dans l’épisode spécial ?",
        "choices": ["Monaka", "Jaco", "Hit", "Zuno"],
        "correct_answer": "Monaka"
    },
    {
        "question": "Quel Dieu de la destruction est jumeau de Beerus ?",
        "choices": ["Champa", "Vados", "Sidra", "Belmod"],
        "correct_answer": "Champa"
    },
    {
        "question": "Quelle transformation Broly utilise-t-il dans le film canon ?",
        "choices": ["Super Saiyan Légendaire", "Super Saiyan Full Power", "Super Saiyan God", "Ultra Broly"],
        "correct_answer": "Super Saiyan Full Power"
    },
    {
        "question": "Quel est le nom du robot qui aide Pan à s'entraîner dans Super Hero ?",
        "choices": ["Alpha", "Gamma 1", "Gamma 2", "Omega X"],
        "correct_answer": "Gamma 2"
    },
    {
        "question": "Qui prend la relève de Dieu de la Terre après Kami ?",
        "choices": ["Piccolo", "Dende", "Mr. Popo", "Gohan"],
        "correct_answer": "Dende"
    },
    {
        "question": "Qui est la mère de Trunks ?",
        "choices": ["Chi-Chi", "Videl", "Lunch", "Bulma"],
        "correct_answer": "Bulma"
    },
    {
        "question": "Quel est le nom complet du capitaine des Chapeaux de paille ?",
        "choices": ["Monkey D. Luffy", "Portgas D. Luffy", "Gol D. Luffy", "Roronoa Luffy"],
        "correct_answer": "Monkey D. Luffy"
    },
    {
        "question": "Quel est le nom du sabreur de l’équipage ?",
        "choices": ["Sanji", "Jinbe", "Zoro", "Franky"],
        "correct_answer": "Zoro"
    },
    {
        "question": "Quel est le fruit du démon de Luffy ?",
        "choices": ["Gomu Gomu no Mi", "Hito Hito no Mi", "Gura Gura no Mi", "Mera Mera no Mi"],
        "correct_answer": "Gomu Gomu no Mi"
    },
    {
        "question": "Quel est le vrai nom du Gomu Gomu no Mi révélé à Wano ?",
        "choices": ["Mochi Mochi no Mi", "Nika Nika no Mi", "Hito Hito no Mi modèle Nika", "Kami Kami no Mi"],
        "correct_answer": "Hito Hito no Mi modèle Nika"
    },
    {
        "question": "Qui est l’Empereur que Luffy affronte à Onigashima ?",
        "choices": ["Big Mom", "Kaido", "Shanks", "Barbe Noire"],
        "correct_answer": "Kaido"
    },
    {
        "question": "Quel est le nom du royaume scientifique dirigé par Vegapunk ?",
        "choices": ["Egghead", "Ohara", "Baltigo", "Punk Hazard"],
        "correct_answer": "Egghead"
    },
    {
        "question": "Quel personnage possède le fruit de la lumière (Pika Pika no Mi) ?",
        "choices": ["Aokiji", "Kizaru", "Akainu", "Fujitora"],
        "correct_answer": "Kizaru"
    },
    {
        "question": "Qui est la vice-capitaine des révolutionnaires ?",
        "choices": ["Ivankov", "Sabo", "Dragon", "Koala"],
        "correct_answer": "Sabo"
    },
    {
        "question": "Quel est le nom du fruit de Trafalgar Law ?",
        "choices": ["Ope Ope no Mi", "Doku Doku no Mi", "Bari Bari no Mi", "Gura Gura no Mi"],
        "correct_answer": "Ope Ope no Mi"
    },
    {
        "question": "Quel est le rêve de Nico Robin ?",
        "choices": ["Trouver le One Piece", "Devenir la meilleure archéologue", "Faire revivre Ohara", "Découvrir la véritable histoire"],
        "correct_answer": "Découvrir la véritable histoire"
    },
    {
        "question": "Quel est le nom du scientifique renommé dans l'arc Egghead ?",
        "choices": ["Judge", "Caesar", "Vegapunk", "Queen"],
        "correct_answer": "Vegapunk"
    },
    {
        "question": "Quel personnage a hérité du Mera Mera no Mi ?",
        "choices": ["Sabo", "Luffy", "Ace", "Koala"],
        "correct_answer": "Sabo"
    },
    {
        "question": "Qui tue Ace à Marineford ?",
        "choices": ["Kizaru", "Sengoku", "Barbe Noire", "Akainu"],
        "correct_answer": "Akainu"
    },
    {
        "question": "Quelle organisation représente le gouvernement mondial ?",
        "choices": ["Baroque Works", "CP0", "Marine", "Révolutionnaires"],
        "correct_answer": "CP0"
    },
    {
        "question": "Comment s’appelle la race ancienne dont fait partie King ?",
        "choices": ["Géants", "Lunarias", "Skypieans", "Onis"],
        "correct_answer": "Lunarias"
    },
    {
        "question": "Qui est le bras droit de Kaido ?",
        "choices": ["Queen", "King", "Jack", "Yamato"],
        "correct_answer": "King"
    },
    {
        "question": "Quel est le vrai nom de Barbe Noire ?",
        "choices": ["Edward Teach", "Marshall D. Teach", "Rocks D. Xebec", "Edward Newgate"],
        "correct_answer": "Marshall D. Teach"
    },
    {
        "question": "Quel est le nom de la princesse sirène de l’île des Hommes-Poissons ?",
        "choices": ["Shirahoshi", "Camie", "Otohime", "Hiyori"],
        "correct_answer": "Shirahoshi"
    },
    {
        "question": "Quel pouvoir possède Shirahoshi ?",
        "choices": ["Contrôle de l’eau", "Voix de toutes choses", "Invocation des Rois des Mers", "Observation avancée"],
        "correct_answer": "Invocation des Rois des Mers"
    },
    {
        "question": "Quel personnage d’Egghead est capable de manipuler les bulles et la science ?",
        "choices": ["Lilith", "Edison", "Atlas", "York"],
        "correct_answer": "Atlas"
    },
    {
        "question": "Qui dirige actuellement la flotte de Barbe Noire ?",
        "choices": ["Shiryu", "Burgess", "Teach", "Lafitte"],
        "correct_answer": "Teach"
    },
    {
        "question": "Quelle est la particularité de l’île d’Egghead ?",
        "choices": ["C’est un volcan", "C’est une île sous-marine", "Elle est technologiquement avancée", "Elle flotte"],
        "correct_answer": "Elle est technologiquement avancée"
    },
    {
        "question": "Quel ancien Shichibukai est devenu corsaire scientifique avec Vegapunk ?",
        "choices": ["Law", "Kuma", "Crocodile", "Buggy"],
        "correct_answer": "Kuma"
    },
    {
        "question": "Quel est le lien entre Bonney et Kuma ?",
        "choices": ["Frère et sœur", "Amants", "Père et fille", "Ancien alliés"],
        "correct_answer": "Père et fille"
    },
    {
        "question": "Quel pouvoir possède Bonney ?",
        "choices": ["Fruit de la gravité", "Fruit de l’âge", "Fruit de la mémoire", "Fruit de la manipulation"],
        "correct_answer": "Fruit de l’âge"
    },
    {
        "question": "Quel est le nom du plus haut pouvoir dirigeant le monde ?",
        "choices": ["Gorosei", "Marijoa", "Tenryubito", "Imu"],
        "correct_answer": "Imu"
    },
    {
        "question": "Quel est le nom du robot géant antique lié à l’histoire oubliée ?",
        "choices": ["Giant Punk", "Ancient Mecha", "Robot Nika", "Robot antique inconnu"],
        "correct_answer": "Robot antique inconnu"
    },
    {
        "question": "Quel membre de l’équipage possède une prime dépassant 1 milliard après Wano ?",
        "choices": ["Sanji", "Zoro", "Jinbe", "Usopp"],
        "correct_answer": "Zoro"
    },
    {
        "question": "Quelle est la prime de Luffy après Wano ?",
        "choices": ["1.5 milliard", "3 milliards", "4 milliards", "5 milliards"],
        "correct_answer": "3 milliards"
    },
    {
        "question": "Comment s’appelle la transformation éveillée du fruit de Luffy ?",
        "choices": ["Gear 5", "Nika Mode", "Sun God Form", "Gear Awakening"],
        "correct_answer": "Gear 5"
    },
    {
        "question": "Quelle technique Luffy utilise-t-il pour battre Kaido ?",
        "choices": ["Red Hawk", "King Kong Gun", "Bajrang Gun", "Gomu Giant Axe"],
        "correct_answer": "Bajrang Gun"
    },
    {
        "question": "Quel est le vrai but de Vegapunk selon lui ?",
        "choices": ["Créer des armes", "Dépasser la technologie céleste", "Offrir l’énergie gratuite au monde", "Dominer le monde"],
        "correct_answer": "Offrir l’énergie gratuite au monde"
    },
    {
        "question": "Quel membre du CP0 vient à Egghead ?",
        "choices": ["Kaku", "Lucci", "Stussy", "Tous les trois"],
        "correct_answer": "Tous les trois"
    },
    {
        "question": "Qui trahit le CP0 à Egghead ?",
        "choices": ["Kaku", "Stussy", "Lucci", "York"],
        "correct_answer": "Stussy"
    },
    {
        "question": "Quel membre du Gorosei se rend à Egghead ?",
        "choices": ["Saint Jaygarcia Saturn", "Imu", "Saint Ethanbaron", "Tous"],
        "correct_answer": "Saint Jaygarcia Saturn"
    },
    {
        "question": "Qui sont les séraphins ?",
        "choices": ["Clones des Tenryubito", "Armes vivantes basées sur les anciens Shichibukai", "Des dieux antiques", "Une race céleste"],
        "correct_answer": "Armes vivantes basées sur les anciens Shichibukai"
    },
    {
        "question": "Quel est le nom du groupe de supernova auquel Luffy appartient ?",
        "choices": ["Worst Generation", "Yonko Next", "Future Pirates", "Nova Pirates"],
        "correct_answer": "Worst Generation"
    },
    {
        "question": "Comment s’appelle l’arme antique contrôlable par Shirahoshi ?",
        "choices": ["Pluton", "Uranus", "Poseidon", "None"],
        "correct_answer": "Poseidon"
    },
    {
        "question": "Quel ancien royaume aurait possédé la vérité du Siècle oublié ?",
        "choices": ["Lulusia", "Ohara", "Royaume antique", "Raftel"],
        "correct_answer": "Royaume antique"
    },
    {
        "question": "Quel est le vrai nom de Laugh Tale révélé par Roger ?",
        "choices": ["Raftel", "Laugh Tale", "Eldia", "True Piece"],
        "correct_answer": "Laugh Tale"
    },
    {
        "question": "Quel personnage a détruit l'île de Lulusia ?",
        "choices": ["Imu", "Akainu", "Barbe Noire", "Dragon"],
        "correct_answer": "Imu"
    },
    {
        "question": "Qui est considéré comme le dieu du soleil dans One Piece ?",
        "choices": ["Luffy", "Nika", "Joy Boy", "Imu"],
        "correct_answer": "Nika"
    },
    {
        "question": "Qui est Joy Boy selon Vegapunk ?",
        "choices": ["Le premier roi des mers", "Un ancien pirate", "Un homme ayant éveillé Nika", "Un D. légendaire"],
        "correct_answer": "Un D. légendaire"
    },
    {
        "question": "Quelle arme antique est cachée à Wano ?",
        "choices": ["Uranus", "Pluton", "Poseidon", "None"],
        "correct_answer": "Pluton"
    },
    {
        "question": "Quel Shichibukai a été cloné pour créer S-Hawk ?",
        "choices": ["Crocodile", "Jinbe", "Mihawk", "Doflamingo"],
        "correct_answer": "Mihawk"
    },
    {
        "question": "Quel fruit utilise Doflamingo ?",
        "choices": ["Ito Ito no Mi", "Bari Bari no Mi", "Gura Gura no Mi", "Awa Awa no Mi"],
        "correct_answer": "Ito Ito no Mi"
    },
    {
        "question": "Quel est le nom complet du père de Luffy ?",
        "choices": ["Monkey D. Garp", "Monkey D. Dragon", "Portgas D. Dragon", "Gol D. Dragon"],
        "correct_answer": "Monkey D. Dragon"
    }
]
@bot.message_handler(commands=['start'])
def send_welcome(message):
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("JOIN", callback_data="join"))
    bot.send_message(message.chat.id, "Bienvenue au Quiz Anime Bot ! 🎉\n\nAppuyez sur 'JOIN' pour rejoindre le quiz.", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data == "join")
def join_game(call):
    user_id = call.from_user.id
    username = call.from_user.username or "Inconnu"

    if user_id not in players:
        players[user_id] = {"username": username, "score": 0}
        bot.answer_callback_query(call.id, f"🎮 {username} a rejoint le quiz !")
    else:
        bot.answer_callback_query(call.id, "Vous avez déjà rejoint le quiz.")

    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("COMMENCER", callback_data="start"))
    bot.send_message(call.message.chat.id, f"Joueur @{username} a rejoint le quiz ! Appuyez sur 'COMMENCER' pour débuter.", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data == "start")
def start_quiz(call):
    global quiz_started, quiz_players, questions_asked, asked_questions, answered_users

    if not players:
        bot.send_message(call.message.chat.id, "⚠ Aucun joueur n'a rejoint le quiz.")
        return

    quiz_started = True
    questions_asked = 0
    asked_questions.clear()
    answered_users.clear()
    quiz_players.clear()
    for user_id, info in players.items():
        quiz_players[user_id] = {"username": info["username"], "score": 0}

    bot.send_message(call.message.chat.id, "🎉 Le quiz commence maintenant !")
    disable_inline_buttons(call.message.chat.id, call.message.message_id)
    send_question(call.message)

def send_question(message):
    global questions_asked, current_question, asked_questions, answered_users

    if questions_asked >= max_questions:
        bot.send_message(message.chat.id, "✅ Le quiz est terminé ! Voici les résultats :")
        bot.send_message(message.chat.id, show_leaderboard())

        # Réinitialiser les scores pour le prochain quiz
        for user_id in quiz_players:
            players[user_id]["score"] = 0
        return

    clean_question_history()
    available_questions = [q for q in quiz_questions if q["question"] not in asked_questions and can_be_asked(q["question"])]

    if not available_questions:
        available_questions = [q for q in quiz_questions if q["question"] not in asked_questions]

    if not available_questions:
        bot.send_message(message.chat.id, "❌ Il n'y a plus de questions disponibles.")
        bot.send_message(message.chat.id, show_leaderboard())
        return

    question_data = random.choice(available_questions)
    questions_asked += 1
    current_question[message.chat.id] = question_data
    asked_questions.add(question_data['question'])
    question_history[question_data['question']] = datetime.now()
    answered_users[message.chat.id] = set()

    choices = question_data['choices']
    random.shuffle(choices)
    markup = types.InlineKeyboardMarkup()
    for choice in choices:
        markup.add(types.InlineKeyboardButton(text=choice, callback_data=f"answer_{choice}"))

    bot.send_message(message.chat.id, f"Question {questions_asked}: {question_data['question']}", reply_markup=markup)

def can_be_asked(question):
    if question in question_history:
        return datetime.now() - question_history[question] > timedelta(hours=24)
    return True

def clean_question_history():
    now = datetime.now()
    for question in list(question_history.keys()):
        if now - question_history[question] > timedelta(hours=24):
            del question_history[question]

@bot.callback_query_handler(func=lambda call: call.data.startswith("answer_"))
def handle_answer(call):
    global quiz_players, answered_users

    user_id = call.from_user.id
    chat_id = call.message.chat.id
    username = call.from_user.username or "Inconnu"
    answer = call.data.split("_", 1)[1]

    # Empêcher les réponses multiples
    if chat_id in answered_users and user_id in answered_users[chat_id]:
        bot.answer_callback_query(call.id, "⛔ Vous avez déjà répondu à cette question.")
        return
    answered_users[chat_id].add(user_id)

    # Ajouter automatiquement le joueur s'il ne l'est pas
    if user_id not in players:
        players[user_id] = {"username": username, "score": 0}
    if user_id not in quiz_players:
        quiz_players[user_id] = {"username": username, "score": 0}

    correct_answer = current_question[chat_id]['correct_answer']
    if answer == correct_answer:
        quiz_players[user_id]["score"] += 1
        bot.answer_callback_query(call.id, "✅ Bonne réponse !")
    else:
        bot.answer_callback_query(call.id, f"❌ Mauvaise réponse. La bonne était : {correct_answer}")

    # Désactiver tous les boutons après une réponse (global pour éviter triche)
    disable_inline_buttons(chat_id, call.message.message_id)

    # Attendre 2 secondes et passer à la question suivante
    time.sleep(2)
    send_question(call.message)

def handle_timeout(chat_id):
    bot.send_message(chat_id, "⏳ Temps écoulé ! Passons à la question suivante.")
    send_question(bot.get_chat(chat_id))

def disable_inline_buttons(chat_id, message_id):
    try:
        markup = types.InlineKeyboardMarkup()
        bot.edit_message_reply_markup(chat_id, message_id, reply_markup=markup)
    except:
        pass

def show_leaderboard():
    leaderboard = "📊 Classement final du quiz :\n\n"
    rankings = sorted(quiz_players.items(), key=lambda x: x[1]['score'], reverse=True)
    for idx, (uid, data) in enumerate(rankings):
        leaderboard += f"{idx + 1}. @{data['username']} — {data['score']} point(s)\n"
    return leaderboard

bot.infinity_polling()