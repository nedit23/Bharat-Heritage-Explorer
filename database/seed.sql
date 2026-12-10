-- Bharat Heritage Explorer - Mysuru Seed Data
-- All historical descriptions, coordinates, and reference URLs are grounded in verified historical records.

USE bharat_heritage_explorer;

-- 1. Sample Users
INSERT INTO users (id, name, email, role, preferred_language) VALUES
(1, 'Aarav Rao', 'aarav@bharatheritage.local', 'explorer', 'en'),
(2, 'Dr. Meenakshi S', 'curator@bharatheritage.local', 'curator', 'kn');

-- 2. Cities (Mysuru as demonstration city; architecture supports adding Hampi, Bengaluru, Jaipur, Varanasi, Madurai, etc.)
INSERT INTO cities (id, name, slug, state, country, latitude, longitude, tagline, description, best_season, hero_image_url, is_active) VALUES
(1, 'Mysuru', 'mysuru', 'Karnataka', 'India', 12.2958000, 76.6394000,
 'Royal Heritage, Sacred Hills, Hydraulic Canals & Living Craft',
 'Known historically as Mysore, Mysuru sits along a natural ridge dividing the Kaveri and Kabini river basins in southern Karnataka. Shaped by the Western Ganga, Hoysala, Vijayanagara, Wadiyar, and Hyder-Tipu eras, the city integrates Indo-Saracenic palaces, Dravidian hill temples, 19th-century engineered lake networks, manuscript archives, and traditional craft markets.',
 'October to March (Dasara & cool winter season)',
 'https://upload.wikimedia.org/wikipedia/commons/a/a7/Mysore_Palace_%289882063026%29.jpg',
 TRUE);

-- 3. Heritage Categories
INSERT INTO heritage_categories (id, name, slug, description, icon_name) VALUES
(1, 'Monuments & Palaces', 'monuments-palaces', 'Royal palaces, mausoleums, and civic architectural landmarks.', 'landmark'),
(2, 'Forts & Historic Precincts', 'forts', 'Fortified river islands, ramparts, and military heritage complexes.', 'shield'),
(3, 'Temples & Sacred Sites', 'temples', 'Ancient shrines, hilltop temples, cathedral heritage, and sacred precincts.', 'sparkles'),
(4, 'Museums & Archives', 'museums', 'Art galleries, folklore museums, railway heritage, and manuscript institutes.', 'library'),
(5, 'Heritage Streets & Markets', 'heritage-streets', 'Historic bazaars, living craft corridors, and urban commons.', 'store'),
(6, 'Cultural & Ecological Heritage', 'cultural-attractions', 'Historic tanks, watershed systems, and cultural landscapes.', 'trees');

-- 4. Indian Knowledge Systems (IKS) Categories (All 7 required categories)
INSERT INTO iks_categories (id, name, slug, summary, historical_overview, icon_name) VALUES
(1, 'Traditional Indian Architecture & Vastu', 'architecture-vastu',
 'Spatial orientation, mandapa-garbhagriha proportions, courtyard ventilation, and Indo-Saracenic structural synthesis.',
 'Indian architectural treatises (Shilpa Shastras and Vastu Vidya) govern axial alignment, cardinal orientation, stepped gopuras, and climatic courtyards. In Mysuru, Dravidian temple geometry coexists with 19th-20th century Indo-Saracenic civic buildings that integrate traditional cusped arches, chhatris, and courtyard airflow.',
 'compass'),
(2, 'Ancient Engineering & Construction Methods', 'ancient-engineering',
 'Load-bearing stone joinery, teakwood framing, lime-mortar masonry, and raised-plinth thermal design.',
 'Traditional builders across Karnataka mastered dry-stone interlocking blocks, lime-surkhi plastering, carved granite columns, and timber-framed pavilions elevated on stone platforms to resist monsoon moisture and thermal swings.',
 'hammer'),
(3, 'Water Conservation & Management', 'water-conservation',
 'Gravity-fed feeder canals, cascading kere (tank) networks, and ridge-to-valley urban hydrology.',
 'Mysuru lies along a ridge separating the Kaveri and Kabini basins. Historically, planners and engineers such as Dewan Purnaiah built gravity-flow feeder channels (such as the 25-km Purnaiah Nala) and interconnected tanks like Kukkarahalli and Karanji Lakes to capture ridge runoff for drinking water and irrigation.',
 'droplets'),
(4, 'Astronomy & Mathematics', 'astronomy-mathematics',
 'Sacred geometric proportions, cardinal solar alignment, and calendrical festival traditions.',
 'Temple layouts and ritual calendars in Karnataka reflect precise cardinal orientation (east-facing sanctums aligned toward sunrise), proportional grid geometry (Vastu Purusha Mandala), and lunisolar panchanga traditions governing annual celebrations.',
 'sun'),
(5, 'Sculpture & Traditional Arts', 'sculpture-arts',
 'Hoysala-Wadiyar stone iconography, Mysore traditional painting, Dashavatara wood carving, and battle murals.',
 'Mysuru is renowned for Mysore-style painting using natural pigments and gold leaf, intricate ivory and rosewood inlay, temple stone sculpture, and narrative wall murals such as those at Daria Daulat Bagh and Jaganmohan Palace.',
 'palette'),
(6, 'Literature, Inscriptions & Manuscripts', 'literature-manuscripts',
 'Palm-leaf preservation, Sanskrit and Kannada epigraphy, and foundational treatises on statecraft.',
 'The Mysuru region preserves epigraphic stone records dating back to the 9th-century Western Ganga era and houses one of India''s foremost manuscript repositories at the Oriental Research Institute, where Kautilya''s Arthashastra palm-leaf manuscript was rediscovered and published in 1909.',
 'scroll-text'),
(7, 'Traditional Crafts & Textiles', 'crafts-textiles',
 'Sandalwood carving, Mysore Mallige floriculture, rosewood inlay, and living bazaar trade networks.',
 'Mysuru''s royal patronage nurtured GI-recognized and heritage crafts—sandalwood carving, Mysore silk weaving, traditional perfumery, and regional flower cultivation—traded for over a century in living heritage markets like Devaraja Market.',
 'scissors');

