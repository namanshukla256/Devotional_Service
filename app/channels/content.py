from __future__ import annotations

from collections import defaultdict

from app.models.channel_assets import ChannelQuickAction, IVROption, IVRScript, PhoneLanguageCode, WhatsAppTemplate
from app.models.domain import LanguageCode

REQUIRED_WHATSAPP_TEMPLATE_IDS = {
    "onboarding_greeting",
    "language_selection",
    "city_capture",
    "panchang_response",
    "guru_answer",
    "guru_continuation",
    "reminder_confirmation",
    "reminder_daily_digest",
    "reminder_opt_in",
    "reminder_opt_out",
    "unsupported_question",
}

REQUIRED_IVR_SCRIPT_IDS = {
    "greeting",
    "main_menu",
    "panchang_branch",
    "festival_branch",
    "guru_branch",
    "reminder_handoff",
    "no_input_fallback",
    "low_confidence_fallback",
}


def _actions(*pairs: tuple[str, str]) -> list[ChannelQuickAction]:
    return [ChannelQuickAction(action_id=action_id, label=label) for action_id, label in pairs]


def _ivr_options(*pairs: tuple[str, str, str]) -> list[IVROption]:
    return [IVROption(digit=digit, label=label, prompt_text=prompt_text) for digit, label, prompt_text in pairs]


