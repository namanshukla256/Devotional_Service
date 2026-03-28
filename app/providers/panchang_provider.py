from __future__ import annotations

from datetime import UTC, date, datetime, time
from typing import Protocol

from app.models.domain import City, LanguageCode, PanchangRecord

TITHI_VALUES = {
    "en": [
        "Pratipada",
        "Dwitiya",
        "Tritiya",
        "Chaturthi",
        "Panchami",
        "Shashthi",
        "Saptami",
        "Ashtami",
        "Navami",
        "Dashami",
        "Ekadashi",
        "Dwadashi",
        "Trayodashi",
        "Chaturdashi",
        "Purnima",
        "Amavasya",
    ],
    "hi": [
        "प्रतिपदा",
        "द्वितीया",
        "तृतीया",
        "चतुर्थी",
        "पंचमी",
        "षष्ठी",
        "सप्तमी",
        "अष्टमी",
        "नवमी",
        "दशमी",
        "एकादशी",
        "द्वादशी",
        "त्रयोदशी",
        "चतुर्दशी",
        "पूर्णिमा",
        "अमावस्या",
    ],
    "gu": [
        "પ્રતિપદા",
        "દ્વિતીયા",
        "તૃતીયા",
        "ચતુર્થી",
        "પંચમી",
        "ષષ્ઠી",
        "સપ્તમી",
        "અષ્ટમી",
        "નવમી",
        "દશમી",
        "એકાદશી",
        "દ્વાદશી",
        "ત્રયોદશી",
        "ચતુર્દશી",
        "પૂર્ણિમા",
        "અમાવસ્યા",
    ],
}

NAKSHATRA_VALUES = {
    "en": [
        "Ashwini",
        "Bharani",
        "Krittika",
        "Rohini",
        "Mrigashirsha",
        "Punarvasu",
        "Pushya",
        "Magha",
    ],
    "hi": [
        "अश्विनी",
        "भरणी",
        "कृत्तिका",
        "रोहिणी",
        "मृगशीर्ष",
        "पुनर्वसु",
        "पुष्य",
        "मघा",
    ],
    "gu": [
        "અશ્વિની",
        "ભરણિ",
        "કૃત્તિકા",
        "રોહિણી",
        "મૃગશીર્ષ",
        "પુનર્વસુ",
        "પુષ્ય",
        "મઘા",
    ],
}

YOGA_VALUES = {
    "en": ["Shubha", "Siddha", "Dhriti", "Vyatipata", "Harshana", "Ayushman"],
    "hi": ["शुभ", "सिद्ध", "धृति", "व्यतीपात", "हर्षण", "आयुष्मान"],
    "gu": ["શુભ", "સિદ્ધ", "ધૃતિ", "વ્યતિપાત", "હર્ષણ", "આયુષ્માન"],
}

KARANA_VALUES = {
    "en": ["Bava", "Balava", "Kaulava", "Taitila", "Garaja", "Vanija"],
    "hi": ["बव", "बालव", "कौलव", "तैतिल", "गर", "वणिज"],
    "gu": ["બવ", "બાલવ", "કૌલવ", "તૈતિલ", "ગર", "વણિજ"],
}

FESTIVALS = {
    "en": ["Ekadashi", "Pradosh", "Purnima Vrat", "Hanuman Jayanti", "No major observance"],
    "hi": ["एकादशी", "प्रदोष", "पूर्णिमा व्रत", "हनुमान जयंती", "कोई प्रमुख पर्व नहीं"],
    "gu": ["એકાદશી", "પ્રદોષ", "પૂર્ણિમા વ્રત", "હનુમાન જયંતિ", "કોઈ મુખ્ય પર્વ નથી"],
}


class PanchangProvider(Protocol):
    def fetch(self, city: City, for_date: date, language: LanguageCode) -> PanchangRecord:
        """Return panchang details for a city and date."""


class DemoPanchangProvider:
    provider_name = "demo-local-provider"

    def fetch(self, city: City, for_date: date, language: LanguageCode) -> PanchangRecord:
        seed = sum(ord(char) for char in f"{city.city_id}:{for_date.isoformat()}:{language}")

        return PanchangRecord(
            city_id=city.city_id,
            language=language,
            date=for_date,
            tithi=TITHI_VALUES[language][seed % len(TITHI_VALUES[language])],
            nakshatra=NAKSHATRA_VALUES[language][seed % len(NAKSHATRA_VALUES[language])],
            yoga=YOGA_VALUES[language][seed % len(YOGA_VALUES[language])],
            karana=KARANA_VALUES[language][seed % len(KARANA_VALUES[language])],
            sunrise=time(hour=5 + (seed % 2), minute=(seed * 7) % 60),
            sunset=time(hour=18, minute=(seed * 11) % 60),
            festivals=self._festival_values(seed, language),
            provider_name=self.provider_name,
            generated_at=datetime.now(UTC),
        )

    def _festival_values(self, seed: int, language: LanguageCode) -> list[str]:
        selected = FESTIVALS[language][seed % len(FESTIVALS[language])]
        if selected == FESTIVALS[language][-1]:
            return []
        return [selected]