-- 5. Heritage Places (Mysuru & nearby Srirangapatna heritage corridor)
INSERT INTO heritage_places (
  id, city_id, category_id, name, slug, short_summary, historical_background,
  historical_period, dynasty_or_patron, architectural_significance, original_purpose,
  cultural_importance, latitude, longitude, address, suggested_duration_mins,
  documented_timings, entry_notes, is_popular, is_hidden_gem, uniqueness_category,
  verification_status, translations_json
) VALUES
(1, 1, 1, 'Mysore Palace (Amba Vilas Palace)', 'mysore-palace',
 'The iconic three-storey Indo-Saracenic royal palace of the Wadiyar dynasty, completed in 1912.',
 'An earlier wooden palace on this site dated back to the 14th century and underwent multiple rebuilds. After a devastating fire destroyed the wooden palace in 1897 during a royal wedding, Queen Regent Kempananjammanni Devi and Maharaja Krishnaraja Wadiyar IV commissioned a new palace. Designed by British architect Henry Irwin, construction took place between 1897 and 1912.',
 '1897–1912 (site history from 14th century)',
 'Wadiyar Dynasty (Queen Regent Kempananjammanni Devi & Maharaja Krishnaraja Wadiyar IV)',
 'Built in the Indo-Saracenic style combining Hindu, Islamic, Rajput, and Gothic revival elements. Constructed of fine grey granite with deep pink marble domes, the three-storey structure rises to a 145-foot central tower with a gilded dome. Its interiors feature the ornate Durbar Hall and the Kalyana Mantapa (marriage pavilion) with glazed tile floors and stained-glass ceilings.',
 'Official royal residence and ceremonial seat of the Maharajas of Mysore.',
 'Central venue of the historic Mysuru Dasara celebrations and one of the most visited heritage monuments in India.',
 12.3039000, 76.6547000, 'Sayyaji Rao Road, Agrahara, Chamrajpura, Mysuru, Karnataka 570001',
 120, NULL, 'Verify current visiting hours and illumination schedule on mysorepalace.karnataka.gov.in.',
 TRUE, FALSE, 'Indo-Saracenic Royal Architecture', 'verified',
 JSON_OBJECT(
   'kn', JSON_OBJECT('name', 'ಮೈಸೂರು ಅರಮನೆ (ಅಂಬಾ ವಿಲಾಸ ಅರಮನೆ)', 'short_summary', '1912ರಲ್ಲಿ ಪೂರ್ಣಗೊಂಡ ಒಡೆಯರ್ ರಾಜವಂಶದ ಪ್ರಸಿದ್ಧ ಇಂಡೋ-ಸಾರ್ಸೆನಿಕ್ ಶೈಲಿಯ ಅರಮನೆ.'),
   'hi', JSON_OBJECT('name', 'मैसूर पैलेस (अम्बा विलास पैलेस)', 'short_summary', 'वाडियार राजवंश का प्रसिद्ध तीन मंजिला इंडो-सारसेनिक शाही महल, जो 1912 में पूर्ण हुआ।'),
   'ta', JSON_OBJECT('name', 'மைசூர் அரண்மனை (அம்பா விலாஸ்)', 'short_summary', '1912-ல் கட்டி முடிக்கப்பட்ட உடையார் வம்சத்தின் புகழ்பெற்ற இந்தோ-சரசனிக் அரண்மனை.'),
   'te', JSON_OBJECT('name', 'మైసూర్ ప్యాలెస్ (అంబా విలాస్ ప్యాలెస్)', 'short_summary', '1912లో పూర్తయిన ఒడయార్ రాజవంశపు ప్రసిద్ధ ఇండో-సార్సెనిక్ రాజభవనం.')
 )),

(2, 1, 4, 'Jaganmohan Palace & Sri Jayachamarajendra Art Gallery', 'jaganmohan-palace',
 '1861 traditional Hindu-style royal palace turned art gallery housing Raja Ravi Varma works and Dashavatara doors.',
 'Constructed in 1861 by Maharaja Krishnaraja Wadiyar III as an alternative royal residence. When the main Mysore Palace was destroyed by fire in 1897, the royal family resided here for 15 years until 1912. It hosted the coronation of Krishnaraja Wadiyar IV in 1902 and early University of Mysore convocations before being converted into an art gallery in 1915.',
 '1861 (converted to gallery in 1915)',
 'Wadiyar Dynasty (Maharaja Krishnaraja Wadiyar III)',
 'Built in traditional Hindu architectural style with regional royal elements, the three-storey structure features intricate pillar and wall carvings. Its main wooden entrance door is carved with depictions of the Dashavatara (the ten incarnations of Vishnu). An external hall frontage was added around 1900 for large assemblies.',
 'Alternative royal residence, ceremonial venue, and later a public art gallery.',
 'Houses rare paintings by Raja Ravi Varma, traditional Mysore paintings, musical instruments, and royal artifacts.',
 12.3089000, 76.6494000, 'Jaganmohan Palace Road, Subbarayanakere, Chamrajpura, Mysuru, Karnataka 570004',
 75, NULL, 'Verify gallery opening hours locally before visiting.',
 TRUE, FALSE, 'Traditional Art & Woodcraft Gallery', 'verified',
 JSON_OBJECT(
   'kn', JSON_OBJECT('name', 'ಜಗನ್ಮೋಹನ ಅರಮನೆ ಮತ್ತು ಕಲಾ ಗ್ಯಾಲರಿ', 'short_summary', '1861ರಲ್ಲಿ ನಿರ್ಮಿತವಾದ ಸಾಂಪ್ರದಾಯಿಕ ಅರಮನೆ; ರಾಜಾ ರವಿವರ್ಮರ ಚಿತ್ರಕಲೆಗಳ ಸಂಗ್ರಹಾಲಯ.'),
   'hi', JSON_OBJECT('name', 'जगनमोहन पैलेस और कला दीर्घा', 'short_summary', '1861 में निर्मित पारंपरिक महल, जहाँ राजा रवि वर्मा की दुर्लभ पेंटिंग्स संग्रहीत हैं।'),
   'ta', JSON_OBJECT('name', 'ஜெகன்மோகன் அரண்மனை கலைக்கூடம்', 'short_summary', '1861-ல் கட்டப்பட்ட பாரம்பரிய அரண்மனை மற்றும் ராஜா ரவி வர்மா ஓவியக் காட்சிக்கூடம்.'),
   'te', JSON_OBJECT('name', 'జగన్మోహన్ ప్యాలెస్ ఆర్ట్ గ్యాలరీ', 'short_summary', '1861లో నిర్మించిన సాంప్రదాయ రాజభవనం మరియు రాజా రవివర్మ చిత్రకళా సంగ్రహాలయం.')
 )),

(3, 1, 3, 'St. Philomena''s Cathedral', 'st-philomenas-cathedral',
 'Towering Neo-Gothic cathedral inspired by Germany''s Cologne Cathedral, with 175–187 ft twin spires.',
 'A small church was originally established on this site in 1843 by Maharaja Krishnaraja Wadiyar III to serve European and Eurasian residents of Mysore. As the congregation grew, Maharaja Krishnaraja Wadiyar IV laid the foundation stone for the present cathedral in 1933, and construction was completed in 1941.',
 '1933–1941 (original church 1843)',
 'Diocese of Mysore; patronage of Maharaja Krishnaraja Wadiyar IV',
 'Designed in Neo-Gothic style inspired by Cologne Cathedral in Germany, featuring twin spires rising roughly 175 to 187 feet, a cruciform floor plan, spacious nave, French stained-glass windows depicting biblical scenes, and a subterranean crypt containing a statue and relic of St. Philomena.',
 'Roman Catholic cathedral serving the Diocese of Mysore.',
 'Symbolizes Mysuru''s historic multi-faith royal patronage and stands among the tallest churches in Asia.',
 12.3258000, 76.6564000, 'Lourdes Nagar, Ashoka Road, Lashkar Mohalla, Mysuru, Karnataka 570001',
 45, NULL, 'Quiet attire expected inside the cathedral sanctuary.',
 TRUE, FALSE, 'Neo-Gothic Sacred Architecture', 'verified',
 JSON_OBJECT(
   'kn', JSON_OBJECT('name', 'ಸೇಂಟ್ ಫಿಲೋಮಿನಾ ಚರ್ಚ್', 'short_summary', 'ಜರ್ಮನಿಯ ಕೊಲೊನ್ ಕೆಥೆಡ್ರಲ್ ಮಾದರಿಯ ನಿಯೋ-ಗೋಥಿಕ್ ಶೈಲಿಯ ಭವ್ಯ ಚರ್ಚ್.'),
   'hi', JSON_OBJECT('name', 'सेंट फिलोमेना कैथेड्रल', 'short_summary', '1933–1941 के बीच निर्मित नियो-गॉथिक शैली का भव्य गिरजाघर।'),
   'ta', JSON_OBJECT('name', 'புனித பிலோமினா பேராலயம்', 'short_summary', 'ஜெர்மனியின் கொலோன் தேவாலயத்தை ஒட்டி நியோ-கோதிக் பாணியில் கட்டப்பட்ட பேராலயம்.'),
   'te', JSON_OBJECT('name', 'సెయింట్ ఫిలోమినా కేథడ్రల్', 'short_summary', 'నియో-గోతిక్ శైలిలో ఎత్తైన జంట శిఖరాలతో నిర్మించిన చారిత్రక కేథడ్రల్.')
 )),