WHATSAPP_TEMPLATES: tuple[WhatsAppTemplate, ...] = (
    WhatsAppTemplate(
        template_id="onboarding_greeting",
        language="en",
        title="Onboarding Greeting",
        category="onboarding",
        body=(
            "Pranam {display_name}. I can share today's panchang, devotional festival notes, "
            "grounded guru answers, and daily reminders."
        ),
        footer="Choose one of the core actions to begin.",
        quick_actions=_actions(
            ("today", "Today's Panchang"),
            ("festival", "Festival / Vrat"),
            ("guru", "Ask Guru"),
            ("reminder", "Set Reminder"),
        ),
    ),
    WhatsAppTemplate(
        template_id="language_selection",
        language="en",
        title="Language Selection",
        category="onboarding",
        body="Please choose your preferred language. You can switch again later from settings.",
        footer="Language controls the panchang summary, guru answer, and reminder text.",
        quick_actions=_actions(
            ("lang_en", "English"),
            ("lang_hi", "हिंदी"),
            ("lang_gu", "ગુજરાતી"),
        ),
    ),
    WhatsAppTemplate(
        template_id="city_capture",
        language="en",
        title="City Capture",
        category="profile",
        body="Please send your city so I can calculate today's panchang accurately for your location.",
        footer="Example: Mumbai, Ahmedabad, Delhi",
        quick_actions=_actions(
            ("city_mumbai", "Mumbai"),
            ("city_ahmedabad", "Ahmedabad"),
            ("city_delhi", "Delhi"),
        ),
    ),
    WhatsAppTemplate(
        template_id="panchang_response",
        language="en",
        title="Panchang Response",
        category="core",
        body=(
            "{city} for today: {tithi} tithi, {nakshatra} nakshatra, sunrise at {sunrise}, "
            "sunset at {sunset}. {festival_note}"
        ),
        footer="Choose the next step below.",
        quick_actions=_actions(
            ("more_detail", "More Detail"),
            ("guru", "Ask Guru"),
            ("reminder", "Set Reminder"),
            ("change_city", "Change City"),
        ),
    ),
    WhatsAppTemplate(
        template_id="guru_answer",
        language="en",
        title="Guru Answer",
        category="core",
        body="{answer}\n\nSource: {source_ref}",
        footer="Long answers should offer a WhatsApp continuation prompt instead of overloading one message.",
        quick_actions=_actions(
            ("sources", "Show Sources"),
            ("ask_another", "Ask Another"),
            ("today", "Today's Panchang"),
            ("reminder", "Set Reminder"),
        ),
    ),
    WhatsAppTemplate(
        template_id="guru_continuation",
        language="en",
        title="Guru Continuation Prompt",
        category="core",
        body=(
            "I have a longer answer with more scripture context. Reply CONTINUE to receive the next part, "
            "or choose a shorter follow-up."
        ),
        footer="Use only when the grounded answer would otherwise become too long for a single turn.",
        quick_actions=_actions(
            ("continue", "Continue"),
            ("sources", "Show Sources"),
            ("ask_another", "Ask Another"),
        ),
    ),
    WhatsAppTemplate(
        template_id="reminder_confirmation",
        language="en",
        title="Reminder Confirmation",
        category="reminders",
        body="Your daily devotional reminder is set for {time} for {city}.",
        footer="Reminder settings live on WhatsApp in v1.",
        quick_actions=_actions(
            ("time_0630", "6:30 AM"),
            ("change_time", "Change Time"),
            ("change_city", "Change City"),
            ("stop_reminder", "Stop Reminder"),
        ),
    ),
    WhatsAppTemplate(
        template_id="reminder_daily_digest",
        language="en",
        title="Reminder Daily Digest",
        category="reminders",
        body=(
            "Pranam. {city}, {weekday}: {tithi} tithi, {nakshatra} nakshatra, sunrise {sunrise}, "
            "sunset {sunset}. {festival_note}"
        ),
        footer="Reply ASK GURU or TODAY for more.",
        quick_actions=_actions(
            ("guru", "Ask Guru"),
            ("today", "Today's Panchang"),
            ("festival", "Festival Note"),
            ("stop_reminder", "Stop Reminder"),
        ),
    ),
    WhatsAppTemplate(
        template_id="reminder_opt_in",
        language="en",
        title="Reminder Opt-In Copy",
        category="reminders",
        body=(
            "Reply YES to receive one devotional reminder every morning on WhatsApp. "
            "You can stop anytime by replying STOP."
        ),
        footer="Use clear consent language before enabling reminders.",
        notes=["This is the default opt-in language for onboarding and reminder upgrade prompts."],
    ),
    WhatsAppTemplate(
        template_id="reminder_opt_out",
        language="en",
        title="Reminder Opt-Out Copy",
        category="reminders",
        body="Your daily reminder has been turned off. Reply START anytime to enable it again.",
        footer="Always confirm opt-out in the same language the user is currently using.",
    ),
    WhatsAppTemplate(
        template_id="unsupported_question",
        language="en",
        title="Unsupported Question Fallback",
        category="fallback",
        body=(
            "I can help with panchang, festival notes, devotional basics, and grounded guru answers. "
            "I cannot help with personalized astrology or guaranteed outcomes."
        ),
        footer="Redirect the user to one of the four core intents.",
        quick_actions=_actions(
            ("today", "Today's Panchang"),
            ("festival", "Festival / Vrat"),
            ("guru", "Ask Guru"),
            ("reminder", "Set Reminder"),
        ),
    ),
    WhatsAppTemplate(
        template_id="onboarding_greeting",
        language="hi",
        title="ऑनबोर्डिंग अभिवादन",
        category="onboarding",
        body=(
            "प्रणाम {display_name}। मैं आज का पंचांग, पर्व / व्रत की जानकारी, अनुमोदित स्रोतों पर आधारित गुरु उत्तर "
            "और दैनिक रिमाइंडर साझा कर सकता हूं।"
        ),
        footer="शुरू करने के लिए नीचे दिए गए मुख्य विकल्प चुनें।",
        quick_actions=_actions(
            ("today", "आज का पंचांग"),
            ("festival", "पर्व / व्रत"),
            ("guru", "गुरु से पूछें"),
            ("reminder", "रिमाइंडर सेट करें"),
        ),
    ),
    WhatsAppTemplate(
        template_id="language_selection",
        language="hi",
        title="भाषा चयन",
        category="onboarding",
        body="अपनी पसंदीदा भाषा चुनें। आप इसे बाद में भी बदल सकते हैं।",
        footer="भाषा पंचांग, गुरु उत्तर और रिमाइंडर संदेशों पर लागू होगी।",
        quick_actions=_actions(
            ("lang_en", "English"),
            ("lang_hi", "हिंदी"),
            ("lang_gu", "ગુજરાતી"),
        ),
    ),
    WhatsAppTemplate(
        template_id="city_capture",
        language="hi",
        title="शहर संग्रह",
        category="profile",
        body="कृपया अपना शहर भेजें ताकि मैं आपके स्थान के अनुसार सही पंचांग बता सकूं।",
        footer="उदाहरण: मुंबई, अहमदाबाद, दिल्ली",
        quick_actions=_actions(
            ("city_mumbai", "मुंबई"),
            ("city_ahmedabad", "अहमदाबाद"),
            ("city_delhi", "दिल्ली"),
        ),
    ),
    WhatsAppTemplate(
        template_id="panchang_response",
        language="hi",
        title="पंचांग उत्तर",
        category="core",
        body=(
            "{city} के लिए आज: {tithi} तिथि, {nakshatra} नक्षत्र, सूर्योदय {sunrise}, "
            "सूर्यास्त {sunset}। {festival_note}"
        ),
        footer="अगला कदम चुनें।",
        quick_actions=_actions(
            ("more_detail", "और विवरण"),
            ("guru", "गुरु से पूछें"),
            ("reminder", "रिमाइंडर सेट करें"),
            ("change_city", "शहर बदलें"),
        ),
    ),
    WhatsAppTemplate(
        template_id="guru_answer",
        language="hi",
        title="गुरु उत्तर",
        category="core",
        body="{answer}\n\nस्रोत: {source_ref}",
        footer="बहुत लंबे उत्तरों के लिए अगला भाग भेजने की अनुमति लें।",
        quick_actions=_actions(
            ("sources", "स्रोत दिखाओ"),
            ("ask_another", "एक और प्रश्न"),
            ("today", "आज का पंचांग"),
            ("reminder", "रिमाइंडर सेट करें"),
        ),
    ),
    WhatsAppTemplate(
        template_id="guru_continuation",
        language="hi",
        title="गुरु उत्तर जारी रखने का संकेत",
        category="core",
        body=(
            "मेरे पास शास्त्रीय संदर्भ के साथ लंबा उत्तर है। अगला भाग पाने के लिए CONTINUE लिखें "
            "या छोटा फॉलो-अप चुनें।"
        ),
        footer="इसका उपयोग तभी करें जब एक ही संदेश बहुत लंबा हो जाए।",
        quick_actions=_actions(
            ("continue", "जारी रखें"),
            ("sources", "स्रोत दिखाओ"),
            ("ask_another", "एक और प्रश्न"),
        ),
    ),
    WhatsAppTemplate(
        template_id="reminder_confirmation",
        language="hi",
        title="रिमाइंडर पुष्टि",
        category="reminders",
        body="आपका दैनिक भक्तिमय रिमाइंडर {city} के लिए {time} पर सेट हो गया है।",
        footer="v1 में रिमाइंडर सेटिंग्स WhatsApp पर ही प्रबंधित होती हैं।",
        quick_actions=_actions(
            ("time_0630", "सुबह 6:30"),
            ("change_time", "समय बदलें"),
            ("change_city", "शहर बदलें"),
            ("stop_reminder", "रिमाइंडर बंद करें"),
        ),
    ),
    WhatsAppTemplate(
        template_id="reminder_daily_digest",
        language="hi",
        title="दैनिक रिमाइंडर संदेश",
        category="reminders",
        body=(
            "प्रणाम। {city}, {weekday}: {tithi} तिथि, {nakshatra} नक्षत्र, सूर्योदय {sunrise}, "
            "सूर्यास्त {sunset}। {festival_note}"
        ),
        footer="अधिक जानकारी के लिए ASK GURU या TODAY लिखें।",
        quick_actions=_actions(
            ("guru", "गुरु से पूछें"),
            ("today", "आज का पंचांग"),
            ("festival", "पर्व नोट"),
            ("stop_reminder", "रिमाइंडर बंद करें"),
        ),
    ),
    WhatsAppTemplate(
        template_id="reminder_opt_in",
        language="hi",
        title="रिमाइंडर सहमति संदेश",
        category="reminders",
        body=(
            "हर सुबह WhatsApp पर एक भक्तिमय रिमाइंडर पाने के लिए YES लिखें। "
            "इसे कभी भी बंद करने के लिए STOP लिखें।"
        ),
        footer="रिमाइंडर चालू करने से पहले स्पष्ट सहमति लें।",
    ),
    WhatsAppTemplate(
        template_id="reminder_opt_out",
        language="hi",
        title="रिमाइंडर बंद संदेश",
        category="reminders",
        body="आपका दैनिक रिमाइंडर बंद कर दिया गया है। इसे फिर चालू करने के लिए START लिखें।",
        footer="वर्तमान उपयोगकर्ता भाषा में ही पुष्टि भेजें।",
    ),
    WhatsAppTemplate(
        template_id="unsupported_question",
        language="hi",
        title="असमर्थित प्रश्न फॉलबैक",
        category="fallback",
        body=(
            "मैं पंचांग, पर्व / व्रत, भक्तिमय मूल बातें और अनुमोदित स्रोतों पर आधारित गुरु उत्तरों में सहायता कर सकता हूं। "
            "मैं व्यक्तिगत ज्योतिष या निश्चित परिणाम नहीं बता सकता।"
        ),
        footer="उपयोगकर्ता को चार मुख्य विकल्पों में से किसी एक पर वापस ले जाएं।",
        quick_actions=_actions(
            ("today", "आज का पंचांग"),
            ("festival", "पर्व / व्रत"),
            ("guru", "गुरु से पूछें"),
            ("reminder", "रिमाइंडर सेट करें"),
        ),
    ),
    WhatsAppTemplate(
        template_id="onboarding_greeting",
        language="gu",
        title="ઓનબોર્ડિંગ અભિવાદન",
        category="onboarding",
        body=(
            "પ્રણામ {display_name}। હું આજનો પંચાંગ, પર્વ / વ્રતની માહિતી, મંજૂર સ્રોતો આધારિત ગુરુ જવાબ "
            "અને દૈનિક રિમાઇન્ડર આપી શકું છું."
        ),
        footer="શરૂ કરવા માટે નીચેના મુખ્ય વિકલ્પોમાંથી એક પસંદ કરો.",
        quick_actions=_actions(
            ("today", "આજનો પંચાંગ"),
            ("festival", "પર્વ / વ્રત"),
            ("guru", "ગુરુને પૂછો"),
            ("reminder", "રિમાઇન્ડર સેટ કરો"),
        ),
    ),
    WhatsAppTemplate(
        template_id="language_selection",
        language="gu",
        title="ભાષા પસંદગી",
        category="onboarding",
        body="તમારી પસંદગીની ભાષા પસંદ કરો. તમે તેને પછીથી ફરી બદલી શકો છો.",
        footer="ભાષા પંચાંગ, ગુરુ જવાબ અને રિમાઇન્ડર લખાણ પર લાગુ પડશે.",
        quick_actions=_actions(
            ("lang_en", "English"),
            ("lang_hi", "हिंदी"),
            ("lang_gu", "ગુજરાતી"),
        ),
    ),
    WhatsAppTemplate(
        template_id="city_capture",
        language="gu",
        title="શહેર માહિતી",
        category="profile",
        body="કૃપા કરીને તમારું શહેર મોકલો જેથી હું તમારા સ્થાન માટે સાચો પંચાંગ આપી શકું.",
        footer="ઉદાહરણ: મુંબઈ, અમદાવાદ, દિલ્હી",
        quick_actions=_actions(
            ("city_mumbai", "મુંબઈ"),
            ("city_ahmedabad", "અમદાવાદ"),
            ("city_delhi", "દિલ્હી"),
        ),
    ),
    WhatsAppTemplate(
        template_id="panchang_response",
        language="gu",
        title="પંચાંગ જવાબ",
        category="core",
        body=(
            "{city} માટે આજે: {tithi} તિથિ, {nakshatra} નક્ષત્ર, સૂર્યોદય {sunrise}, "
            "સૂર્યાસ્ત {sunset}. {festival_note}"
        ),
        footer="આગળ શું કરવું તે પસંદ કરો.",
        quick_actions=_actions(
            ("more_detail", "વધુ વિગત"),
            ("guru", "ગુરુને પૂછો"),
            ("reminder", "રિમાઇન્ડર સેટ કરો"),
            ("change_city", "શહેર બદલો"),
        ),
    ),
    WhatsAppTemplate(
        template_id="guru_answer",
        language="gu",
        title="ગુરુ જવાબ",
        category="core",
        body="{answer}\n\nસ્રોત: {source_ref}",
        footer="ખૂબ લાંબા જવાબ માટે આગળનો ભાગ મોકલતા પહેલા સંમતિ લો.",
        quick_actions=_actions(
            ("sources", "સ્રોત બતાવો"),
            ("ask_another", "બીજો પ્રશ્ન"),
            ("today", "આજનો પંચાંગ"),
            ("reminder", "રિમાઇન્ડર સેટ કરો"),
        ),
    ),
    WhatsAppTemplate(
        template_id="guru_continuation",
        language="gu",
        title="ગુરુ ચાલુ રાખવાનો સંદેશ",
        category="core",
        body=(
            "મારી પાસે વધુ શાસ્ત્રીય સંદર્ભ સાથે લાંબો જવાબ છે. આગળનો ભાગ મેળવવા CONTINUE લખો "
            "અથવા ટૂંકો અનુગામી પ્રશ્ન પસંદ કરો."
        ),
        footer="એક સંદેશમાં જવાબ વધારે લાંબો થાય ત્યારે જ તેનો ઉપયોગ કરો.",
        quick_actions=_actions(
            ("continue", "ચાલુ રાખો"),
            ("sources", "સ્રોત બતાવો"),
            ("ask_another", "બીજો પ્રશ્ન"),
        ),
    ),
    WhatsAppTemplate(
        template_id="reminder_confirmation",
        language="gu",
        title="રિમાઇન્ડર પુષ્ટિ",
        category="reminders",
        body="{city} માટે તમારો દૈનિક ભક્તિ રિમાઇન્ડર {time} માટે સેટ થયો છે.",
        footer="v1 માં રિમાઇન્ડર સેટિંગ્સ WhatsApp પરથી જ સંચાલિત થાય છે.",
        quick_actions=_actions(
            ("time_0630", "સવારે 6:30"),
            ("change_time", "સમય બદલો"),
            ("change_city", "શહેર બદલો"),
            ("stop_reminder", "રિમાઇન્ડર બંધ કરો"),
        ),
    ),
    WhatsAppTemplate(
        template_id="reminder_daily_digest",
        language="gu",
        title="દૈનિક રિમાઇન્ડર સંદેશ",
        category="reminders",
        body=(
            "પ્રણામ. {city}, {weekday}: {tithi} તિથિ, {nakshatra} નક્ષત્ર, સૂર્યોદય {sunrise}, "
            "સૂર્યાસ્ત {sunset}. {festival_note}"
        ),
        footer="વધુ માટે ASK GURU અથવા TODAY લખો.",
        quick_actions=_actions(
            ("guru", "ગુરુને પૂછો"),
            ("today", "આજનો પંચાંગ"),
            ("festival", "પર્વ નોંધ"),
            ("stop_reminder", "રિમાઇન્ડર બંધ કરો"),
        ),
    ),
    WhatsAppTemplate(
        template_id="reminder_opt_in",
        language="gu",
        title="રિમાઇન્ડર સહમતિ લખાણ",
        category="reminders",
        body=(
            "દરરોજ સવારે WhatsApp પર એક ભક્તિ રિમાઇન્ડર મેળવવા YES લખો. "
            "તે બંધ કરવા માટે ક્યારે પણ STOP લખો."
        ),
        footer="રિમાઇન્ડર શરૂ કરતા પહેલા સ્પષ્ટ સંમતિ લો.",
    ),
    WhatsAppTemplate(
        template_id="reminder_opt_out",
        language="gu",
        title="રિમાઇન્ડર બંધ લખાણ",
        category="reminders",
        body="તમારો દૈનિક રિમાઇન્ડર બંધ થયો છે. તેને ફરી શરૂ કરવા START લખો.",
        footer="વપરાશકર્તાની વર્તમાન ભાષામાં જ પુષ્ટિ મોકલો.",
    ),
    WhatsAppTemplate(
        template_id="unsupported_question",
        language="gu",
        title="અસમર્થિત પ્રશ્ન ફૉલબેક",
        category="fallback",
        body=(
            "હું પંચાંગ, પર્વ / વ્રત, ભક્તિ આધારિત મૂળભૂત માર્ગદર્શન અને મંજૂર સ્રોતો આધારિત ગુરુ જવાબમાં મદદ કરી શકું છું. "
            "હું વ્યક્તિગત જ્યોતિષ અથવા ખાતરીપૂર્વકના પરિણામ આપી શકતો નથી."
        ),
        footer="વપરાશકર્તાને ચાર મુખ્ય વિકલ્પોમાંથી એક પર પાછા દોરી જવો.",
        quick_actions=_actions(
            ("today", "આજનો પંચાંગ"),
            ("festival", "પર્વ / વ્રત"),
            ("guru", "ગુરુને પૂછો"),
            ("reminder", "રિમાઇન્ડર સેટ કરો"),
        ),
    ),
)

