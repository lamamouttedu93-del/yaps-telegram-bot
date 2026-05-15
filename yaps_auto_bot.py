import asyncio
import os
import random
from telegram import Bot

# ⚙️ Config
# Le token viendra d'une variable d'environnement (on le mettra dans GitHub ensuite)
BOT_TOKEN = os.getenv("BOT_TOKEN")
CHANNEL_ID = "@yaps_nutrition"  # ex : @yaps_nutrition_officiel
PLAY_STORE_URL = "https://play.google.com/store/apps/details?id=fr.yapsnutrition.yaps"
APP_STORE_URL = "https://apps.apple.com/fr/app/yaps-nutrition/id6753997960"
WEBSITE_URL = "https://yaps-nutrition.fr"

if not BOT_TOKEN:
    raise ValueError("Le BOT_TOKEN n'est pas défini (variable d'environnement manquante).")


# ========= WAVE 1 =========
INTROS_W1 = [
    "🥗 **YAPS – Ta nutrition sous contrôle**",
    "🔥 **Marre de manger au hasard ?**",
    "⚖️ **Tu veux enfin stabiliser ton poids ?**",
    "💡 **Manger mieux sans se compliquer la vie**",
    "🏃‍♂️ **Tu fais attention au sport… et si tu faisais attention à ton assiette ?**",
    "🧠 **Plus d’énergie, moins de fatigue : ça commence dans l’assiette.**",
    "🎯 **Objectif : une meilleure version de toi-même.**",
    "📊 **Et si tu voyais noir sur blanc ce que tu manges vraiment ?**",
    "🙅‍♂️ **Stop aux régimes impossibles.**",
    "📅 **Et si aujourd’hui était ton jour 1 ?**",
]

BODIES_W1 = [
    "Avec YAPS, tu suis tes repas en quelques secondes et tu comprends enfin ce que tu manges au quotidien.",
    "L’app t’aide à garder un œil sur tes calories, tes habitudes et ta progression, sans te mettre la pression.",
    "Tu n’as plus besoin de deviner : YAPS t’aide à voir clairement ce qui te rapproche ou t’éloigne de tes objectifs.",
    "Que tu veuilles perdre du poids, te stabiliser ou simplement manger plus équilibré, YAPS t’accompagne pas à pas.",
    "Idéal si tu as un emploi du temps chargé : tu notes vite fait ce que tu manges et tu gardes le cap sans y passer ta vie.",
    "YAPS te permet de prendre conscience de ton alimentation pour corriger doucement le tir, sans régime extrême.",
    "Tu peux suivre ton alimentation comme tu suis tes comptes : avec une vision claire de ce qui rentre chaque jour.",
    "L’app est pensée pour être simple, rapide et utile au quotidien, pas pour te frustrer avec des règles impossibles à tenir.",
    "Petit changement après petit changement, YAPS t’aide à construire des habitudes alimentaires plus intelligentes.",
    "Tu gardes ton style de vie, mais avec plus de contrôle et de lucidité sur ce que tu mets dans ton assiette.",
]

CTAS_W1 = [
    "📲 Installe l’app sur 🍎 [App Store]({ios_url}) ou 🤖 [Google Play]({android_url}).",
    "🚀 Commence maintenant — 🍎 [iPhone]({ios_url}) · 🤖 [Android]({android_url}).",
    "👉 Télécharge YAPS sur 🍎 [App Store]({ios_url}) ou 🤖 [Google Play]({android_url}).",
    "🔁 Fais le premier pas : 🍎 [iPhone]({ios_url}) · 🤖 [Android]({android_url}).",
    "🎯 Passe à l’action — 🍎 [App Store]({ios_url}) ou 🤖 [Google Play]({android_url}).",
    "✅ YAPS t’attend sur 🍎 [iPhone]({ios_url}) et 🤖 [Android]({android_url}).",
]