(4, 1, 3, 'Chamundi Hill & Sri Chamundeshwari Temple', 'chamundeshwari-temple',
 'Hilltop Shakti shrine at ~3,489 ft elevation, tutelary temple of the Mysuru Wadiyars.',
 'Perched atop Chamundi Hills at an elevation of around 3,489 feet, the shrine''s origins date back over a thousand years with early associations to the Western Ganga and Hoysala periods. It gained major royal prominence after the rise of the Wadiyar dynasty in 1399. In 1827, Maharaja Krishnaraja Wadiyar III extensively renovated the temple, adding its tall gopura and gifting a silver Simha-vahana.',
 'Over 1,000 years old; major 1827 renovation',
 'Western Ganga / Hoysala roots; Wadiyar Dynasty patronage (Krishnaraja Wadiyar III)',
 'Classic Dravidian temple complex crowned by a multi-tiered pyramidal gopura (gateway tower) added in 1827, approached historically via a traditional stone stairway climbing the granite hill.',
 'Sacred hilltop shrine dedicated to Goddess Chamundeshwari (Durga), tutelary deity of Mysuru.',
 'Central spiritual anchor of Mysuru''s cultural identity and the traditional start of Mysuru Dasara festivities.',
 12.2725000, 76.6706000, 'Chamundi Hill, Mysuru, Karnataka 570010',
 90, NULL, 'Verify darshan timings locally; accessible by road or traditional stone steps.',
 TRUE, FALSE, 'Sacred Hilltop & Dravidian Gopura', 'verified',
 JSON_OBJECT(
   'kn', JSON_OBJECT('name', 'ಚಾಮುಂಡಿ ಬೆಟ್ಟ ಮತ್ತು ಶ್ರೀ ಚಾಮುಂಡೇಶ್ವರಿ ದೇವಸ್ಥಾನ', 'short_summary', 'ಸುಮಾರು 3,489 ಅಡಿ ಎತ್ತರದ ಬೆಟ್ಟದ ಮೇಲಿರುವ ಮೈಸೂರು ಒಡೆಯರ ಕುಲದೇವತೆ ದೇಗುಲ.'),
   'hi', JSON_OBJECT('name', 'चामुंडी हिल और श्री चामुंडेश्वरी मंदिर', 'short_summary', 'चामुंडी पहाड़ी पर स्थित प्राचीन शक्तिपीठ और मैसूर राजपरिवार की कुलदेवी का मंदिर।'),
   'ta', JSON_OBJECT('name', 'சாமுண்டி மலை மற்றும் சாமுண்டீஸ்வரி கோயில்', 'short_summary', 'மலை உச்சியில் அமைந்துள்ள பழமையான திராவிட கட்டிடக்கலைக் கோயில்.'),
   'te', JSON_OBJECT('name', 'చాముండి హిల్ మరియు శ్రీ చాముండేశ్వరి దేవాలయం', 'short_summary', 'మైసూర్ రాజవంశీకుల కులదైవమైన శ్రీ చాముండేశ్వరి కొండపై వెలసిన ప్రాచీన ఆలయం.')
 )),

(5, 1, 5, 'Devaraja Market', 'devaraja-market',
 'Historic 1886 urban bazaar spanning ~3.7 acres above the Dewan Poornaiah Canal line.',
 'Named after the ruler Dodda Devaraja Wadiyar, the current market complex was formally established in 1886. Notably, the bazaar was constructed over an older feeder canal system (the Dewan Poornaiah Canal) that historically carried water toward the palace precinct.',
 'Established 1886',
 'Wadiyar Dynasty urban planning (named after Dodda Devaraja Wadiyar)',
 'Traditional colonnaded arcade market organized into specialized rows across roughly 3.7 acres, designed for natural cross-ventilation and shaded pedestrian trade in the historic city core.',
 'Central municipal marketplace for agricultural produce, spices, flowers, and local crafts.',
 'Living heritage market famous for Mysore Mallige (jasmine), kumkum pigments, sandalwood crafts, and traditional commerce.',
 12.3089000, 76.6514000, 'Sayyaji Rao Road, Devaraja Mohalla, Mysuru, Karnataka 570001',
 60, NULL, 'Best explored on foot during daytime market hours.',
 TRUE, FALSE, 'Living Craft Bazaar & Urban Commons', 'verified',
 JSON_OBJECT(
   'kn', JSON_OBJECT('name', 'ದೇವರಾಜ ಮಾರುಕಟ್ಟೆ', 'short_summary', '1886ರಲ್ಲಿ ಸ್ಥಾಪಿತವಾದ ಮೈಸೂರಿನ ಐತಿಹಾಸಿಕ ಮಾರುಕಟ್ಟೆ; ಮೈಸೂರು ಮಲ್ಲಿಗೆ ಮತ್ತು ಕುಂಕುಮಕ್ಕೆ ಪ್ರಸಿದ್ಧ.'),
   'hi', JSON_OBJECT('name', 'देवराज मार्केट', 'short_summary', '1886 में स्थापित पारंपरिक बाजार, जो मैसूर मल्लिगे चमेली, मसालों और चंदन शिल्प के लिए प्रसिद्ध है।'),
   'ta', JSON_OBJECT('name', 'தேவராஜா சந்தை', 'short_summary', '1886-ல் நிறுவப்பட்ட பாரம்பரிய சந்தை; மைசூர் மல்லிகை மற்றும் சந்தன கைவினைப் பொருட்களுக்குப் புகழ்பெற்றது.'),
   'te', JSON_OBJECT('name', 'దేవరాజ మార్కెట్', 'short_summary', '1886లో స్థాపించబడిన చారిత్రక బజార్; మైసూర్ మల్లిగె పువ్వులు, సుగంధ ద్రవ్యాలకు ప్రసిద్ధి.')
 )),