IVR_SCRIPTS: tuple[IVRScript, ...] = (
    IVRScript(
        script_id="greeting",
        language="en",
        title="Greeting",
        stage="entry",
        prompt_text="Welcome to Devotional Assistant. For Hindi, press 1. For English, press 2.",
        ssml_text=(
            "<speak>Welcome to <emphasis level='moderate'>Devotional Assistant</emphasis>."
            "<break time='300ms'/> For Hindi, press 1. For English, press 2.</speak>"
        ),
        options=_ivr_options(
            ("1", "Hindi", "Switch the caller to Hindi prompts."),
            ("2", "English", "Continue in English."),
        ),
    ),
    IVRScript(
        script_id="main_menu",
        language="en",
        title="Main Menu",
        stage="menu",
        prompt_text=(
            "Press 1 for today's panchang. Press 2 for festival or vrat information. "
            "Press 3 to ask Guru. Press 4 for reminder help on WhatsApp. Press 9 to repeat."
        ),
        ssml_text=(
            "<speak>Press 1 for today's panchang. <break time='200ms'/> Press 2 for festival or vrat information. "
            "<break time='200ms'/> Press 3 to ask Guru. <break time='200ms'/> "
            "Press 4 for reminder help on WhatsApp. <break time='200ms'/> Press 9 to repeat.</speak>"
        ),
        options=_ivr_options(
            ("1", "Panchang", "Read today's panchang summary."),
            ("2", "Festival", "Give one concise festival or vrat note."),
            ("3", "Ask Guru", "Capture one grounded devotional question."),
            ("4", "Reminder Help", "Explain WhatsApp-based reminder management."),
            ("9", "Repeat", "Repeat the main menu."),
        ),
    ),
    IVRScript(
        script_id="panchang_branch",
        language="en",
        title="Panchang Branch",
        stage="fulfillment",
        prompt_text=(
            "Here is today's panchang for {city}: {tithi} tithi, {nakshatra} nakshatra, "
            "sunrise at {sunrise}, sunset at {sunset}. Press 1 to repeat, 2 for the main menu, or 3 for WhatsApp continuation."
        ),
        ssml_text=(
            "<speak>Here is today's panchang for <emphasis level='moderate'>{city}</emphasis>."
            "<break time='200ms'/> {tithi} tithi. <break time='200ms'/> {nakshatra} nakshatra. "
            "<break time='200ms'/> Sunrise at {sunrise}. <break time='200ms'/> Sunset at {sunset}. "
            "<break time='300ms'/> Press 1 to repeat, 2 for the main menu, or 3 for WhatsApp continuation.</speak>"
        ),
        options=_ivr_options(
            ("1", "Repeat", "Repeat the panchang summary."),
            ("2", "Main Menu", "Return to the main menu."),
            ("3", "WhatsApp", "Offer to continue on WhatsApp."),
        ),
        notes=["Keep the spoken answer short and factual. Do not read long doctrinal detail here."],
    ),
    IVRScript(
        script_id="festival_branch",
        language="en",
        title="Festival Or Vrat Branch",
        stage="fulfillment",
        prompt_text=(
            "Say today or upcoming after the tone. I will return one concise factual answer and then offer Guru follow-up or the main menu."
        ),
        ssml_text=(
            "<speak>Say <emphasis level='moderate'>today</emphasis> or <emphasis level='moderate'>upcoming</emphasis> "
            "after the tone. I will return one concise factual answer and then offer Guru follow-up or the main menu.</speak>"
        ),
        handoff_text="If the answer needs more context, offer to continue on WhatsApp.",
    ),
    IVRScript(
        script_id="guru_branch",
        language="en",
        title="Ask Guru Branch",
        stage="fulfillment",
        prompt_text=(
            "Please ask your devotional question after the tone. I will reply briefly with one grounded source reference when available."
        ),
        ssml_text=(
            "<speak>Please ask your devotional question after the tone."
            "<break time='300ms'/> I will reply briefly with one grounded source reference when available.</speak>"
        ),
        handoff_text="If the answer is too long, offer to continue on WhatsApp instead of reading a long answer aloud.",
        notes=["Unsafe or unsupported queries must refuse briefly and redirect to panchang, festival info, or WhatsApp."],
    ),
    IVRScript(
        script_id="reminder_handoff",
        language="en",
        title="Reminder Handoff",
        stage="handoff",
        prompt_text=(
            "Daily reminders are managed on WhatsApp in version one. Press 1 to hear the WhatsApp number, or 2 to return to the main menu."
        ),
        ssml_text=(
            "<speak>Daily reminders are managed on WhatsApp in version one."
            "<break time='250ms'/> Press 1 to hear the WhatsApp number, or 2 to return to the main menu.</speak>"
        ),
        options=_ivr_options(
            ("1", "WhatsApp Number", "Read the WhatsApp number slowly and clearly."),
            ("2", "Main Menu", "Return to the main menu."),
        ),
    ),
    IVRScript(
        script_id="no_input_fallback",
        language="en",
        title="No Input Fallback",
        stage="fallback",
        prompt_text=(
            "I did not hear a choice. Press 1 for panchang, 2 for festival information, 3 to ask Guru, or 9 to repeat."
        ),
        ssml_text=(
            "<speak>I did not hear a choice. <break time='250ms'/> Press 1 for panchang, 2 for festival information, "
            "3 to ask Guru, or 9 to repeat.</speak>"
        ),
        fallback_text="On the third no-input, end the call politely.",
    ),
    IVRScript(
        script_id="low_confidence_fallback",
        language="en",
        title="Low Confidence Fallback",
        stage="fallback",
        prompt_text=(
            "I am not fully confident I understood that. Please say it again, or use the keypad for panchang, festivals, Guru, or reminders."
        ),
        ssml_text=(
            "<speak>I am not fully confident I understood that. <break time='250ms'/> Please say it again, "
            "or use the keypad for panchang, festivals, Guru, or reminders.</speak>"
        ),
        fallback_text="Confirm once, then fall back to keypad or a small supported-city list.",
    ),
    IVRScript(
        script_id="greeting",
        language="hi",
        title="अभिवादन",
        stage="entry",
        prompt_text="देवोशनल असिस्टेंट में आपका स्वागत है। हिंदी के लिए 1 दबाएं। अंग्रेज़ी के लिए 2 दबाएं।",
        ssml_text=(
            "<speak><emphasis level='moderate'>देवोशनल असिस्टेंट</emphasis> में आपका स्वागत है।"
            "<break time='300ms'/> हिंदी के लिए 1 दबाएं। अंग्रेज़ी के लिए 2 दबाएं।</speak>"
        ),
        options=_ivr_options(
            ("1", "हिंदी", "कॉलर को हिंदी प्रॉम्प्ट में रखें।"),
            ("2", "English", "कॉलर को अंग्रेज़ी प्रवाह में भेजें।"),
        ),
    ),
    IVRScript(
        script_id="main_menu",
        language="hi",
        title="मुख्य मेनू",
        stage="menu",
        prompt_text=(
            "आज के पंचांग के लिए 1 दबाएं। पर्व या व्रत जानकारी के लिए 2 दबाएं। गुरु से प्रश्न पूछने के लिए 3 दबाएं। "
            "WhatsApp रिमाइंडर सहायता के लिए 4 दबाएं। दोबारा सुनने के लिए 9 दबाएं।"
        ),
        ssml_text=(
            "<speak>आज के पंचांग के लिए 1 दबाएं। <break time='200ms'/> पर्व या व्रत जानकारी के लिए 2 दबाएं। "
            "<break time='200ms'/> गुरु से प्रश्न पूछने के लिए 3 दबाएं। <break time='200ms'/> "
            "व्हाट्सऐप रिमाइंडर सहायता के लिए 4 दबाएं। <break time='200ms'/> दोबारा सुनने के लिए 9 दबाएं।</speak>"
        ),
        options=_ivr_options(
            ("1", "पंचांग", "आज का पंचांग संक्षेप में सुनाएं।"),
            ("2", "पर्व", "एक छोटा पर्व / व्रत उत्तर दें।"),
            ("3", "गुरु", "एक भक्तिमय प्रश्न रिकॉर्ड करें।"),
            ("4", "रिमाइंडर", "WhatsApp आधारित रिमाइंडर सहायता दें।"),
            ("9", "दोहराएं", "मुख्य मेनू दोहराएं।"),
        ),
    ),
    IVRScript(
        script_id="panchang_branch",
        language="hi",
        title="पंचांग शाखा",
        stage="fulfillment",
        prompt_text=(
            "{city} के लिए आज का पंचांग: {tithi} तिथि, {nakshatra} नक्षत्र, सूर्योदय {sunrise}, सूर्यास्त {sunset}। "
            "दोबारा सुनने के लिए 1, मुख्य मेनू के लिए 2, या WhatsApp जारी रखने के लिए 3 दबाएं।"
        ),
        ssml_text=(
            "<speak><emphasis level='moderate'>{city}</emphasis> के लिए आज का पंचांग। "
            "<break time='200ms'/> {tithi} तिथि। <break time='200ms'/> {nakshatra} नक्षत्र। "
            "<break time='200ms'/> सूर्योदय {sunrise}। <break time='200ms'/> सूर्यास्त {sunset}। "
            "<break time='300ms'/> दोबारा सुनने के लिए 1, मुख्य मेनू के लिए 2, या WhatsApp जारी रखने के लिए 3 दबाएं।</speak>"
        ),
        options=_ivr_options(
            ("1", "दोहराएं", "पंचांग उत्तर दोहराएं।"),
            ("2", "मुख्य मेनू", "मुख्य मेनू पर लौटें।"),
            ("3", "WhatsApp", "WhatsApp पर जारी रखने का प्रस्ताव दें।"),
        ),
    ),
    IVRScript(
        script_id="festival_branch",
        language="hi",
        title="पर्व या व्रत शाखा",
        stage="fulfillment",
        prompt_text=(
            "टोन के बाद आज या आने वाला कहें। मैं एक छोटा तथ्यात्मक उत्तर दूंगा और फिर गुरु फॉलो-अप या मुख्य मेनू का विकल्प दूंगा।"
        ),
        ssml_text=(
            "<speak>टोन के बाद <emphasis level='moderate'>आज</emphasis> या "
            "<emphasis level='moderate'>आने वाला</emphasis> कहें। मैं एक छोटा तथ्यात्मक उत्तर दूंगा "
            "और फिर गुरु फॉलो-अप या मुख्य मेनू का विकल्प दूंगा।</speak>"
        ),
        handoff_text="यदि अधिक विस्तार चाहिए, तो WhatsApp जारी रखने का विकल्प दें।",
    ),
    IVRScript(
        script_id="guru_branch",
        language="hi",
        title="गुरु प्रश्न शाखा",
        stage="fulfillment",
        prompt_text=(
            "टोन के बाद अपना भक्तिमय प्रश्न पूछें। जहां संभव होगा, मैं संक्षिप्त उत्तर के साथ एक स्रोत संदर्भ भी बोलूंगा।"
        ),
        ssml_text=(
            "<speak>टोन के बाद अपना भक्तिमय प्रश्न पूछें। <break time='300ms'/> जहां संभव होगा, "
            "मैं संक्षिप्त उत्तर के साथ एक स्रोत संदर्भ भी बोलूंगा।</speak>"
        ),
        handoff_text="यदि उत्तर लंबा हो, तो उसे ज़ोर से पढ़ने की जगह WhatsApp पर जारी रखने का प्रस्ताव दें।",
    ),
    IVRScript(
        script_id="reminder_handoff",
        language="hi",
        title="रिमाइंडर हैंडऑफ",
        stage="handoff",
        prompt_text=(
            "v1 में दैनिक रिमाइंडर WhatsApp पर प्रबंधित होते हैं। WhatsApp नंबर सुनने के लिए 1 दबाएं, या मुख्य मेनू के लिए 2 दबाएं।"
        ),
        ssml_text=(
            "<speak>संस्करण एक में दैनिक रिमाइंडर WhatsApp पर प्रबंधित होते हैं। "
            "<break time='250ms'/> WhatsApp नंबर सुनने के लिए 1 दबाएं, या मुख्य मेनू के लिए 2 दबाएं।</speak>"
        ),
        options=_ivr_options(
            ("1", "WhatsApp नंबर", "WhatsApp नंबर धीरे-धीरे पढ़ें।"),
            ("2", "मुख्य मेनू", "मुख्य मेनू पर लौटें।"),
        ),
    ),
    IVRScript(
        script_id="no_input_fallback",
        language="hi",
        title="नो-इनपुट फॉलबैक",
        stage="fallback",
        prompt_text=(
            "मुझे कोई चयन सुनाई नहीं दिया। पंचांग के लिए 1, पर्व जानकारी के लिए 2, गुरु के लिए 3, या दोबारा सुनने के लिए 9 दबाएं।"
        ),
        ssml_text=(
            "<speak>मुझे कोई चयन सुनाई नहीं दिया। <break time='250ms'/> पंचांग के लिए 1, पर्व जानकारी के लिए 2, "
            "गुरु के लिए 3, या दोबारा सुनने के लिए 9 दबाएं।</speak>"
        ),
        fallback_text="तीसरी बार इनपुट न मिलने पर कॉल विनम्रता से समाप्त करें।",
    ),
    IVRScript(
        script_id="low_confidence_fallback",
        language="hi",
        title="कम विश्वसनीयता फॉलबैक",
        stage="fallback",
        prompt_text=(
            "मुझे पूरा विश्वास नहीं है कि मैंने सही सुना। कृपया फिर से बोलें, या पंचांग, पर्व, गुरु या रिमाइंडर के लिए कीपैड का उपयोग करें।"
        ),
        ssml_text=(
            "<speak>मुझे पूरा विश्वास नहीं है कि मैंने सही सुना। <break time='250ms'/> कृपया फिर से बोलें, "
            "या पंचांग, पर्व, गुरु या रिमाइंडर के लिए कीपैड का उपयोग करें।</speak>"
        ),
        fallback_text="एक बार पुष्टि करें, फिर कीपैड या छोटे शहर विकल्पों पर लौटें।",
    ),
)


def list_whatsapp_templates(language: LanguageCode | None = None) -> list[WhatsAppTemplate]:
    templates = list(WHATSAPP_TEMPLATES)
    if language is None:
        return templates
    return [template for template in templates if template.language == language]


def list_ivr_scripts(language: PhoneLanguageCode | None = None) -> list[IVRScript]:
    scripts = list(IVR_SCRIPTS)
    if language is None:
        return scripts
    return [script for script in scripts if script.language == language]


def whatsapp_templates_by_language() -> dict[LanguageCode, list[WhatsAppTemplate]]:
    grouped: defaultdict[LanguageCode, list[WhatsAppTemplate]] = defaultdict(list)
    for template in WHATSAPP_TEMPLATES:
        grouped[template.language].append(template)
    return dict(grouped)


def ivr_scripts_by_language() -> dict[PhoneLanguageCode, list[IVRScript]]:
    grouped: defaultdict[PhoneLanguageCode, list[IVRScript]] = defaultdict(list)
    for script in IVR_SCRIPTS:
        grouped[script.language].append(script)
    return dict(grouped)
