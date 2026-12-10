from sqlalchemy.orm import Session
from models import (
    City,
    CommunitySubmission,
    HeritageCategory,
    HeritagePlace,
    HistoricalSource,
    IksCategory,
    Itinerary,
    ItineraryPlace,
    PlaceIksMapping,
    PlaceImage,
    User,
)


from seed_catalog import seed_regional_catalog


def seed_database(db: Session) -> None:
    """Populate Mysuru base dataset and all Indian state heritage cities idempotently."""
    if db.query(City).filter(City.slug == "mysuru").first() is None:
        _seed_mysuru_base(db)

    categories_by_slug = {c.slug: c for c in db.query(HeritageCategory).all()}
    iks_by_slug = {k.slug: k for k in db.query(IksCategory).all()}
    if categories_by_slug and iks_by_slug:
        seed_regional_catalog(db, categories_by_slug, iks_by_slug)


def _seed_mysuru_base(db: Session) -> None:
    """Populate initial Mysuru heritage dataset."""

    users = [
        User(id=1, name="Aarav Rao", email="aarav@bharatheritage.local", role="explorer", preferred_language="en"),
        User(id=2, name="Dr. Meenakshi S", email="curator@bharatheritage.local", role="curator", preferred_language="kn"),
    ]
    db.add_all(users)
    db.flush()

    mysuru = City(
        id=1,
        name="Mysuru",
        slug="mysuru",
        state="Karnataka",
        country="India",
        latitude=12.2958,
        longitude=76.6394,
        tagline="Royal Heritage, Sacred Hills, Hydraulic Canals & Living Craft",
        description=(
            "Known historically as Mysore, Mysuru sits along a natural ridge dividing the Kaveri and Kabini river basins "
            "in southern Karnataka. Shaped by the Western Ganga, Hoysala, Vijayanagara, Wadiyar, and Hyder-Tipu eras, "
            "the city integrates Indo-Saracenic palaces, Dravidian hill temples, 19th-century engineered lake networks, "
            "manuscript archives, and traditional craft markets."
        ),
        best_season="October to March (Dasara & cool winter season)",
        hero_image_url="https://upload.wikimedia.org/wikipedia/commons/a/a7/Mysore_Palace_%289882063026%29.jpg",
        is_active=True,
    )
    db.add(mysuru)
    db.flush()

    categories = [
        HeritageCategory(id=1, name="Monuments & Palaces", slug="monuments-palaces", description="Royal palaces, mausoleums, and civic architectural landmarks.", icon_name="landmark"),
        HeritageCategory(id=2, name="Forts & Historic Precincts", slug="forts", description="Fortified river islands, ramparts, and military heritage complexes.", icon_name="shield"),
        HeritageCategory(id=3, name="Temples & Sacred Sites", slug="temples", description="Ancient shrines, hilltop temples, cathedral heritage, and sacred precincts.", icon_name="sparkles"),
        HeritageCategory(id=4, name="Museums & Archives", slug="museums", description="Art galleries, folklore museums, railway heritage, and manuscript institutes.", icon_name="library"),
        HeritageCategory(id=5, name="Heritage Streets & Markets", slug="heritage-streets", description="Historic bazaars, living craft corridors, and urban commons.", icon_name="store"),
        HeritageCategory(id=6, name="Cultural & Ecological Heritage", slug="cultural-attractions", description="Historic tanks, watershed systems, and cultural landscapes.", icon_name="trees"),
    ]
    db.add_all(categories)
    db.flush()

    iks_categories = [
        IksCategory(
            id=1,
            name="Traditional Indian Architecture & Vastu",
            slug="architecture-vastu",
            summary="Spatial orientation, mandapa-garbhagriha proportions, courtyard ventilation, and Indo-Saracenic structural synthesis.",
            historical_overview=(
                "Indian architectural treatises (Shilpa Shastras and Vastu Vidya) govern axial alignment, cardinal orientation, "
                "stepped gopuras, and climatic courtyards. In Mysuru, Dravidian temple geometry coexists with 19th-20th century "
                "Indo-Saracenic civic buildings that integrate cusped arches, chhatris, and courtyard airflow."
            ),
            icon_name="compass",
        ),
        IksCategory(
            id=2,
            name="Ancient Engineering & Construction Methods",
            slug="ancient-engineering",
            summary="Load-bearing stone joinery, teakwood framing, lime-mortar masonry, and raised-plinth thermal design.",
            historical_overview=(
                "Traditional builders across Karnataka mastered dry-stone interlocking blocks, lime-surkhi plastering, "
                "carved granite columns, and timber-framed pavilions elevated on stone platforms to resist monsoon moisture and thermal swings."
            ),
            icon_name="hammer",
        ),
        IksCategory(
            id=3,
            name="Water Conservation & Management",
            slug="water-conservation",
            summary="Gravity-fed feeder canals, cascading kere (tank) networks, and ridge-to-valley urban hydrology.",
            historical_overview=(
                "Mysuru lies along a ridge separating the Kaveri and Kabini basins. Historically, planners and engineers such as Dewan Purnaiah "
                "built gravity-flow feeder channels (such as the 25-km Purnaiah Nala) and interconnected tanks like Kukkarahalli Lake "
                "to capture ridge runoff for drinking water and irrigation."
            ),
            icon_name="droplets",
        ),
        IksCategory(
            id=4,
            name="Astronomy & Mathematics",
            slug="astronomy-mathematics",
            summary="Sacred geometric proportions, cardinal solar alignment, and calendrical festival traditions.",
            historical_overview=(
                "Temple layouts and ritual calendars in Karnataka reflect precise cardinal orientation (east-facing sanctums aligned toward sunrise), "
                "proportional grid geometry (Vastu Purusha Mandala), and lunisolar panchanga traditions governing annual celebrations."
            ),
            icon_name="sun",
        ),
        IksCategory(
            id=5,
            name="Sculpture & Traditional Arts",
            slug="sculpture-arts",
            summary="Hoysala-Wadiyar stone iconography, Mysore traditional painting, Dashavatara wood carving, and battle murals.",
            historical_overview=(
                "Mysuru is renowned for Mysore-style painting using natural pigments and gold leaf, intricate wood carving, temple stone sculpture, "
                "and narrative wall murals such as those at Daria Daulat Bagh and Jaganmohan Palace."
            ),
            icon_name="palette",
        ),
        IksCategory(
            id=6,
            name="Literature, Inscriptions & Manuscripts",
            slug="literature-manuscripts",
            summary="Palm-leaf preservation, Sanskrit and Kannada epigraphy, and foundational treatises on statecraft.",
            historical_overview=(
                "The Mysuru region preserves epigraphic stone records dating back to the 9th-century Western Ganga era and houses one of India's "
                "foremost manuscript repositories at the Oriental Research Institute, where Kautilya's Arthashastra palm-leaf manuscript was rediscovered and published in 1909."
            ),
            icon_name="scroll-text",
        ),
        IksCategory(
            id=7,
            name="Traditional Crafts & Textiles",
            slug="crafts-textiles",
            summary="Sandalwood carving, Mysore Mallige floriculture, rosewood inlay, and living bazaar trade networks.",
            historical_overview=(
                "Mysuru's royal patronage nurtured GI-recognized and heritage crafts—sandalwood carving, Mysore silk weaving, traditional perfumery, "
                "and regional flower cultivation—traded for over a century in living heritage markets like Devaraja Market."
            ),
            icon_name="scissors",
        ),
    ]
    db.add_all(iks_categories)
    db.flush()

    places = [
        HeritagePlace(
            id=1, city_id=1, category_id=1,
            name="Mysore Palace (Amba Vilas Palace)", slug="mysore-palace",
            short_summary="The iconic three-storey Indo-Saracenic royal palace of the Wadiyar dynasty, completed in 1912.",
            historical_background=(
                "An earlier wooden palace on this site dated back to the 14th century and underwent multiple rebuilds. "
                "After a devastating fire destroyed the wooden palace in 1897 during a royal wedding, Queen Regent Kempananjammanni Devi "
                "and Maharaja Krishnaraja Wadiyar IV commissioned a new palace. Designed by British architect Henry Irwin, construction took place between 1897 and 1912."
            ),
            historical_period="1897–1912 (site history from 14th century)",
            dynasty_or_patron="Wadiyar Dynasty (Queen Regent Kempananjammanni Devi & Maharaja Krishnaraja Wadiyar IV)",
            architectural_significance=(
                "Built in the Indo-Saracenic style combining Hindu, Islamic, Rajput, and Gothic revival elements. "
                "Constructed of fine grey granite with deep pink marble domes, the three-storey structure rises to a 145-foot central tower with a gilded dome. "
                "Its interiors feature the ornate Durbar Hall and the Kalyana Mantapa (marriage pavilion) with glazed tile floors and stained-glass ceilings."
            ),
            original_purpose="Official royal residence and ceremonial seat of the Maharajas of Mysore.",
            cultural_importance="Central venue of the historic Mysuru Dasara celebrations and one of the most visited heritage monuments in India.",
            latitude=12.3039, longitude=76.6547,
            address="Sayyaji Rao Road, Agrahara, Chamrajpura, Mysuru, Karnataka 570001",
            suggested_duration_mins=120, documented_timings=None,
            entry_notes="Verify current visiting hours and illumination schedule on mysorepalace.karnataka.gov.in.",
            is_popular=True, is_hidden_gem=False, uniqueness_category="Indo-Saracenic Royal Architecture",
            verification_status="verified",
            translations_json={
                "kn": {"name": "ಮೈಸೂರು ಅರಮನೆ (ಅಂಬಾ ವಿಲಾಸ ಅರಮನೆ)", "short_summary": "1912ರಲ್ಲಿ ಪೂರ್ಣಗೊಂಡ ಒಡೆಯರ್ ರಾಜವಂಶದ ಪ್ರಸಿದ್ಧ ಇಂಡೋ-ಸಾರ್ಸೆನಿಕ್ ಶೈಲಿಯ ಅರಮನೆ."},
                "hi": {"name": "मैसूर पैलेस (अम्बा विलास पैलेस)", "short_summary": "वाडियार राजवंश का प्रसिद्ध तीन मंजिला इंडो-सारसेनिक शाही महल, जो 1912 में पूर्ण हुआ।"},
                "ta": {"name": "மைசூர் அரண்மனை (அம்பா விலாஸ்)", "short_summary": "1912-ல் கட்டி முடிக்கப்பட்ட உடையார் வம்சத்தின் புகழ்பெற்ற இந்தோ-சரசனிக் அரண்மனை."},
                "te": {"name": "మైసూర్ ప్యాలెస్ (అంబా విలాస్ ప్యాలెస్)", "short_summary": "1912లో పూర్తయిన ఒడయార్ రాజవంశపు ప్రసిద్ధ ఇండో-సార్సెనిక్ రాజభవనం."},
            },
        ),
        HeritagePlace(
            id=2, city_id=1, category_id=4,
            name="Jaganmohan Palace & Sri Jayachamarajendra Art Gallery", slug="jaganmohan-palace",
            short_summary="1861 traditional Hindu-style royal palace turned art gallery housing Raja Ravi Varma works and Dashavatara doors.",
            historical_background=(
                "Constructed in 1861 by Maharaja Krishnaraja Wadiyar III as an alternative royal residence. "
                "When the main Mysore Palace was destroyed by fire in 1897, the royal family resided here for 15 years until 1912. "
                "It hosted the coronation of Krishnaraja Wadiyar IV in 1902 and early University of Mysore convocations before being converted into an art gallery in 1915."
            ),
            historical_period="1861 (converted to gallery in 1915)",
            dynasty_or_patron="Wadiyar Dynasty (Maharaja Krishnaraja Wadiyar III)",
            architectural_significance=(
                "Built in traditional Hindu architectural style with regional royal elements, the three-storey structure features intricate pillar and wall carvings. "
                "Its main wooden entrance door is carved with depictions of the Dashavatara (the ten incarnations of Vishnu). An external hall frontage was added around 1900 for large assemblies."
            ),
            original_purpose="Alternative royal residence, ceremonial venue, and later a public art gallery.",
            cultural_importance="Houses rare paintings by Raja Ravi Varma, traditional Mysore paintings, musical instruments, and royal artifacts.",
            latitude=12.3089, longitude=76.6494,
            address="Jaganmohan Palace Road, Subbarayanakere, Chamrajpura, Mysuru, Karnataka 570004",
            suggested_duration_mins=75, documented_timings=None,
            entry_notes="Verify gallery opening hours locally before visiting.",
            is_popular=True, is_hidden_gem=False, uniqueness_category="Traditional Art & Woodcraft Gallery",
            verification_status="verified",
            translations_json={
                "kn": {"name": "ಜಗನ್ಮೋಹನ ಅರಮನೆ ಮತ್ತು ಕಲಾ ಗ್ಯಾಲರಿ", "short_summary": "1861ರಲ್ಲಿ ನಿರ್ಮಿತವಾದ ಸಾಂಪ್ರದಾಯಿಕ ಅರಮನೆ; ರಾಜಾ ರವಿವರ್ಮರ ಚಿತ್ರಕಲೆಗಳ ಸಂಗ್ರಹಾಲಯ."},
                "hi": {"name": "जगनमोहन पैलेस और कला दीर्घा", "short_summary": "1861 में निर्मित पारंपरिक महल, जहाँ राजा रवि वर्मा की दुर्लभ पेंटिंग्स संग्रहीत हैं।"},
                "ta": {"name": "ஜெகன்மோகன் அரண்மனை கலைக்கூடம்", "short_summary": "1861-ல் கட்டப்பட்ட பாரம்பரிய அரண்மனை மற்றும் ராஜா ரவி வர்மா ஓவியக் காட்சிக்கூடம்."},
                "te": {"name": "జగన్మోహన్ ప్యాలెస్ ఆర్ట్ గ్యాలరీ", "short_summary": "1861లో నిర్మించిన సాంప్రదాయ రాజభవనం మరియు రాజా రవివర్మ చిత్రకళా సంగ్రహాలయం."},
            },
        ),
        HeritagePlace(
            id=3, city_id=1, category_id=3,
            name="St. Philomena's Cathedral", slug="st-philomenas-cathedral",
            short_summary="Towering Neo-Gothic cathedral inspired by Germany's Cologne Cathedral, with 175–187 ft twin spires.",
            historical_background=(
                "A small church was originally established on this site in 1843 by Maharaja Krishnaraja Wadiyar III to serve European and Eurasian residents of Mysore. "
                "As the congregation grew, Maharaja Krishnaraja Wadiyar IV laid the foundation stone for the present cathedral in 1933, and construction was completed in 1941."
            ),
            historical_period="1933–1941 (original church 1843)",
            dynasty_or_patron="Diocese of Mysore; patronage of Maharaja Krishnaraja Wadiyar IV",
            architectural_significance=(
                "Designed in Neo-Gothic style inspired by Cologne Cathedral in Germany, featuring twin spires rising roughly 175 to 187 feet, "
                "a cruciform floor plan, spacious nave, French stained-glass windows depicting biblical scenes, and a subterranean crypt containing a statue and relic of St. Philomena."
            ),
            original_purpose="Roman Catholic cathedral serving the Diocese of Mysore.",
            cultural_importance="Symbolizes Mysuru's historic multi-faith royal patronage and stands among the tallest churches in Asia.",
            latitude=12.3258, longitude=76.6564,
            address="Lourdes Nagar, Ashoka Road, Lashkar Mohalla, Mysuru, Karnataka 570001",
            suggested_duration_mins=45, documented_timings=None,
            entry_notes="Quiet attire expected inside the cathedral sanctuary.",
            is_popular=True, is_hidden_gem=False, uniqueness_category="Neo-Gothic Sacred Architecture",
            verification_status="verified",
            translations_json={
                "kn": {"name": "ಸೇಂಟ್ ಫಿಲೋಮಿನಾ ಚರ್ಚ್", "short_summary": "ಜರ್ಮನಿಯ ಕೊಲೊನ್ ಕೆಥೆಡ್ರಲ್ ಮಾದರಿಯ ನಿಯೋ-ಗೋಥಿಕ್ ಶೈಲಿಯ ಭವ್ಯ ಚರ್ಚ್."},
                "hi": {"name": "सेंट फिलोमेना कैथेड्रल", "short_summary": "1933–1941 के बीच निर्मित नियो-गॉथिक शैली का भव्य गिरजाघर।"},
                "ta": {"name": "புனித பிலோமினா பேராலயம்", "short_summary": "ஜெர்மனியின் கொலோன் தேவாலயத்தை ஒட்டி நியோ-கோதிக் பாணியில் கட்டப்பட்ட பேராலயம்."},
                "te": {"name": "సెయింట్ ఫిలోమినా కేథడ్రల్", "short_summary": "నియో-గోతిక్ శైలిలో ఎత్తైన జంట శిఖరాలతో నిర్మించిన చారిత్రక కేథడ్రల్."},
            },
        ),
        HeritagePlace(
            id=4, city_id=1, category_id=3,
            name="Chamundi Hill & Sri Chamundeshwari Temple", slug="chamundeshwari-temple",
            short_summary="Hilltop Shakti shrine at ~3,489 ft elevation, tutelary temple of the Mysuru Wadiyars.",
            historical_background=(
                "Perched atop Chamundi Hills at an elevation of around 3,489 feet, the shrine's origins date back over a thousand years "
                "with early associations to the Western Ganga and Hoysala periods. It gained major royal prominence after the rise of the Wadiyar dynasty in 1399. "
                "In 1827, Maharaja Krishnaraja Wadiyar III extensively renovated the temple, adding its tall gopura and gifting a silver Simha-vahana."
            ),
            historical_period="Over 1,000 years old; major 1827 renovation",
            dynasty_or_patron="Western Ganga / Hoysala roots; Wadiyar Dynasty patronage (Krishnaraja Wadiyar III)",
            architectural_significance="Classic Dravidian temple complex crowned by a multi-tiered pyramidal gopura (gateway tower) added in 1827, approached historically via a traditional stone stairway climbing the granite hill.",
            original_purpose="Sacred hilltop shrine dedicated to Goddess Chamundeshwari (Durga), tutelary deity of Mysuru.",
            cultural_importance="Central spiritual anchor of Mysuru's cultural identity and the traditional start of Mysuru Dasara festivities.",
            latitude=12.2725, longitude=76.6706,
            address="Chamundi Hill, Mysuru, Karnataka 570010",
            suggested_duration_mins=90, documented_timings=None,
            entry_notes="Verify darshan timings locally; accessible by road or traditional stone steps.",
            is_popular=True, is_hidden_gem=False, uniqueness_category="Sacred Hilltop & Dravidian Gopura",
            verification_status="verified",
            translations_json={
                "kn": {"name": "ಚಾಮುಂಡಿ ಬೆಟ್ಟ ಮತ್ತು ಶ್ರೀ ಚಾಮುಂಡೇಶ್ವರಿ ದೇವಸ್ಥಾನ", "short_summary": "ಸುಮಾರು 3,489 ಅಡಿ ಎತ್ತರದ ಬೆಟ್ಟದ ಮೇಲಿರುವ ಮೈಸೂರು ಒಡೆಯರ ಕುಲದೇವತೆ ದೇಗುಲ."},
                "hi": {"name": "चामुंडी हिल और श्री चामुंडेश्वरी मंदिर", "short_summary": "चामुंडी पहाड़ी पर स्थित प्राचीन शक्तिपीठ और मैसूर राजपरिवार की कुलदेवी का मंदिर।"},
                "ta": {"name": "சாமுண்டி மலை மற்றும் சாமுண்டீஸ்வரி கோயில்", "short_summary": "மலை உச்சியில் அமைந்துள்ள பழமையான திராவிட கட்டிடக்கலைக் கோயில்."},
                "te": {"name": "చాముండి హిల్ మరియు శ్రీ చాముండేశ్వరి దేవాలయం", "short_summary": "మైసూర్ రాజవంశీకుల కులదైవమైన శ్రీ చాముండేశ్వరి కొండపై వెలసిన ప్రాచీన ఆలయం."},
            },
        ),
        HeritagePlace(
            id=5, city_id=1, category_id=5,
            name="Devaraja Market", slug="devaraja-market",
            short_summary="Historic 1886 urban bazaar spanning ~3.7 acres above the Dewan Poornaiah Canal line.",
            historical_background=(
                "Named after the ruler Dodda Devaraja Wadiyar, the current market complex was formally established in 1886. "
                "Notably, the bazaar was constructed over an older feeder canal system (the Dewan Poornaiah Canal) that historically carried water toward the palace precinct."
            ),
            historical_period="Established 1886",
            dynasty_or_patron="Wadiyar Dynasty urban planning (named after Dodda Devaraja Wadiyar)",
            architectural_significance="Traditional colonnaded arcade market organized into specialized rows across roughly 3.7 acres, designed for natural cross-ventilation and shaded pedestrian trade in the historic city core.",
            original_purpose="Central municipal marketplace for agricultural produce, spices, flowers, and local crafts.",
            cultural_importance="Living heritage market famous for Mysore Mallige (jasmine), kumkum pigments, sandalwood crafts, and traditional commerce.",
            latitude=12.3089, longitude=76.6514,
            address="Sayyaji Rao Road, Devaraja Mohalla, Mysuru, Karnataka 570001",
            suggested_duration_mins=60, documented_timings=None,
            entry_notes="Best explored on foot during daytime market hours.",
            is_popular=True, is_hidden_gem=False, uniqueness_category="Living Craft Bazaar & Urban Commons",
            verification_status="verified",
            translations_json={
                "kn": {"name": "ದೇವರಾಜ ಮಾರುಕಟ್ಟೆ", "short_summary": "1886ರಲ್ಲಿ ಸ್ಥಾಪಿತವಾದ ಮೈಸೂರಿನ ಐತಿಹಾಸಿಕ ಮಾರುಕಟ್ಟೆ; ಮೈಸೂರು ಮಲ್ಲಿಗೆ ಮತ್ತು ಕುಂಕುಮಕ್ಕೆ ಪ್ರಸಿದ್ಧ."},
                "hi": {"name": "देवराज मार्केट", "short_summary": "1886 में स्थापित पारंपरिक बाजार, जो मैसूर मल्लिगे चमेली, मसालों और चंदन शिल्प के लिए प्रसिद्ध है।"},
                "ta": {"name": "தேவராஜா சந்தை", "short_summary": "1886-ல் நிறுவப்பட்ட பாரம்பரிய சந்தை; மைசூர் மல்லிகை மற்றும் சந்தன கைவினைப் பொருட்களுக்குப் புகழ்பெற்றது."},
                "te": {"name": "దేవరాజ మార్కెట్", "short_summary": "1886లో స్థాపించబడిన చారిత్రక బజార్; మైసూర్ మల్లిగె పువ్వులు, సుగంధ ద్రవ్యాలకు ప్రసిద్ధి."},
            },
        ),
        HeritagePlace(
            id=6, city_id=1, category_id=3,
            name="Sri Ranganathaswamy Temple, Srirangapatna", slug="ranganathaswamy-temple-srirangapatna",
            short_summary="9th-century Western Ganga river-island temple (894 CE), the Adi Ranga of the Pancharanga Kshetrams.",
            historical_background=(
                "Located on the river island of Srirangapatna along the Kaveri River, historical inscriptions date the temple to 894 CE "
                "during the Western Ganga dynasty under a local chief named Tirumalaiah. It subsequently received major architectural expansions "
                "and patronage from Hoysala ruler Vishnuvardhana, the Vijayanagara Empire, and the Wadiyar dynasty."
            ),
            historical_period="894 CE onwards (Western Ganga, Hoysala, Vijayanagara, Wadiyar)",
            dynasty_or_patron="Western Ganga Dynasty (Tirumalaiah), Hoysala, Vijayanagara & Wadiyars",
            architectural_significance="Large Dravidian temple complex with concentric prakaras (enclosures), a towering Vijayanagara-period gopura, carved stone pillared mandapas, and a sanctum housing Lord Ranganatha in a reclining posture.",
            original_purpose="Major Vaishnava shrine revered as Adi Ranga, the first of the five Pancharanga Kshetrams along the Kaveri.",
            cultural_importance="Anchors over 1,100 years of continuous South Indian temple architecture, epigraphy, and sacred river-island geography.",
            latitude=12.4139, longitude=76.7039,
            address="Srirangapatna, Mandya District, Karnataka 571438",
            suggested_duration_mins=75, documented_timings=None,
            entry_notes="Located ~18 km north of Mysuru city center; verify temple darshan timings locally.",
            is_popular=True, is_hidden_gem=False, uniqueness_category="9th-Century Epigraphic River-Island Temple",
            verification_status="verified",
            translations_json={
                "kn": {"name": "ಶ್ರೀ ರಂಗನಾಥಸ್ವಾಮಿ ದೇವಸ್ಥಾನ, ಶ್ರೀರಂಗಪಟ್ಟಣ", "short_summary": "ಕ್ರಿ.ಶ. 894ರ ಪಶ್ಚಿಮ ಗಂಗರ ಕಾಲದ ಶಾಸನೋಕ್ತ ಆದಿರಂಗ ದೇವಾಲಯ."},
                "hi": {"name": "श्री रंगनाथस्वामी मंदिर, श्रीरंगपटना", "short_summary": "894 ईस्वी के पश्चिमी गंग वंश के शिलालेखों से जुड़ा कावेरी नदी द्वीप स्थित प्राचीन मंदिर।"},
                "ta": {"name": "அரங்கநாதசுவாமி கோயில், ஸ்ரீரங்கப்பட்டினம்", "short_summary": "கி.பி. 894-ஆம் ஆண்டு மேலைக் கங்கர் காலத்து ஆதிரங்கத் திருத்தலம்."},
                "te": {"name": "శ్రీ రంగనాథస్వామి దేవాలయం, శ్రీరంగపట్నం", "short_summary": "క్రీ.శ. 894 నాటి పశ్చిమ గంగుల శాసనాలతో కూడిన ఆదిరంగ క్షేత్రం."},
            },
        ),
        HeritagePlace(
            id=7, city_id=1, category_id=2,
            name="Daria Daulat Bagh (Tipu Sultan's Summer Palace)", slug="daria-daulat-bagh",
            short_summary="1784 teakwood garden palace in Srirangapatna adorned with Mysore-style historical murals.",
            historical_background=(
                "Initiated by Hyder Ali around 1778 and completed by his son Tipu Sultan in 1784 in the fortified island town of Srirangapatna. "
                "Following the Fourth Anglo-Mysore War in 1799, British General Arthur Wellesley (later Duke of Wellington) resided here for a time. "
                "It now operates as an Archaeological Survey of India (ASI) site museum."
            ),
            historical_period="1778–1784",
            dynasty_or_patron="Hyder Ali and Tipu Sultan (Kingdom of Mysore)",
            architectural_significance="Built predominantly of teakwood atop a raised square stone platform inside a walled garden enclosure, blending Indo-Saracenic and Deccani timber pavilion architecture. Nearly every wall, pillar, and arch carries vibrant Mysore-style murals, including depictions of the Battle of Pollilur and contemporary court scenes.",
            original_purpose="Summer garden pavilion and administrative retreat inside Srirangapatna.",
            cultural_importance="Preserves rare late-18th-century historical murals and Tipu Sultan-era memorabilia.",
            latitude=12.4181, longitude=76.6967,
            address="Srirangapatna, Mandya District, Karnataka 571438",
            suggested_duration_mins=75, documented_timings=None,
            entry_notes="Maintained as an ASI museum; check ASI visiting hours locally.",
            is_popular=True, is_hidden_gem=False, uniqueness_category="Timber Pavilion & Historical Murals",
            verification_status="verified",
            translations_json={
                "kn": {"name": "ದರಿಯಾ ದೌಲತ್ ಬಾಗ್ (ಟಿಪ್ಪು ಬೇಸಿಗೆ ಅರಮನೆ)", "short_summary": "1784ರಲ್ಲಿ ಪೂರ್ಣಗೊಂಡ ತೇಗದ ಮರದ ಉದ್ಯಾನ ಅರಮನೆ ಮತ್ತು ಮೈಸೂರು ಶೈಲಿಯ ಭಿತ್ತಿಚಿತ್ರಗಳು."},
                "hi": {"name": "दरिया दौलत बाग (टीपू सुल्तान ग्रीष्मकालीन महल)", "short_summary": "1784 में निर्मित सागौन की लकड़ी का उद्यान महल, जिसमें ऐतिहासिक भित्ति चित्र हैं।"},
                "ta": {"name": "தரியா தௌலத் பாக்", "short_summary": "1784-ல் தேக்கு மரத்தால் கட்டப்பட்ட தோட்ட அரண்மனை மற்றும் மைசூர் சுவரோவியங்கள்."},
                "te": {"name": "దరియా దౌలత్ బాగ్ (టిప్పు వేసవి రాజభవనం)", "short_summary": "1784లో టేకు కలపతో నిర్మించిన ఉద్యాన భవనం మరియు మైసూర్ కుడ్యచిత్రాలు."},
            },
        ),
        HeritagePlace(
            id=8, city_id=1, category_id=1,
            name="Gumbaz (Mausoleum of Hyder Ali & Tipu Sultan)", slug="gumbaz-srirangapatna",
            short_summary="1782–1784 domed mausoleum in Srirangapatna with black granite pillars and stone jali screens.",
            historical_background=(
                "Constructed by Tipu Sultan between 1782 and 1784 as a mausoleum for his parents, Hyder Ali and Fakhr-Un-Nisa. "
                "After Tipu Sultan fell during the Siege of Srirangapatna in 1799, he was interred here beside his parents."
            ),
            historical_period="1782–1784 (interment of Tipu Sultan in 1799)",
            dynasty_or_patron="Tipu Sultan (Kingdom of Mysore)",
            architectural_significance="Set within a symmetrical landscaped garden, the square-plan mausoleum is topped by a bulbous dome and surrounded by corridors supported by polished black granite pillars, carved stone lattice (jali) windows, and walls bearing Tipu's tiger-stripe motif.",
            original_purpose="Royal family mausoleum complex.",
            cultural_importance="Key architectural and historical landmark of 18th-century Mysore history in Srirangapatna.",
            latitude=12.4100, longitude=76.7139,
            address="Ganjam, Srirangapatna, Mandya District, Karnataka 571438",
            suggested_duration_mins=45, documented_timings=None,
            entry_notes="Part of the Srirangapatna heritage circuit.",
            is_popular=False, is_hidden_gem=True, uniqueness_category="18th-Century Stone Jali & Funerary Architecture",
            verification_status="verified",
            translations_json={
                "kn": {"name": "ಗುಂಬಜ್, ಶ್ರೀರಂಗಪಟ್ಟಣ", "short_summary": "ಹೈದರ್ ಅಲಿ ಮತ್ತು ಟಿಪ್ಪು ಸುಲ್ತಾನ್ ಅವರ 1784ರ ಸಮಾಧಿ ಸ್ಮಾರಕ."},
                "hi": {"name": "गुम्बज़, श्रीरंगपटना", "short_summary": "1782–1784 में निर्मित हैदर अली और टीपू सुल्तान का मकबरा।"},
                "ta": {"name": "கும்பாஸ், ஸ்ரீரங்கப்பட்டினம்", "short_summary": "ஹைதர் அலி மற்றும் திப்பு சுல்தானின் 1784-ஆம் ஆண்டு கல்லறை மண்டபம்."},
                "te": {"name": "గుంబజ్, శ్రీరంగపట్నం", "short_summary": "హైదర్ అలీ మరియు టిప్పు సుల్తాన్ల 1784 నాటి స్మారక సమాధి."},
            },
        ),
        HeritagePlace(
            id=9, city_id=1, category_id=6,
            name="Kukkarahalli Lake & Dewan Poornaiah Canal Heritage", slug="kukkarahalli-lake",
            short_summary="1864 engineered urban lake historically fed by the 25-km gravity-flow Dewan Poornaiah Canal.",
            historical_background=(
                "Created in 1864 during the reign of Mummadi Krishnaraja Wadiyar to irrigate roughly 10,000 acres and supply drinking water to Mysuru. "
                "Its historic lifeline was the 25-km Dewan Poornaiah Canal (Purnaiah Nala), engineered by Mysuru's first Dewan Sir Krishnacharya Purnaiah "
                "to channel ridge runoff from the Yelawala highlands into city tanks."
            ),
            historical_period="Canal c. 1800s; Lake created 1864",
            dynasty_or_patron="Dewan Sir Krishnacharya Purnaiah & Maharaja Mummadi Krishnaraja Wadiyar",
            architectural_significance="Exemplifies ridge-and-valley watershed engineering: using natural elevation gradients between the Kaveri and Kabini divides, feeder channels and surplus weirs stored monsoon runoff without mechanical pumping.",
            original_purpose="Urban drinking-water reservoir, agricultural irrigation tank, and flood buffer.",
            cultural_importance="A living classroom of traditional South Indian urban hydrology (Kere systems), now protected as an ecological heritage zone inside the University of Mysore campus.",
            latitude=12.3000, longitude=76.6300,
            address="Manasagangotri Campus, Mysuru, Karnataka 570006",
            suggested_duration_mins=60, documented_timings=None,
            entry_notes="Public walking trail around the lake bund; ideal in morning or late afternoon.",
            is_popular=False, is_hidden_gem=True, uniqueness_category="Traditional Hydraulic Engineering (Kere & Canal)",
            verification_status="verified",
            translations_json={
                "kn": {"name": "ಕುಕ್ಕರಹಳ್ಳಿ ಕೆರೆ ಮತ್ತು ದಿವಾನ್ ಪೂರ್ಣಯ್ಯ ನಾಲೆ", "short_summary": "1864ರಲ್ಲಿ ನಿರ್ಮಿತವಾದ ಕೆರೆ ಮತ್ತು ಗುರುತ್ವಾಕರ್ಷಣೆಯ ದಿವಾನ್ ಪೂರ್ಣಯ್ಯ ಕಾಲುವೆ ಪರಂಪರೆ."},
                "hi": {"name": "कुक्करहल्ली झील और दीवान पूर्णैया नहर", "short_summary": "1864 में निर्मित ऐतिहासिक झील, जो 25 किमी लंबी गुरुत्वाकर्षण नहर से पोषित होती थी।"},
                "ta": {"name": "குக்கரஹள்ளி ஏரி மற்றும் பூர்ணையா கால்வாய்", "short_summary": "1864-ல் உருவாக்கப்பட்ட ஏரி மற்றும் பாரம்பரிய ஈர்ப்பு விசை நீர் மேலாண்மை."},
                "te": {"name": "కుక్కరహళ్లి సరస్సు మరియు దీవాన్ పూర్ణయ్య కాలువ", "short_summary": "1864లో నిర్మించిన చారిత్రక సరస్సు మరియు గురుత్వాకర్షణ నీటిపారుదల వ్యవస్థ."},
            },
        ),
        HeritagePlace(
            id=10, city_id=1, category_id=4,
            name="Oriental Research Institute (Jubilee Hall)", slug="oriental-research-institute",
            short_summary="1891 manuscript archive in Jubilee Hall where Kautilya's Arthashastra was rediscovered in 1909.",
            historical_background=(
                "Housed in the historic Jubilee Hall (completed in 1887 for Queen Victoria's Golden Jubilee), the institute was founded in 1891 "
                "as the Government Oriental Library under Maharaja Chamarajendra Wadiyar X, integrated into the University of Mysore in 1916, "
                "and renamed the Oriental Research Institute in 1943. In 1909, Dr. R. Shama Sastri discovered and first published Kautilya's Arthashastra from palm-leaf manuscripts preserved here."
            ),
            historical_period="Building 1887; Institute founded 1891",
            dynasty_or_patron="Maharaja Chamarajendra Wadiyar X & University of Mysore",
            architectural_significance="Classical Greco-Roman inspired civic hall featuring Corinthian pillars and a central arched rotunda designed to house and ventilate archival collections.",
            original_purpose="Repository, conservation center, and research library for Sanskrit, Kannada, and regional manuscripts.",
            cultural_importance="Preserves tens of thousands of rare palm-leaf and paper manuscripts, making Mysuru globally significant in Indology and classical Indian statecraft studies.",
            latitude=12.3064, longitude=76.6403,
            address="Kautilya Circle, Krishnaraja Boulevard, Mysuru, Karnataka 570005",
            suggested_duration_mins=60, documented_timings=None,
            entry_notes="Academic archive; verify public exhibition access with University of Mysore.",
            is_popular=False, is_hidden_gem=True, uniqueness_category="Manuscript Conservation & Classical Knowledge",
            verification_status="verified",
            translations_json={
                "kn": {"name": "ಪ್ರಾಚ್ಯ ವಿದ್ಯಾ ಸಂಶೋಧನಾಲಯ (ORI)", "short_summary": "1909ರಲ್ಲಿ ಕೌಟಿಲ್ಯನ ಅರ್ಥಶಾಸ್ತ್ರದ ತಾಳೆಗರಿ ಹಸ್ತಪ್ರತಿ ಪತ್ತೆಯಾದ ಜ್ಞಾನ ಭಂಡಾರ."},
                "hi": {"name": "प्राच्य विद्या शोध संस्थान (ORI)", "short_summary": "1891 में स्थापित पांडुलिपि संग्रहालय, जहाँ 1909 में कौटिल्य का अर्थशास्त्र खोजा गया।"},
                "ta": {"name": "கீழ்த்திசை ஆய்வு நிறுவனம் (ORI)", "short_summary": "1909-ல் கௌடில்யரின் அர்த்தசாஸ்திர ஓலைச்சுவடி கண்டெடுக்கப்பட்ட ஆய்வு மையம்."},
                "te": {"name": "ఓరియంటల్ రీసెర్చ్ ఇన్‌స్టిట్యూట్ (ORI)", "short_summary": "1909లో కౌటిల్యుని అర్థశాస్త్ర తాళపత్ర గ్రంథం వెలుగులోకి వచ్చిన పరిశోధనా కేంద్రం."},
            },
        ),
        HeritagePlace(
            id=11, city_id=1, category_id=4,
            name="Jayalakshmi Vilas Mansion (Folklore Museum)", slug="jayalakshmi-vilas-mansion",
            short_summary="1905 hillock mansion overlooking Kukkarahalli Lake, now housing Karnataka's noted Folklore Museum.",
            historical_background=(
                "Built in 1905 during the reign of Maharaja Krishnaraja Wadiyar IV for Princess Jayalakshmi Ammani, eldest daughter of Chamaraja Wadiyar. "
                "Acquired by the University of Mysore in 1959 under the visionary leadership of poet Kuvempu to anchor the Manasagangotri campus, "
                "it was later restored and houses a comprehensive ethnographic and folklore museum."
            ),
            historical_period="1905 (acquired by University of Mysore in 1959)",
            dynasty_or_patron="Wadiyar Dynasty (Krishnaraja Wadiyar IV); University of Mysore",
            architectural_significance="Combines Classical European colonnades (Ionic and Corinthian columns) with traditional Indian interior courtyards and a central stained-glass dome, sited atop a ridge overlooking Kukkarahalli Lake.",
            original_purpose="Royal mansion converted into an academic heritage and folklore museum.",
            cultural_importance="Exhibits thousands of regional folk artifacts, Yakshagana costumes, wooden sculptures, agricultural tools, and royal memorabilia.",
            latitude=12.3111, longitude=76.6250,
            address="Manasagangotri Campus, University of Mysore, Mysuru, Karnataka 570006",
            suggested_duration_mins=75, documented_timings=None,
            entry_notes="Check University of Mysore museum hours locally.",
            is_popular=False, is_hidden_gem=True, uniqueness_category="Folklore Ethnography & Courtyard Mansion",
            verification_status="verified",
            translations_json={
                "kn": {"name": "ಜಯಲಕ್ಷ್ಮಿ ವಿಲಾಸ ಅರಮನೆ (ಜಾನಪದ ವಸ್ತುಸಂಗ್ರಹಾಲಯ)", "short_summary": "1905ರ ಅರಮನೆ; ಪ್ರಸ್ತುತ ಮೈಸೂರು ವಿಶ್ವವಿದ್ಯಾಲಯದ ಜಾನಪದ ವಸ್ತುಸಂಗ್ರಹಾಲಯ."},
                "hi": {"name": "जयलक्ष्मी विलास मेंशन (लोक कला संग्रहालय)", "short_summary": "1905 में निर्मित हवेली, जो अब कर्नाटक की समृद्ध लोक संस्कृति का संग्रहालय है।"},
                "ta": {"name": "ஜெயலட்சுமி விலாஸ் மாளிகை (நாட்டுப்புற அருங்காட்சியகம்)", "short_summary": "1905-ல் கட்டப்பட்ட மாளிகை மற்றும் நாட்டுப்புறக் கலை அருங்காட்சியகம்."},
                "te": {"name": "జయలక్ష్మి విలాస్ మాన్షన్ (జానపద మ్యూజియం)", "short_summary": "1905లో నిర్మించిన రాజభవనం; ప్రస్తుతం జానపద కళా మ్యూజియంగా ఉంది."},
            },
        ),
        HeritagePlace(
            id=12, city_id=1, category_id=4,
            name="Mysuru Rail Museum", slug="mysuru-rail-museum",
            short_summary="Established in 1979, India's second-oldest railway museum preserving Mysore State Railway royal carriages.",
            historical_background=(
                "Established in 1979 by Indian Railways (with key initiative by P.M. Joseph), this open-air museum on KRS Road is the second-oldest railway museum in India after New Delhi. "
                "It documents the development of railways in southern India and the erstwhile Mysore State Railways."
            ),
            historical_period="Established 1979 (exhibits from 1899 onwards)",
            dynasty_or_patron="Indian Railways / erstwhile Mysore State Railways",
            architectural_significance="Outdoor heritage yard and pavilion complex featuring the Sri Ranga Pavilion, vintage steam locomotives (such as ES 506 and YP-2511), a 1925 Austin rail-motor car, and the Maharani's Saloon carriage dating to 1899.",
            original_purpose="Transport and industrial heritage museum.",
            cultural_importance="Showcases royal craftsmanship applied to railway engineering and the connectivity history of the Mysore Kingdom.",
            latitude=12.3163, longitude=76.6433,
            address="KRS Road, opposite CFTRI Gate, Mysuru, Karnataka 570020",
            suggested_duration_mins=60, documented_timings=None,
            entry_notes="Verify museum timings locally.",
            is_popular=False, is_hidden_gem=True, uniqueness_category="Industrial & Royal Transport Heritage",
            verification_status="verified",
            translations_json={
                "kn": {"name": "ಮೈಸೂರು ರೈಲು ವಸ್ತುಸಂಗ್ರಹಾಲಯ", "short_summary": "1979ರಲ್ಲಿ ಸ್ಥಾಪಿತವಾದ ಭಾರತದ ಎರಡನೇ ಅತ್ಯಂತ ಹಳೆಯ ರೈಲು ಮ್ಯೂಸಿಯಂ."},
                "hi": {"name": "मैसूर रेल संग्रहालय", "short_summary": "1979 में स्थापित भारत का दूसरा सबसे पुराना रेल संग्रहालय, जहाँ 1899 का शाही कोच है।"},
                "ta": {"name": "மைசூர் ரயில் அருங்காட்சியகம்", "short_summary": "1979-ல் நிறுவப்பட்ட இந்தியாவின் இரண்டாவது பழமையான ரயில் அருங்காட்சியகம்."},
                "te": {"name": "మైసూర్ రైల్ మ్యూజియం", "short_summary": "1979లో స్థాపించబడిన భారతదేశపు రెండవ అతి పురాతన రైలు మ్యూజియం."},
            },
        ),
    ]
    db.add_all(places)
    db.flush()

    mappings = [
        PlaceIksMapping(place_id=1, iks_category_id=1, connection_title="Indo-Saracenic Spatial Synthesis & Courtyard Climate Control", explanation="Mysore Palace integrates Hindu temple plinth proportions, Rajput chhatris, and Islamic cusped arches around central open courtyards that regulate interior light and airflow.", historical_context="Designed by Henry Irwin between 1897 and 1912 under Wadiyar patronage after the 1897 palace fire.", supporting_reference="Official Mysore Palace Portal & Wikipedia Architecture Record", reference_url="http://mysorepalace.karnataka.gov.in/"),
        PlaceIksMapping(place_id=1, iks_category_id=5, connection_title="Kalyana Mantapa Glass, Cast-Iron & Mysore Artistic Guilds", explanation="The Kalyana Mantapa features stained-glass ceilings, glazed floor tiles, and ornate carved pillars crafted by regional artisans alongside royal portraits and processional art.", historical_context="Completed in 1912 as the ceremonial wedding and royal assembly pavilion inside Amba Vilas.", supporting_reference="Mysore Palace Official Architecture Overview", reference_url="http://mysorepalace.karnataka.gov.in/"),
        PlaceIksMapping(place_id=2, iks_category_id=5, connection_title="Dashavatara Carved Timber Doors & Mysore Painting Heritage", explanation="Jaganmohan Palace preserves intricate Dashavatara wood carvings on its main portal and houses rare Raja Ravi Varma and traditional Mysore-style paintings.", historical_context="Built in 1861 and converted into the Sri Jayachamarajendra Art Gallery in 1915.", supporting_reference="Mysuru District Administration & Karnataka Tourism", reference_url="https://mysuru.nic.in/"),
        PlaceIksMapping(place_id=4, iks_category_id=1, connection_title="Dravidian Hilltop Vastu & Stepped Gopura Geometry", explanation="The Chamundeshwari Temple aligns its sanctum and stepped gopura along traditional Dravidian axial proportions atop Chamundi Hill (~3,489 ft).", historical_context="Ancient shrine roots expanded under Wadiyar patronage, notably the 1827 gopura built by Krishnaraja Wadiyar III.", supporting_reference="Chamundeshwari Temple Historical Record", reference_url="https://en.wikipedia.org/wiki/Chamundeshwari_Temple"),
        PlaceIksMapping(place_id=4, iks_category_id=4, connection_title="Hilltop Axial Orientation & Traditional Calendrical Festivals", explanation="The east-facing hilltop temple anchors Mysuru's lunisolar festival calendar, culminating in the Navaratri / Dasara rituals.", historical_context="Wadiyar state rituals connected celestial-calendar observances with civic processions from Chamundi Hill to the Palace.", supporting_reference="Mysuru District Heritage Record", reference_url="https://mysuru.nic.in/"),
        PlaceIksMapping(place_id=5, iks_category_id=7, connection_title="Living Craft & Floriculture Bazaar (Mysore Mallige & Sandalwood)", explanation="Devaraja Market sustains regional craftspeople, traditional Mysore Mallige (jasmine) growers, natural pigment vendors, and sandalwood artisans in specialized bazaar lanes.", historical_context="Formally established in 1886 and named after Dodda Devaraja Wadiyar.", supporting_reference="Devaraja Market Historical Overview", reference_url="https://en.wikipedia.org/wiki/Devaraja_Market"),
        PlaceIksMapping(place_id=5, iks_category_id=3, connection_title="Urban Market Siting Above the Dewan Poornaiah Canal", explanation="The 1886 market structure was built directly over the historic Dewan Poornaiah Canal corridor that once conveyed water toward the palace core.", historical_context="Demonstrates 19th-century layered urban water-and-commerce infrastructure in Mysuru.", supporting_reference="Devaraja Market Infrastructure Record", reference_url="https://en.wikipedia.org/wiki/Devaraja_Market"),
        PlaceIksMapping(place_id=6, iks_category_id=2, connection_title="River-Island Stone Masonry & Multi-Dynasty Structural Expansion", explanation="Ranganathaswamy Temple showcases dry-stone granite pillar engineering and concentric enclosures built across Western Ganga, Hoysala, and Vijayanagara eras.", historical_context="Dated by inscriptions to 894 CE under Western Ganga chief Tirumalaiah.", supporting_reference="Srirangapatna Ranganathaswamy Epigraphic Record", reference_url="https://en.wikipedia.org/wiki/Ranganathaswamy_Temple,_Srirangapatna"),
        PlaceIksMapping(place_id=6, iks_category_id=6, connection_title="9th-Century Stone Inscriptions & Pancharanga Sacred Literature", explanation="Stone inscriptions at the temple provide primary epigraphic evidence of Western Ganga patronage in 894 CE and later Hoysala grants.", historical_context="Recognized as Adi Ranga, the first of the Pancharanga Kshetrams along the Kaveri.", supporting_reference="Ranganathaswamy Temple History", reference_url="https://en.wikipedia.org/wiki/Ranganathaswamy_Temple,_Srirangapatna"),
        PlaceIksMapping(place_id=7, iks_category_id=2, connection_title="Elevated Stone-Plinth Teakwood Pavilion Engineering", explanation="Daria Daulat Bagh elevates its teakwood frame atop a stone platform to prevent ground-moisture decay and encourage natural breeze circulation.", historical_context="Built 1778–1784 by Hyder Ali and Tipu Sultan inside a walled garden.", supporting_reference="Daria Daulat Bagh ASI & Historical Record", reference_url="https://en.wikipedia.org/wiki/Daria_Daulat_Bagh"),
        PlaceIksMapping(place_id=7, iks_category_id=5, connection_title="Mysore-Style Narrative Battle Murals", explanation="Every wall, pillar, and ceiling bay displays intricate Mysore-style mineral-pigment murals depicting the Battle of Pollilur and 18th-century courtly life.", historical_context="Restored and preserved as a rare surviving corpus of 18th-century Deccan-Mysore secular mural painting.", supporting_reference="Daria Daulat Bagh Architectural & Art Record", reference_url="https://en.wikipedia.org/wiki/Daria_Daulat_Bagh"),
        PlaceIksMapping(place_id=8, iks_category_id=2, connection_title="Polished Black Granite Colonnade & Stone Jali Craft", explanation="The Gumbaz combines structural load-bearing black granite columns with intricately pierced stone lattice (jali) screens for diffused daylight and ventilation.", historical_context="Constructed between 1782 and 1784 by Tipu Sultan in Srirangapatna.", supporting_reference="Gumbaz Srirangapatna Record", reference_url="https://en.wikipedia.org/wiki/Gumbaz,_Srirangapatna"),
        PlaceIksMapping(place_id=9, iks_category_id=3, connection_title="Gravity-Fed Ridge-to-Tank Hydraulics (Dewan Poornaiah Canal)", explanation="Kukkarahalli Lake (1864) and the 25-km Dewan Poornaiah Canal demonstrate gravity-flow catchment engineering across the Kaveri-Kabini ridge without mechanical pumps.", historical_context="Engineered to channel Yelawala ridge monsoon runoff into urban tanks for irrigation of ~10,000 acres and city water supply.", supporting_reference="Kukkarahalli Lake & Purnaiah Canal Studies", reference_url="https://en.wikipedia.org/wiki/Kukkarahalli_lake"),
        PlaceIksMapping(place_id=10, iks_category_id=6, connection_title="Palm-Leaf Manuscript Conservation & Rediscovery of Arthashastra", explanation="ORI preserves tens of thousands of palm-leaf and paper manuscripts in Sanskrit and Kannada, famously yielding Kautilya's Arthashastra in 1909.", historical_context="Founded in 1891 in Jubilee Hall (1887) under Maharaja Chamarajendra Wadiyar X.", supporting_reference="Oriental Research Institute Mysore Archive", reference_url="https://en.wikipedia.org/wiki/Oriental_Research_Institute_Mysore"),
        PlaceIksMapping(place_id=11, iks_category_id=1, connection_title="Courtyard Mansion Planning & Ridge Topographic Siting", explanation="Jayalakshmi Vilas Mansion pairs European Classical colonnades with traditional Indian central courtyards atop a ridge overlooking Kukkarahalli Lake.", historical_context="Built in 1905 and preserved as the University of Mysore Folklore Museum.", supporting_reference="University of Mysore / Jayalakshmi Vilas Record", reference_url="https://en.wikipedia.org/wiki/Jayalakshmi_Vilas_Mansion"),
        PlaceIksMapping(place_id=12, iks_category_id=7, connection_title="Royal Coach Craftsmanship & Mysore State Industrial Heritage", explanation="The 1899 Maharani's Saloon carriage illustrates how Mysuru's woodcraft and interior artistry adapted into late-19th-century railway engineering.", historical_context="Preserved at India's second-oldest railway museum, established in 1979.", supporting_reference="Mysuru Rail Museum Record", reference_url="https://en.wikipedia.org/wiki/Railway_Museum,_Mysore"),
    ]
    db.add_all(mappings)

    sources = [
        HistoricalSource(place_id=1, title="Mysore Palace Official Portal", publisher="Government of Karnataka - Mysore Palace Board", source_type="official_portal", source_url="http://mysorepalace.karnataka.gov.in/", accessed_note="Official history and architectural overview", is_verified=True),
        HistoricalSource(place_id=1, title="Mysore Palace - Historical & Architectural Reference", publisher="Wikipedia", source_type="encyclopedia", source_url="https://en.wikipedia.org/wiki/Mysore_Palace", accessed_note="Dates, architect Henry Irwin, dimensions", is_verified=True),
        HistoricalSource(place_id=2, title="Mysuru District Official Tourism Page - Jaganmohan Palace", publisher="District Administration Mysuru (NIC)", source_type="municipal", source_url="https://mysuru.nic.in/", accessed_note="Official district heritage listing", is_verified=True),
        HistoricalSource(place_id=2, title="Jaganmohan Palace - History & Art Gallery", publisher="Wikipedia", source_type="encyclopedia", source_url="https://en.wikipedia.org/wiki/Jaganmohan_Palace", accessed_note="1861 construction and 1915 gallery conversion", is_verified=True),
        HistoricalSource(place_id=3, title="St. Philomena's Cathedral Official Website", publisher="Diocese of Mysore", source_type="official_portal", source_url="https://mysorestphilomenachurch.com/", accessed_note="1843 origins and 1933-1941 cathedral history", is_verified=True),
        HistoricalSource(place_id=3, title="St. Philomena's Cathedral, Mysore", publisher="Wikipedia", source_type="encyclopedia", source_url="https://en.wikipedia.org/wiki/St._Philomena%27s_Cathedral,_Mysore", accessed_note="Neo-Gothic spires and Cologne inspiration", is_verified=True),
        HistoricalSource(place_id=4, title="Chamundeshwari Temple - History & Gopura", publisher="Wikipedia", source_type="encyclopedia", source_url="https://en.wikipedia.org/wiki/Chamundeshwari_Temple", accessed_note="Elevation, 1399 Wadiyar rise, 1827 renovation", is_verified=True),
        HistoricalSource(place_id=5, title="Devaraja Market Heritage Record", publisher="Wikipedia", source_type="encyclopedia", source_url="https://en.wikipedia.org/wiki/Devaraja_Market", accessed_note="1886 establishment over Dewan Poornaiah Canal", is_verified=True),
        HistoricalSource(place_id=6, title="Ranganathaswamy Temple, Srirangapatna", publisher="Wikipedia", source_type="encyclopedia", source_url="https://en.wikipedia.org/wiki/Ranganathaswamy_Temple,_Srirangapatna", accessed_note="894 CE Western Ganga inscription & dynasties", is_verified=True),
        HistoricalSource(place_id=7, title="Daria Daulat Bagh - Tipu Sultan's Summer Palace", publisher="Wikipedia", source_type="encyclopedia", source_url="https://en.wikipedia.org/wiki/Daria_Daulat_Bagh", accessed_note="1778-1784 teakwood pavilion & Battle of Pollilur murals", is_verified=True),
        HistoricalSource(place_id=8, title="Gumbaz, Srirangapatna", publisher="Wikipedia", source_type="encyclopedia", source_url="https://en.wikipedia.org/wiki/Gumbaz,_Srirangapatna", accessed_note="1782-1784 mausoleum & 1799 interment", is_verified=True),
        HistoricalSource(place_id=9, title="Kukkarahalli Lake & Purnaiah Canal Hydrology", publisher="Wikipedia", source_type="encyclopedia", source_url="https://en.wikipedia.org/wiki/Kukkarahalli_lake", accessed_note="1864 creation and watershed significance", is_verified=True),
        HistoricalSource(place_id=10, title="Oriental Research Institute, Mysore", publisher="Wikipedia", source_type="encyclopedia", source_url="https://en.wikipedia.org/wiki/Oriental_Research_Institute_Mysore", accessed_note="1891 founding and 1909 Arthashastra publication", is_verified=True),
        HistoricalSource(place_id=11, title="Jayalakshmi Vilas Mansion", publisher="Wikipedia", source_type="encyclopedia", source_url="https://en.wikipedia.org/wiki/Jayalakshmi_Vilas_Mansion", accessed_note="1905 construction and University of Mysore folklore museum", is_verified=True),
        HistoricalSource(place_id=11, title="University of Mysore Heritage Portal", publisher="University of Mysore", source_type="academic", source_url="https://www.uni-mysore.ac.in/", accessed_note="Campus stewardship of Jayalakshmi Vilas Mansion", is_verified=True),
        HistoricalSource(place_id=12, title="Railway Museum, Mysore", publisher="Wikipedia", source_type="encyclopedia", source_url="https://en.wikipedia.org/wiki/Railway_Museum,_Mysore", accessed_note="1979 establishment and 1899 Maharani Saloon", is_verified=True),
    ]
    db.add_all(sources)

    images = [
        PlaceImage(place_id=1, image_url="https://upload.wikimedia.org/wikipedia/commons/a/a7/Mysore_Palace_%289882063026%29.jpg", caption="Mysore Palace (Amba Vilas) facade and central gilded tower", attribution="Wikimedia Commons", is_primary=True, display_order=1),
        PlaceImage(place_id=2, image_url="https://upload.wikimedia.org/wikipedia/commons/5/59/Jaganmohan_Palace.JPG", caption="Jaganmohan Palace exterior and Sri Jayachamarajendra Art Gallery", attribution="Wikimedia Commons", is_primary=True, display_order=1),
        PlaceImage(place_id=3, image_url="https://upload.wikimedia.org/wikipedia/commons/2/2b/St._Philomenas_Church_in_Mysore.jpg", caption="Twin Neo-Gothic spires of St. Philomena's Cathedral, Mysuru", attribution="Wikimedia Commons", is_primary=True, display_order=1),
        PlaceImage(place_id=4, image_url="https://upload.wikimedia.org/wikipedia/commons/b/b7/Chamundeshwari_Temple_%28Mysuru%29.jpg", caption="Gopura of Sri Chamundeshwari Temple atop Chamundi Hill", attribution="Wikimedia Commons", is_primary=True, display_order=1),
        PlaceImage(place_id=5, image_url="https://upload.wikimedia.org/wikipedia/commons/7/75/Mysore_-_Devaraja_Mohalla.jpg", caption="Devaraja Market heritage streetscape in central Mysuru", attribution="Wikimedia Commons", is_primary=True, display_order=1),
        PlaceImage(place_id=6, image_url="https://upload.wikimedia.org/wikipedia/commons/5/50/Ranganathaswamy_Temple%2C_Srirangapatna.jpg", caption="Sri Ranganathaswamy Temple gopura at Srirangapatna", attribution="Wikimedia Commons", is_primary=True, display_order=1),
        PlaceImage(place_id=7, image_url="https://upload.wikimedia.org/wikipedia/commons/c/c6/Daria_Daulat_Bagh%2C_Srirangapatna%2C_Mysuru.jpg", caption="Daria Daulat Bagh teakwood garden pavilion in Srirangapatna", attribution="Wikimedia Commons", is_primary=True, display_order=1),
        PlaceImage(place_id=8, image_url="https://upload.wikimedia.org/wikipedia/commons/6/69/Gumbaj_containing_tomb_of_Tipu_Sultan%2C_Srirangapatna.jpg", caption="Gumbaz mausoleum of Hyder Ali and Tipu Sultan in Srirangapatna", attribution="Wikimedia Commons", is_primary=True, display_order=1),
        PlaceImage(place_id=9, image_url="https://upload.wikimedia.org/wikipedia/commons/b/b9/Kukkarahalli_Lake.jpg", caption="Kukkarahalli Lake traditional urban tank in Mysuru", attribution="Wikimedia Commons", is_primary=True, display_order=1),
        PlaceImage(place_id=10, image_url="https://upload.wikimedia.org/wikipedia/commons/a/aa/Oriental_Research_Institute%2C_Mysore_03.jpg", caption="Jubilee Hall housing the Oriental Research Institute, Mysuru", attribution="Wikimedia Commons", is_primary=True, display_order=1),
        PlaceImage(place_id=11, image_url="https://upload.wikimedia.org/wikipedia/commons/3/37/JayalakshmiVilasMansion.JPG", caption="Jayalakshmi Vilas Mansion at Manasagangotri, Mysuru", attribution="Wikimedia Commons", is_primary=True, display_order=1),
        PlaceImage(place_id=12, image_url="https://upload.wikimedia.org/wikipedia/commons/0/0d/Rail_Museum_Mysore.jpg", caption="Mysuru Rail Museum vintage locomotives and pavilion", attribution="Wikimedia Commons", is_primary=True, display_order=1),
    ]
    db.add_all(images)

    sample_itinerary = Itinerary(
        id=1,
        city_id=1,
        user_id=1,
        title="4-Hour Mysuru Royal & Knowledge Walk",
        available_hours=4.0,
        interests_json=["architecture", "history", "manuscripts", "culture"],
        total_estimated_distance_km=1.91,
        total_estimated_duration_mins=255,
        notes="Sample half-day route connecting Mysore Palace, Devaraja Market, Jaganmohan Palace, and Oriental Research Institute. Distances and times are estimates.",
    )
    db.add(sample_itinerary)
    db.flush()

    db.add_all([
        ItineraryPlace(itinerary_id=1, place_id=1, visit_order=1, estimated_duration_mins=90, distance_from_prev_km=0.0, notes="Start at Mysore Palace courtyard and Durbar Hall"),
        ItineraryPlace(itinerary_id=1, place_id=5, visit_order=2, estimated_duration_mins=45, distance_from_prev_km=0.66, notes="Walk north along Sayyaji Rao Road to Devaraja Market"),
        ItineraryPlace(itinerary_id=1, place_id=2, visit_order=3, estimated_duration_mins=60, distance_from_prev_km=0.22, notes="Visit Jaganmohan Palace art gallery and Dashavatara doors"),
        ItineraryPlace(itinerary_id=1, place_id=10, visit_order=4, estimated_duration_mins=60, distance_from_prev_km=1.03, notes="Conclude at Oriental Research Institute (Jubilee Hall)"),
    ])

    submissions = [
        CommunitySubmission(
            city_id=1, submitted_by_user_id=1, submitter_name="Kavya Hegde", submitter_email="kavya@example.org",
            place_name="Karanji Lake & Traditional Bund System", category_name="Cultural & Ecological Heritage",
            uniqueness_category="Urban Bird Sanctuary & Cascading Tank", locality="Siddhartha Layout, Mysuru",
            latitude=12.30278, longitude=76.67361,
            description="Historic tank located at the foothills of Chamundi Hill, integrated into Mysuru's watershed and ecological heritage.",
            historical_claim="Part of the historic Mysuru tank network catching runoff from Chamundi Hill.",
            iks_relevance="Water conservation and management (cascading kere hydrology).",
            reference_notes="Municipal watershed maps and Mysuru biodiversity records.",
            verification_status="verified", reviewer_notes="Coordinates and watershed context verified by editorial team.",
        ),
        CommunitySubmission(
            city_id=1, submitted_by_user_id=None, submitter_name="Raghavendra M", submitter_email="raghav@example.org",
            place_name="Lansdowne Building (1892 Heritage Arcade)", category_name="Heritage Streets & Markets",
            uniqueness_category="Victorian-Mysore Civic Bazaar", locality="Sayyaji Rao Road, Mysuru",
            latitude=12.3075, longitude=76.6525,
            description="Historic late-19th-century commercial arcade near Devaraja Market built during Wadiyar civic modernization.",
            historical_claim="Reportedly built in 1892 to commemorate Lord Lansdowne's visit.",
            iks_relevance="Traditional urban commercial planning and lime-brick arch construction.",
            reference_notes="Needs archival date confirmation from Mysuru Municipal Corporation heritage list.",
            verification_status="under_review", reviewer_notes="Awaiting cross-check with Mysuru Heritage Conservation Committee register.",
        ),
        CommunitySubmission(
            city_id=1, submitted_by_user_id=None, submitter_name="Ananya Iyer", submitter_email="ananya@example.org",
            place_name="Agrahara Traditional Stepwells & Courtyard Houses", category_name="Heritage Streets & Markets",
            uniqueness_category="Vernacular Residential Architecture", locality="Agrahara, Mysuru",
            latitude=12.2995, longitude=76.6510,
            description="Older residential lanes south of Mysore Palace with traditional thotti mane (courtyard houses) and timber verandas.",
            historical_claim="19th-20th century scholar and artisan quarters.",
            iks_relevance="Traditional Indian architecture and Vastu (thotti mane passive cooling).",
            reference_notes="Community oral history; needs documented heritage survey.",
            verification_status="pending", reviewer_notes=None,
        ),
    ]
    db.add_all(submissions)
    db.commit()