(6, 1, 3, 'Sri Ranganathaswamy Temple, Srirangapatna', 'ranganathaswamy-temple-srirangapatna',
 '9th-century Western Ganga river-island temple (894 CE), the Adi Ranga of the Pancharanga Kshetrams.',
 'Located on the river island of Srirangapatna along the Kaveri River, historical inscriptions date the temple to 894 CE during the Western Ganga dynasty under a local chief named Tirumalaiah. It subsequently received major architectural expansions and patronage from Hoysala ruler Vishnuvardhana, the Vijayanagara Empire, and the Wadiyar dynasty.',
 '894 CE onwards (Western Ganga, Hoysala, Vijayanagara, Wadiyar)',
 'Western Ganga Dynasty (Tirumalaiah), Hoysala, Vijayanagara & Wadiyars',
 'Large Dravidian temple complex with concentric prakaras (enclosures), a towering Vijayanagara-period gopura, carved stone pillared mandapas, and a sanctum housing Lord Ranganatha in a reclining posture.',
 'Major Vaishnava shrine revered as Adi Ranga, the first of the five Pancharanga Kshetrams along the Kaveri.',
 'Anchors over 1,100 years of continuous South Indian temple architecture, epigraphy, and sacred river-island geography.',
 12.4139000, 76.7039000, 'Srirangapatna, Mandya District, Karnataka 571438',
 75, NULL, 'Located ~18 km north of Mysuru city center; verify temple darshan timings locally.',
 TRUE, FALSE, '9th-Century Epigraphic River-Island Temple', 'verified',
 JSON_OBJECT(
   'kn', JSON_OBJECT('name', 'ಶ್ರೀ ರಂಗನಾಥಸ್ವಾಮಿ ದೇವಸ್ಥಾನ, ಶ್ರೀರಂಗಪಟ್ಟಣ', 'short_summary', 'ಕ್ರಿ.ಶ. 894ರ ಪಶ್ಚಿಮ ಗಂಗರ ಕಾಲದ ಶಾಸನೋಕ್ತ ಆದಿರಂಗ ದೇವಾಲಯ.'),
   'hi', JSON_OBJECT('name', 'श्री रंगनाथस्वामी मंदिर, श्रीरंगपटना', 'short_summary', '894 ईस्वी के पश्चिमी गंग वंश के शिलालेखों से जुड़ा कावेरी नदी द्वीप स्थित प्राचीन मंदिर।'),
   'ta', JSON_OBJECT('name', 'அரங்கநாதசுவாமி கோயில், ஸ்ரீரங்கப்பட்டினம்', 'short_summary', 'கி.பி. 894-ஆம் ஆண்டு மேலைக் கங்கர் காலத்து ஆதிரங்கத் திருத்தலம்.'),
   'te', JSON_OBJECT('name', 'శ్రీ రంగనాథస్వామి దేవాలయం, శ్రీరంగపట్నం', 'short_summary', 'క్రీ.శ. 894 నాటి పశ్చిమ గంగుల శాసనాలతో కూడిన ఆదిరంగ క్షేత్రం.')
 )),

(7, 1, 2, 'Daria Daulat Bagh (Tipu Sultan''s Summer Palace)', 'daria-daulat-bagh',
 '1784 teakwood garden palace in Srirangapatna adorned with Mysore-style historical murals.',
 'Initiated by Hyder Ali around 1778 and completed by his son Tipu Sultan in 1784 in the fortified island town of Srirangapatna. Following the Fourth Anglo-Mysore War in 1799, British General Arthur Wellesley (later Duke of Wellington) resided here for a time. It now operates as an Archaeological Survey of India (ASI) site museum.',
 '1778–1784',
 'Hyder Ali and Tipu Sultan (Kingdom of Mysore)',
 'Built predominantly of teakwood atop a raised square stone platform inside a walled garden enclosure, blending Indo-Saracenic and Deccani timber pavilion architecture. Nearly every wall, pillar, and arch carries vibrant Mysore-style murals, including depictions of the Battle of Pollilur and contemporary court scenes.',
 'Summer garden pavilion and administrative retreat inside Srirangapatna.',
 'Preserves rare late-18th-century historical murals and Tipu Sultan-era memorabilia.',
 12.4181000, 76.6967000, 'Srirangapatna, Mandya District, Karnataka 571438',
 75, NULL, 'Maintained as an ASI museum; check ASI visiting hours locally.',
 TRUE, FALSE, 'Timber Pavilion & Historical Murals', 'verified',
 JSON_OBJECT(
   'kn', JSON_OBJECT('name', 'ದರಿಯಾ ದೌಲತ್ ಬಾಗ್ (ಟಿಪ್ಪು ಬೇಸಿಗೆ ಅರಮನೆ)', 'short_summary', '1784ರಲ್ಲಿ ಪೂರ್ಣಗೊಂಡ ತೇಗದ ಮರದ ಉದ್ಯಾನ ಅರಮನೆ ಮತ್ತು ಮೈಸೂರು ಶೈಲಿಯ ಭಿತ್ತಿಚಿತ್ರಗಳು.'),
   'hi', JSON_OBJECT('name', 'दरिया दौलत बाग (टीपू सुल्तान ग्रीष्मकालीन महल)', 'short_summary', '1784 में निर्मित सागौन की लकड़ी का उद्यान महल, जिसमें ऐतिहासिक भित्ति चित्र हैं।'),
   'ta', JSON_OBJECT('name', 'தரியா தௌலத் பாக்', 'short_summary', '1784-ல் தேக்கு மரத்தால் கட்டப்பட்ட தோட்ட அரண்மனை மற்றும் மைசூர் சுவரோவியங்கள்.'),
   'te', JSON_OBJECT('name', 'దరియా దౌలత్ బాగ్ (టిప్పు వేసవి రాజభవనం)', 'short_summary', '1784లో టేకు కలపతో నిర్మించిన ఉద్యాన భవనం మరియు మైసూర్ కుడ్యచిత్రాలు.')
 )),

(8, 1, 1, 'Gumbaz (Mausoleum of Hyder Ali & Tipu Sultan)', 'gumbaz-srirangapatna',
 '1782–1784 domed mausoleum in Srirangapatna with black granite pillars and stone jali screens.',
 'Constructed by Tipu Sultan between 1782 and 1784 as a mausoleum for his parents, Hyder Ali and Fakhr-Un-Nisa. After Tipu Sultan fell during the Siege of Srirangapatna in 1799, he was interred here beside his parents.',
 '1782–1784 (interment of Tipu Sultan in 1799)',
 'Tipu Sultan (Kingdom of Mysore)',
 'Set within a symmetrical landscaped garden, the square-plan mausoleum is topped by a bulbous dome and surrounded by corridors supported by polished black granite pillars, carved stone lattice (jali) windows, and walls bearing Tipu''s tiger-stripe motif.',
 'Royal family mausoleum complex.',
 'Key architectural and historical landmark of 18th-century Mysore history in Srirangapatna.',
 12.4100000, 76.7139000, 'Ganjam, Srirangapatna, Mandya District, Karnataka 571438',
 45, NULL, 'Part of the Srirangapatna heritage circuit.',
 FALSE, TRUE, '18th-Century Stone Jali & Funerary Architecture', 'verified',
 JSON_OBJECT(
   'kn', JSON_OBJECT('name', 'ಗುಂಬಜ್, ಶ್ರೀರಂಗಪಟ್ಟಣ', 'short_summary', 'ಹೈದರ್ ಅಲಿ ಮತ್ತು ಟಿಪ್ಪು ಸುಲ್ತಾನ್ ಅವರ 1784ರ ಸಮಾಧಿ ಸ್ಮಾರಕ.'),
   'hi', JSON_OBJECT('name', 'गुम्बज़, श्रीरंगपटना', 'short_summary', '1782–1784 में निर्मित हैदर अली और टीपू सुल्तान का मकबरा।'),
   'ta', JSON_OBJECT('name', 'கும்பாஸ், ஸ்ரீரங்கப்பட்டினம்', 'short_summary', 'ஹைதர் அலி மற்றும் திப்பு சுல்தானின் 1784-ஆம் ஆண்டு கல்லறை மண்டபம்.'),
   'te', JSON_OBJECT('name', 'గుంబజ్, శ్రీరంగపట్నం', 'short_summary', 'హైదర్ అలీ మరియు టిప్పు సుల్తాన్ల 1784 నాటి స్మారక సమాధి.')
 )),

