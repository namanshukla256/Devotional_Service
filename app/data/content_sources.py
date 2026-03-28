from app.models.domain import ContentSource


def seed_content_sources() -> list[ContentSource]:
    return [
        ContentSource(
            source_id="gita-2-47-en",
            title="Bhagavad Gita",
            language="en",
            tradition="Vedanta",
            source_type="scripture",
            citation_ref="Bhagavad Gita 2.47",
            storage_path="seed://gita-2-47-en",
            approved_by="system",
            content_text=(
                "You have a right to action alone, not to its fruits. This verse is often used "
                "to explain karma yoga: act sincerely and do not become attached to outcomes."
            ),
        ),
        ContentSource(
            source_id="gita-12-13-en",
            title="Bhagavad Gita",
            language="en",
            tradition="Vedanta",
            source_type="scripture",
            citation_ref="Bhagavad Gita 12.13",
            storage_path="seed://gita-12-13-en",
            approved_by="system",
            content_text=(
                "A true devotee is free from malice, friendly, compassionate, and steady in mind. "
                "This is commonly cited when discussing qualities of bhakti and devotional character."
            ),
        ),
        ContentSource(
            source_id="ekadashi-faq-en",
            title="Ekadashi Reference Notes",
            language="en",
            tradition="General Hindu Practice",
            source_type="festival_reference",
            citation_ref="Editorial FAQ: Ekadashi",
            storage_path="seed://ekadashi-faq-en",
            approved_by="system",
            content_text=(
                "Ekadashi is observed on the eleventh lunar day and is associated with vrata, "
                "restraint, and remembrance of Vishnu. Practices differ by family and sampradaya."
            ),
        ),
        ContentSource(
            source_id="hanuman-commentary-en",
            title="Hanuman Devotional Notes",
            language="en",
            tradition="Bhakti",
            source_type="commentary",
            citation_ref="Editorial Commentary: Hanuman Bhakti",
            storage_path="seed://hanuman-commentary-en",
            approved_by="system",
            content_text=(
                "Hanuman bhakti emphasizes courage, seva, remembrance of Rama, and humility. "
                "Devotees often approach Hanuman as a model of strength joined with surrender."
            ),
        ),
        ContentSource(
            source_id="gita-2-47-hi",
            title="भगवद्गीता",
            language="hi",
            tradition="Vedanta",
            source_type="scripture",
            citation_ref="भगवद्गीता 2.47",
            storage_path="seed://gita-2-47-hi",
            approved_by="system",
            content_text=(
                "तुम्हारा अधिकार केवल कर्म करने में है, फल पर नहीं। इस श्लोक को कर्मयोग की "
                "व्याख्या में लिया जाता है: निष्ठा से कर्म करो और फलासक्ति से बचो।"
            ),
        ),
        ContentSource(
            source_id="ekadashi-faq-hi",
            title="एकादशी संदर्भ नोट्स",
            language="hi",
            tradition="General Hindu Practice",
            source_type="festival_reference",
            citation_ref="संपादकीय FAQ: एकादशी",
            storage_path="seed://ekadashi-faq-hi",
            approved_by="system",
            content_text=(
                "एकादशी चंद्र मास की ग्यारहवीं तिथि मानी जाती है और व्रत, संयम तथा विष्णु-स्मरण "
                "से जुड़ी होती है। इसकी परंपराएं परिवार और संप्रदाय के अनुसार बदल सकती हैं।"
            ),
        ),
        ContentSource(
            source_id="gita-2-47-gu",
            title="ભગવદ ગીતા",
            language="gu",
            tradition="Vedanta",
            source_type="scripture",
            citation_ref="ભગવદ ગીતા 2.47",
            storage_path="seed://gita-2-47-gu",
            approved_by="system",
            content_text=(
                "તમારો અધિકાર કર્મ કરવા માં છે, તેના ફળમાં નથી. આ શ્લોક કર્મયોગ સમજાવવા માટે "
                "ઉપયોગમાં લેવાય છે: નિષ્ઠાપૂર્વક કર્મ કરો અને પરિણામ સાથે આસક્તિ ન રાખો."
            ),
        ),
    ]