# ========= WAVE 2 =========
INTROS_W2 = [
    "🥦 **Tu mérites mieux que des repas improvisés.**",
    "⏳ **Tu n’as pas le temps de calculer chaque calorie ?**",
    "📱 **Et si ton téléphone devenait ton coach nutrition ?**",
    "🍽️ **Ce que tu manges tous les jours compte plus qu’un seul repas.**",
    "🧩 **La pièce manquante de ta remise en forme, c’est ton alimentation.**",
    "🌙 **Marre de te coucher en te disant \"demain je ferai mieux\" ?**",
    "📈 **Ta progression commence par la prise de conscience.**",
    "🤝 **Laisse YAPS t’accompagner dans ton changement alimentaire.**",
    "🔍 **Tu veux voir clairement ce qui bloque dans ton alimentation ?**",
    "💬 **Tu parles souvent de mieux manger… YAPS t’aide à le faire vraiment.**",
]

BODIES_W2 = [
    "YAPS te donne une vue d’ensemble de ton alimentation, jour après jour, pour que tu comprennes enfin d’où viennent tes résultats.",
    "En quelques gestes, tu peux noter tes repas, suivre tes habitudes et voir ce qui t’aide… ou ce qui te freine.",
    "Tu n’as pas besoin d’un régime parfait, tu as besoin de repères clairs. C’est exactement ce que YAPS t’apporte.",
    "L’app t’aide à aligner ton alimentation avec tes objectifs : énergie, bien-être, perte de poids ou simple entretien.",
    "Tu peux commencer doucement, sans te prendre la tête, et ajuster progressivement ta façon de manger.",
    "Plus tu avances, plus tu comprends les liens entre ce que tu manges, ton énergie, ton humeur et ton poids.",
    "YAPS t’accompagne dans le réel : tes vrais repas, ton vrai rythme de vie, tes vraies contraintes.",
    "Tu restes libre de ce que tu manges, mais tu sais exactement ce que ça représente pour ton corps.",
    "Chaque repas devient une occasion de faire un choix un peu plus aligné avec tes objectifs.",
    "Tu ne changes pas tout du jour au lendemain, mais tu arrêtes enfin d’avancer dans le flou.",
]

CTAS_W2 = [
    "📲 Fais le test pendant quelques jours : 🍎 [iPhone]({ios_url}) · 🤖 [Android]({android_url}).",
    "🚀 Donne une chance à ta nouvelle routine alimentaire : 🍎 [App Store]({ios_url}) ou 🤖 [Google Play]({android_url}).",
    "👉 Si tu veux passer du \"je sais\" au \"je fais\" : 🍎 [iPhone]({ios_url}) · 🤖 [Android]({android_url}).",
    "🧪 Essaie YAPS — 🍎 [App Store]({ios_url}) ou 🤖 [Google Play]({android_url}).",
    "🎯 Tu voulais un déclic ? Le voici : 🍎 [iPhone]({ios_url}) · 🤖 [Android]({android_url}).",
    "✅ Installe YAPS et commence dès aujourd’hui : 🍎 [App Store]({ios_url}) · 🤖 [Google Play]({android_url}).",
]


INTROS = INTROS_W1 + INTROS_W2
BODIES = BODIES_W1 + BODIES_W2
CTAS = CTAS_W1 + CTAS_W2


def build_message() -> str:
    intro = random.choice(INTROS)
    body = random.choice(BODIES)
    cta_template = random.choice(CTAS)
    cta = cta_template.format(ios_url=APP_STORE_URL, android_url=PLAY_STORE_URL)
    footer = f"🌐 Plus d’infos : [yaps-nutrition.fr]({WEBSITE_URL})"
    return f"{intro}\n\n{body}\n\n{cta}\n\n{footer}"


async def send_random_message():
    bot = Bot(token=BOT_TOKEN)
    text = build_message()
    await bot.send_message(
        chat_id=CHANNEL_ID,
        text=text,
        parse_mode="Markdown"
    )
    print("Message envoyé dans le canal.")


if __name__ == "__main__":
    asyncio.run(send_random_message())