(9, 1, 6, 'Kukkarahalli Lake & Dewan Poornaiah Canal Heritage', 'kukkarahalli-lake',
 '1864 engineered urban lake historically fed by the 25-km gravity-flow Dewan Poornaiah Canal.',
 'Created in 1864 during the reign of Mummadi Krishnaraja Wadiyar to irrigate roughly 10,000 acres and supply drinking water to Mysuru. Its historic lifeline was the 25-km Dewan Poornaiah Canal (Purnaiah Nala), engineered by Mysuru''s first Dewan Sir Krishnacharya Purnaiah to channel ridge runoff from the Yelawala highlands into city tanks.',
 'Canal c. 1800s; Lake created 1864',
 'Dewan Sir Krishnacharya Purnaiah & Maharaja Mummadi Krishnaraja Wadiyar',
 'Exemplifies ridge-and-valley watershed engineering: using natural elevation gradients between the Kaveri and Kabini divides, feeder channels and surplus weirs stored monsoon runoff without mechanical pumping.',
 'Urban drinking-water reservoir, agricultural irrigation tank, and flood buffer.',
 'A living classroom of traditional South Indian urban hydrology (Kere systems), now protected as an ecological heritage zone inside the University of Mysore campus.',
 12.3000000, 76.6300000, 'Manasagangotri Campus, Mysuru, Karnataka 570006',
 60, NULL, 'Public walking trail around the lake bund; ideal in morning or late afternoon.',
 FALSE, TRUE, 'Traditional Hydraulic Engineering (Kere & Canal)', 'verified',
 JSON_OBJECT(
   'kn', JSON_OBJECT('name', 'ಕುಕ್ಕರಹಳ್ಳಿ ಕೆರೆ ಮತ್ತು ದಿವಾನ್ ಪೂರ್ಣಯ್ಯ ನಾಲೆ', 'short_summary', '1864ರಲ್ಲಿ ನಿರ್ಮಿತವಾದ ಕೆರೆ ಮತ್ತು ಗುರುತ್ವಾಕರ್ಷಣೆಯ ದಿವಾನ್ ಪೂರ್ಣಯ್ಯ ಕಾಲುವೆ ಪರಂಪರೆ.'),
   'hi', JSON_OBJECT('name', 'कुक्करहल्ली झील और दीवान पूर्णैया नहर', 'short_summary', '1864 में निर्मित ऐतिहासिक झील, जो 25 किमी लंबी गुरुत्वाकर्षण नहर से पोषित होती थी।'),
   'ta', JSON_OBJECT('name', 'குக்கரஹள்ளி ஏரி மற்றும் பூர்ணையா கால்வாய்', 'short_summary', '1864-ல் உருவாக்கப்பட்ட ஏரி மற்றும் பாரம்பரிய ஈர்ப்பு விசை நீர் மேலாண்மை.'),
   'te', JSON_OBJECT('name', 'కుక్కరహళ్లి సరస్సు మరియు దీవాన్ పూర్ణయ్య కాలువ', 'short_summary', '1864లో నిర్మించిన చారిత్రక సరస్సు మరియు గురుత్వాకర్షణ నీటిపారుదల వ్యవస్థ.')
 )),

(10, 1, 4, 'Oriental Research Institute (Jubilee Hall)', 'oriental-research-institute',
 '1891 manuscript archive in Jubilee Hall where Kautilya''s Arthashastra was rediscovered in 1909.',
 'Housed in the historic Jubilee Hall (completed in 1887 for Queen Victoria''s Golden Jubilee), the institute was founded in 1891 as the Government Oriental Library under Maharaja Chamarajendra Wadiyar X, integrated into the University of Mysore in 1916, and renamed the Oriental Research Institute in 1943. In 1909, Dr. R. Shama Sastri discovered and first published Kautilya''s Arthashastra from palm-leaf manuscripts preserved here.',
 'Building 1887; Institute founded 1891',
 'Maharaja Chamarajendra Wadiyar X & University of Mysore',
 'Classical Greco-Roman inspired civic hall featuring Corinthian pillars and a central arched rotunda designed to house and ventilate archival collections.',
 'Repository, conservation center, and research library for Sanskrit, Kannada, and regional manuscripts.',
 'Preserves tens of thousands of rare palm-leaf and paper manuscripts, making Mysuru globally significant in Indology and classical Indian statecraft studies.',
 12.3064000, 76.6403000, 'Kautilya Circle, Krishnaraja Boulevard, Mysuru, Karnataka 570005',
 60, NULL, 'Academic archive; verify public exhibition access with University of Mysore.',
 FALSE, TRUE, 'Manuscript Conservation & Classical Knowledge', 'verified',
 JSON_OBJECT(
   'kn', JSON_OBJECT('name', 'ಪ್ರಾಚ್ಯ ವಿದ್ಯಾ ಸಂಶೋಧನಾಲಯ (ORI)', 'short_summary', '1909ರಲ್ಲಿ ಕೌಟಿಲ್ಯನ ಅರ್ಥಶಾಸ್ತ್ರದ ತಾಳೆಗರಿ ಹಸ್ತಪ್ರತಿ ಪತ್ತೆಯಾದ ಜ್ಞಾನ ಭಂಡಾರ.'),
   'hi', JSON_OBJECT('name', 'प्राच्य विद्या शोध संस्थान (ORI)', 'short_summary', '1891 में स्थापित पांडुलिपि संग्रहालय, जहाँ 1909 में कौटिल्य का अर्थशास्त्र खोजा गया।'),
   'ta', JSON_OBJECT('name', 'கீழ்த்திசை ஆய்வு நிறுவனம் (ORI)', 'short_summary', '1909-ல் கௌடில்யரின் அர்த்தசாஸ்திர ஓலைச்சுவடி கண்டெடுக்கப்பட்ட ஆய்வு மையம்.'),
   'te', JSON_OBJECT('name', 'ఓరియంటల్ రీసెర్చ్ ఇన్‌స్టిట్యూట్ (ORI)', 'short_summary', '1909లో కౌటిల్యుని అర్థశాస్త్ర తాళపత్ర గ్రంథం వెలుగులోకి వచ్చిన పరిశోధనా కేంద్రం.')
 )),

(11, 1, 4, 'Jayalakshmi Vilas Mansion (Folklore Museum)', 'jayalakshmi-vilas-mansion',
 '1905 hillock mansion overlooking Kukkarahalli Lake, now housing Karnataka''s noted Folklore Museum.',
 'Built in 1905 during the reign of Maharaja Krishnaraja Wadiyar IV for Princess Jayalakshmi Ammani, eldest daughter of Chamaraja Wadiyar. Acquired by the University of Mysore in 1959 under the visionary leadership of poet Kuvempu to anchor the Manasagangotri campus, it was later restored and houses a comprehensive ethnographic and folklore museum.',
 '1905 (acquired by University of Mysore in 1959)',
 'Wadiyar Dynasty (Krishnaraja Wadiyar IV); University of Mysore',
 'Combines Classical European colonnades (Ionic and Corinthian columns) with traditional Indian interior courtyards and a central stained-glass dome, sited atop a ridge overlooking Kukkarahalli Lake.',
 'Royal mansion converted into an academic heritage and folklore museum.',
 'Exhibits thousands of regional folk artifacts, Yakshagana costumes, wooden sculptures, agricultural tools, and royal memorabilia.',
 12.3111000, 76.6250000, 'Manasagangotri Campus, University of Mysore, Mysuru, Karnataka 570006',
 75, NULL, 'Check University of Mysore museum hours locally.',
 FALSE, TRUE, 'Folklore Ethnography & Courtyard Mansion', 'verified',
 JSON_OBJECT(
   'kn', JSON_OBJECT('name', 'ಜಯಲಕ್ಷ್ಮಿ ವಿಲಾಸ ಅರಮನೆ (ಜಾನಪದ ವಸ್ತುಸಂಗ್ರಹಾಲಯ)', 'short_summary', '1905ರ ಅರಮನೆ; ಪ್ರಸ್ತುತ ಮೈಸೂರು ವಿಶ್ವವಿದ್ಯಾಲಯದ ಜಾನಪದ ವಸ್ತುಸಂಗ್ರಹಾಲಯ.'),
   'hi', JSON_OBJECT('name', 'जयलक्ष्मी विलास मेंशन (लोक कला संग्रहालय)', 'short_summary', '1905 में निर्मित हवेली, जो अब कर्नाटक की समृद्ध लोक संस्कृति का संग्रहालय है।'),
   'ta', JSON_OBJECT('name', 'ஜெயலட்சுமி விலாஸ் மாளிகை (நாட்டுப்புற அருங்காட்சியகம்)', 'short_summary', '1905-ல் கட்டப்பட்ட மாளிகை மற்றும் நாட்டுப்புறக் கலை அருங்காட்சியகம்.'),
   'te', JSON_OBJECT('name', 'జయలక్ష్మి విలాస్ మాన్షన్ (జానపద మ్యూజియం)', 'short_summary', '1905లో నిర్మించిన రాజభవనం; ప్రస్తుతం జానపద కళా మ్యూజియంగా ఉంది.')
 )),

(12, 1, 4, 'Mysuru Rail Museum', 'mysuru-rail-museum',
 'Established in 1979, India''s second-oldest railway museum preserving Mysore State Railway royal carriages.',
 'Established in 1979 by Indian Railways (with key initiative by P.M. Joseph), this open-air museum on KRS Road is the second-oldest railway museum in India after New Delhi. It documents the development of railways in southern India and the erstwhile Mysore State Railways.',
 'Established 1979 (exhibits from 1899 onwards)',
 'Indian Railways / erstwhile Mysore State Railways',
 'Outdoor heritage yard and pavilion complex featuring the Sri Ranga Pavilion, vintage steam locomotives (such as ES 506 and YP-2511), a 1925 Austin rail-motor car, and the Maharani''s Saloon carriage dating to 1899.',
 'Transport and industrial heritage museum.',
 'Showcases royal craftsmanship applied to railway engineering and the connectivity history of the Mysore Kingdom.',
 12.3163000, 76.6433000, 'KRS Road, opposite CFTRI Gate, Mysuru, Karnataka 570020',
 60, NULL, 'Verify museum timings locally.',
 FALSE, TRUE, 'Industrial & Royal Transport Heritage', 'verified',
 JSON_OBJECT(
   'kn', JSON_OBJECT('name', 'ಮೈಸೂರು ರೈಲು ವಸ್ತುಸಂಗ್ರಹಾಲಯ', 'short_summary', '1979ರಲ್ಲಿ ಸ್ಥಾಪಿತವಾದ ಭಾರತದ ಎರಡನೇ ಅತ್ಯಂತ ಹಳೆಯ ರೈಲು ಮ್ಯೂಸಿಯಂ.'),
   'hi', JSON_OBJECT('name', 'मैसूर रेल संग्रहालय', 'short_summary', '1979 में स्थापित भारत का दूसरा सबसे पुराना रेल संग्रहालय, जहाँ 1899 का शाही कोच है।'),
   'ta', JSON_OBJECT('name', 'மைசூர் ரயில் அருங்காட்சியகம்', 'short_summary', '1979-ல் நிறுவப்பட்ட இந்தியாவின் இரண்டாவது பழமையான ரயில் அருங்காட்சியகம்.'),
   'te', JSON_OBJECT('name', 'మైసూర్ రైల్ మ్యూజియం', 'short_summary', '1979లో స్థాపించబడిన భారతదేశపు రెండవ అతి పురాతన రైలు మ్యూజియం.')
 ));

-- 6. Place <-> IKS Mappings
INSERT INTO place_iks_mapping (place_id, iks_category_id, connection_title, explanation, historical_context, supporting_reference, reference_url) VALUES
(1, 1, 'Indo-Saracenic Spatial Synthesis & Courtyard Climate Control',
 'Mysore Palace integrates Hindu temple plinth proportions, Rajput chhatris, and Islamic cusped arches around central open courtyards that regulate interior light and airflow.',
 'Designed by Henry Irwin between 1897 and 1912 under Wadiyar patronage after the 1897 palace fire.',
 'Official Mysore Palace Portal & Wikipedia Architecture Record', 'http://mysorepalace.karnataka.gov.in/'),
(1, 5, 'Kalyana Mantapa Glass, Cast-Iron & Mysore Artistic Guilds',
 'The Kalyana Mantapa features stained-glass ceilings, glazed floor tiles, and ornate carved pillars crafted by regional artisans alongside royal portraits and processional art.',
 'Completed in 1912 as the ceremonial wedding and royal assembly pavilion inside Amba Vilas.',
 'Mysore Palace Official Architecture Overview', 'http://mysorepalace.karnataka.gov.in/'),
(2, 5, 'Dashavatara Carved Timber Doors & Mysore Painting Heritage',
 'Jaganmohan Palace preserves intricate Dashavatara wood carvings on its main portal and houses rare Raja Ravi Varma and traditional Mysore-style paintings.',
 'Built in 1861 and converted into the Sri Jayachamarajendra Art Gallery in 1915.',
 'Mysuru District Administration & Karnataka Tourism', 'https://mysuru.nic.in/'),
(4, 1, 'Dravidian Hilltop Vastu & Stepped Gopura Geometry',
 'The Chamundeshwari Temple aligns its sanctum and stepped gopura along traditional Dravidian axial proportions atop Chamundi Hill (~3,489 ft).',
 'Ancient shrine roots expanded under Wadiyar patronage, notably the 1827 gopura built by Krishnaraja Wadiyar III.',
 'Chamundeshwari Temple Historical Record', 'https://en.wikipedia.org/wiki/Chamundeshwari_Temple'),
(4, 4, 'Hilltop Axial Orientation & Traditional Calendrical Festivals',
 'The east-facing hilltop temple anchors Mysuru''s lunisolar festival calendar, culminating in the Navaratri / Dasara rituals.',
 'Wadiyar state rituals connected celestial-calendar observances with civic processions from Chamundi Hill to the Palace.',
 'Mysuru District Heritage Record', 'https://mysuru.nic.in/'),
(5, 7, 'Living Craft & Floriculture Bazaar (Mysore Mallige & Sandalwood)',
 'Devaraja Market sustains regional craftspeople, traditional Mysore Mallige (jasmine) growers, natural pigment vendors, and sandalwood artisans in specialized bazaar lanes.',
 'Formally established in 1886 and named after Dodda Devaraja Wadiyar.',
 'Devaraja Market Historical Overview', 'https://en.wikipedia.org/wiki/Devaraja_Market'),
(5, 3, 'Urban Market Siting Above the Dewan Poornaiah Canal',
 'The 1886 market structure was built directly over the historic Dewan Poornaiah Canal corridor that once conveyed water toward the palace core.',
 'Demonstrates 19th-century layered urban water-and-commerce infrastructure in Mysuru.',
 'Devaraja Market Infrastructure Record', 'https://en.wikipedia.org/wiki/Devaraja_Market'),
(6, 2, 'River-Island Stone Masonry & Multi-Dynasty Structural Expansion',
 'Ranganathaswamy Temple showcases dry-stone granite pillar engineering and concentric enclosures built across Western Ganga, Hoysala, and Vijayanagara eras.',
 'Dated by inscriptions to 894 CE under Western Ganga chief Tirumalaiah.',
 'Srirangapatna Ranganathaswamy Epigraphic Record', 'https://en.wikipedia.org/wiki/Ranganathaswamy_Temple,_Srirangapatna'),
(6, 6, '9th-Century Stone Inscriptions & Pancharanga Sacred Literature',
 'Stone inscriptions at the temple provide primary epigraphic evidence of Western Ganga patronage in 894 CE and later Hoysala grants.',
 'Recognized as Adi Ranga, the first of the Pancharanga Kshetrams along the Kaveri.',
 'Ranganathaswamy Temple History', 'https://en.wikipedia.org/wiki/Ranganathaswamy_Temple,_Srirangapatna'),
(7, 2, 'Elevated Stone-Plinth Teakwood Pavilion Engineering',
 'Daria Daulat Bagh elevates its teakwood frame atop a stone platform to prevent ground-moisture decay and encourage natural breeze circulation.',
 'Built 1778–1784 by Hyder Ali and Tipu Sultan inside a walled garden.',
 'Daria Daulat Bagh ASI & Historical Record', 'https://en.wikipedia.org/wiki/Daria_Daulat_Bagh'),
(7, 5, 'Mysore-Style Narrative Battle Murals',
 'Every wall, pillar, and ceiling bay displays intricate Mysore-style mineral-pigment murals depicting the Battle of Pollilur and 18th-century courtly life.',
 'Restored and preserved as a rare surviving corpus of 18th-century Deccan-Mysore secular mural painting.',
 'Daria Daulat Bagh Architectural & Art Record', 'https://en.wikipedia.org/wiki/Daria_Daulat_Bagh'),
(8, 2, 'Polished Black Granite Colonade & Stone Jali Craft',
 'The Gumbaz combines structural load-bearing black granite columns with intricately pierced stone lattice (jali) screens for diffused daylight and ventilation.',
 'Constructed between 1782 and 1784 by Tipu Sultan in Srirangapatna.',
 'Gumbaz Srirangapatna Record', 'https://en.wikipedia.org/wiki/Gumbaz,_Srirangapatna'),
(9, 3, 'Gravity-Fed Ridge-to-Tank Hydraulics (Dewan Poornaiah Canal)',
 'Kukkarahalli Lake (1864) and the 25-km Dewan Poornaiah Canal demonstrate gravity-flow catchment engineering across the Kaveri-Kabini ridge without mechanical pumps.',
 'Engineered to channel Yelawala ridge monsoon runoff into urban tanks for irrigation of ~10,000 acres and city water supply.',
 'Kukkarahalli Lake & Purnaiah Canal Studies', 'https://en.wikipedia.org/wiki/Kukkarahalli_lake'),
(10, 6, 'Palm-Leaf Manuscript Conservation & Rediscovery of Arthashastra',
 'ORI preserves tens of thousands of palm-leaf and paper manuscripts in Sanskrit and Kannada, famously yielding Kautilya''s Arthashastra in 1909.',
 'Founded in 1891 in Jubilee Hall (1887) under Maharaja Chamarajendra Wadiyar X.',
 'Oriental Research Institute Mysore Archive', 'https://en.wikipedia.org/wiki/Oriental_Research_Institute_Mysore'),
(11, 1, 'Courtyard Mansion Planning & Ridge Topographic Siting',
 'Jayalakshmi Vilas Mansion pairs European Classical colonnades with traditional Indian central courtyards atop a ridge overlooking Kukkarahalli Lake.',
 'Built in 1905 and preserved as the University of Mysore Folklore Museum.',
 'University of Mysore / Jayalakshmi Vilas Record', 'https://en.wikipedia.org/wiki/Jayalakshmi_Vilas_Mansion'),
(12, 7, 'Royal Coach Craftsmanship & Mysore State Industrial Heritage',
 'The 1899 Maharani''s Saloon carriage illustrates how Mysuru''s woodcraft and interior artistry adapted into late-19th-century railway engineering.',
 'Preserved at India''s second-oldest railway museum, established in 1979.',
 'Mysuru Rail Museum Record', 'https://en.wikipedia.org/wiki/Railway_Museum,_Mysore');

-- 7. Historical Sources
INSERT INTO historical_sources (place_id, title, publisher, source_type, source_url, accessed_note, is_verified) VALUES
(1, 'Mysore Palace Official Portal', 'Government of Karnataka - Mysore Palace Board', 'official_portal', 'http://mysorepalace.karnataka.gov.in/', 'Official history and architectural overview', TRUE),
(1, 'Mysore Palace - Historical & Architectural Reference', 'Wikipedia', 'encyclopedia', 'https://en.wikipedia.org/wiki/Mysore_Palace', 'Dates, architect Henry Irwin, dimensions', TRUE),
(2, 'Mysuru District Official Tourism Page - Jaganmohan Palace', 'District Administration Mysuru (NIC)', 'municipal', 'https://mysuru.nic.in/', 'Official district heritage listing', TRUE),
(2, 'Jaganmohan Palace - History & Art Gallery', 'Wikipedia', 'encyclopedia', 'https://en.wikipedia.org/wiki/Jaganmohan_Palace', '1861 construction and 1915 gallery conversion', TRUE),
(3, 'St. Philomena''s Cathedral Official Website', 'Diocese of Mysore', 'official_portal', 'https://mysorestphilomenachurch.com/', '1843 origins and 1933-1941 cathedral history', TRUE),
(3, 'St. Philomena''s Cathedral, Mysore', 'Wikipedia', 'encyclopedia', 'https://en.wikipedia.org/wiki/St._Philomena%27s_Cathedral,_Mysore', 'Neo-Gothic spires and Cologne inspiration', TRUE),
(4, 'Chamundeshwari Temple - History & Gopura', 'Wikipedia', 'encyclopedia', 'https://en.wikipedia.org/wiki/Chamundeshwari_Temple', 'Elevation, 1399 Wadiyar rise, 1827 renovation', TRUE),
(5, 'Devaraja Market Heritage Record', 'Wikipedia', 'encyclopedia', 'https://en.wikipedia.org/wiki/Devaraja_Market', '1886 establishment over Dewan Poornaiah Canal', TRUE),
(6, 'Ranganathaswamy Temple, Srirangapatna', 'Wikipedia', 'encyclopedia', 'https://en.wikipedia.org/wiki/Ranganathaswamy_Temple,_Srirangapatna', '894 CE Western Ganga inscription & dynasties', TRUE),
(7, 'Daria Daulat Bagh - Tipu Sultan''s Summer Palace', 'Wikipedia', 'encyclopedia', 'https://en.wikipedia.org/wiki/Daria_Daulat_Bagh', '1778-1784 teakwood pavilion & Battle of Pollilur murals', TRUE),
(8, 'Gumbaz, Srirangapatna', 'Wikipedia', 'encyclopedia', 'https://en.wikipedia.org/wiki/Gumbaz,_Srirangapatna', '1782-1784 mausoleum & 1799 interment', TRUE),
(9, 'Kukkarahalli Lake & Purnaiah Canal Hydrology', 'Wikipedia', 'encyclopedia', 'https://en.wikipedia.org/wiki/Kukkarahalli_lake', '1864 creation and watershed significance', TRUE),
(10, 'Oriental Research Institute, Mysore', 'Wikipedia', 'encyclopedia', 'https://en.wikipedia.org/wiki/Oriental_Research_Institute_Mysore', '1891 founding and 1909 Arthashastra publication', TRUE),
(11, 'Jayalakshmi Vilas Mansion', 'Wikipedia', 'encyclopedia', 'https://en.wikipedia.org/wiki/Jayalakshmi_Vilas_Mansion', '1905 construction and University of Mysore folklore museum', TRUE),
(11, 'University of Mysore Heritage Portal', 'University of Mysore', 'academic', 'https://www.uni-mysore.ac.in/', 'Campus stewardship of Jayalakshmi Vilas Mansion', TRUE),
(12, 'Railway Museum, Mysore', 'Wikipedia', 'encyclopedia', 'https://en.wikipedia.org/wiki/Railway_Museum,_Mysore', '1979 establishment and 1899 Maharani Saloon', TRUE);

-- 8. Place Images (Wikimedia Commons URLs)
INSERT INTO place_images (place_id, image_url, caption, attribution, is_primary, display_order) VALUES
(1, 'https://upload.wikimedia.org/wikipedia/commons/a/a7/Mysore_Palace_%289882063026%29.jpg', 'Mysore Palace (Amba Vilas) facade and central gilded tower', 'Wikimedia Commons', TRUE, 1),
(2, 'https://upload.wikimedia.org/wikipedia/commons/5/59/Jaganmohan_Palace.JPG', 'Jaganmohan Palace exterior and Sri Jayachamarajendra Art Gallery', 'Wikimedia Commons', TRUE, 1),
(3, 'https://upload.wikimedia.org/wikipedia/commons/2/2b/St._Philomenas_Church_in_Mysore.jpg', 'Twin Neo-Gothic spires of St. Philomena''s Cathedral, Mysuru', 'Wikimedia Commons', TRUE, 1),
(4, 'https://upload.wikimedia.org/wikipedia/commons/b/b7/Chamundeshwari_Temple_%28Mysuru%29.jpg', 'Gopura of Sri Chamundeshwari Temple atop Chamundi Hill', 'Wikimedia Commons', TRUE, 1),
(5, 'https://upload.wikimedia.org/wikipedia/commons/7/75/Mysore_-_Devaraja_Mohalla.jpg', 'Devaraja Market heritage streetscape in central Mysuru', 'Wikimedia Commons', TRUE, 1),
(6, 'https://upload.wikimedia.org/wikipedia/commons/5/50/Ranganathaswamy_Temple%2C_Srirangapatna.jpg', 'Sri Ranganathaswamy Temple gopura at Srirangapatna', 'Wikimedia Commons', TRUE, 1),
(7, 'https://upload.wikimedia.org/wikipedia/commons/c/c6/Daria_Daulat_Bagh%2C_Srirangapatna%2C_Mysuru.jpg', 'Daria Daulat Bagh teakwood garden pavilion in Srirangapatna', 'Wikimedia Commons', TRUE, 1),
(8, 'https://upload.wikimedia.org/wikipedia/commons/6/69/Gumbaj_containing_tomb_of_Tipu_Sultan%2C_Srirangapatna.jpg', 'Gumbaz mausoleum of Hyder Ali and Tipu Sultan in Srirangapatna', 'Wikimedia Commons', TRUE, 1),
(9, 'https://upload.wikimedia.org/wikipedia/commons/b/b9/Kukkarahalli_Lake.jpg', 'Kukkarahalli Lake traditional urban tank in Mysuru', 'Wikimedia Commons', TRUE, 1),
(10, 'https://upload.wikimedia.org/wikipedia/commons/a/aa/Oriental_Research_Institute%2C_Mysore_03.jpg', 'Jubilee Hall housing the Oriental Research Institute, Mysuru', 'Wikimedia Commons', TRUE, 1),
(11, 'https://upload.wikimedia.org/wikipedia/commons/3/37/JayalakshmiVilasMansion.JPG', 'Jayalakshmi Vilas Mansion at Manasagangotri, Mysuru', 'Wikimedia Commons', TRUE, 1),
(12, 'https://upload.wikimedia.org/wikipedia/commons/0/0d/Rail_Museum_Mysore.jpg', 'Mysuru Rail Museum vintage locomotives and pavilion', 'Wikimedia Commons', TRUE, 1);

-- 9. Sample Pre-Saved Itinerary
INSERT INTO itineraries (id, city_id, user_id, title, available_hours, interests_json, total_estimated_distance_km, total_estimated_duration_mins, notes) VALUES
(1, 1, 1, '4-Hour Mysuru Royal & Knowledge Walk', 4.0,
 JSON_ARRAY('architecture', 'history', 'manuscripts', 'culture'),
 5.40, 255, 'Sample half-day route connecting Mysore Palace, Devaraja Market, Jaganmohan Palace, and Oriental Research Institute. Travel times are estimates.');

INSERT INTO itinerary_places (itinerary_id, place_id, visit_order, estimated_duration_mins, distance_from_prev_km, notes) VALUES
(1, 1, 1, 90, 0.00, 'Start at Mysore Palace courtyard and Durbar Hall'),
(1, 5, 2, 45, 0.66, 'Walk north along Sayyaji Rao Road to Devaraja Market'),
(1, 2, 3, 60, 0.22, 'Visit Jaganmohan Palace art gallery and Dashavatara doors'),
(1, 10, 4, 60, 1.03, 'Conclude at Oriental Research Institute (Jubilee Hall)');

-- 10. Sample Community Submissions (illustrating pending / under_review / verified workflow)
INSERT INTO community_submissions (
  city_id, submitted_by_user_id, submitter_name, submitter_email, place_name, category_name,
  uniqueness_category, locality, latitude, longitude, description, historical_claim,
  iks_relevance, reference_notes, verification_status, reviewer_notes
) VALUES
(1, 1, 'Kavya Hegde', 'kavya@example.org', 'Karanji Lake & Traditional Bund System', 'Cultural & Ecological Heritage',
 'Urban Bird Sanctuary & Cascading Tank', 'Siddhartha Layout, Mysuru', 12.3027800, 76.6736100,
 'Historic tank located at the foothills of Chamundi Hill, integrated into Mysuru''s watershed and ecological heritage.',
 'Part of the historic Mysuru tank network catching runoff from Chamundi Hill.',
 'Water conservation and management (cascading kere hydrology).',
 'Municipal watershed maps and Mysuru biodiversity records.', 'verified',
 'Coordinates and watershed context verified by editorial team.'),
(1, NULL, 'Raghavendra M', 'raghav@example.org', 'Lansdowne Building (1892 Heritage Arcade)', 'Heritage Streets & Markets',
 'Victorian-Mysore Civic Bazaar', 'Sayyaji Rao Road, Mysuru', 12.3075000, 76.6525000,
 'Historic late-19th-century commercial arcade near Devaraja Market built during Wadiyar civic modernization.',
 'Reportedly built in 1892 to commemorate Lord Lansdowne''s visit.',
 'Traditional urban commercial planning and lime-brick arch construction.',
 'Needs archival date confirmation from Mysuru Municipal Corporation heritage list.', 'under_review',
 'Awaiting cross-check with Mysuru Heritage Conservation Committee register.'),
(1, NULL, 'Ananya Iyer', 'ananya@example.org', 'Agrahara Traditional Stepwells & Courtyard Houses', 'Heritage Streets & Markets',
 'Vernacular Residential Architecture', 'Agrahara, Mysuru', 12.2995000, 76.6510000,
 'Older residential lanes south of Mysore Palace with traditional thotti mane (courtyard houses) and timber verandas.',
 '19th-20th century scholar and artisan quarters.',
 'Traditional Indian architecture and Vastu (thotti mane passive cooling).',
 'Community oral history; needs documented heritage survey.', 'pending',
 NULL);
