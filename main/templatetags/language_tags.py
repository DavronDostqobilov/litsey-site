from django import template

register = template.Library()


def to_new_uzbek_alphabet(text):
    """Convert display text from the legacy Uzbek Latin alphabet."""
    if text is None:
        return ''

    text = str(text)
    replacements = (
        ('O‘', 'Ö'), ('o‘', 'ö'), ('Oʼ', 'Ö'), ('oʼ', 'ö'),
        ('Oʻ', 'Ö'), ('oʻ', 'ö'), ("O'", 'Ö'), ("o'", 'ö'),
        ('G‘', 'Ğ'), ('g‘', 'ğ'), ('Gʼ', 'Ğ'), ('gʼ', 'ğ'),
        ('Gʻ', 'Ğ'), ('gʻ', 'ğ'), ("G'", 'Ğ'), ("g'", 'ğ'),
        ('SH', 'Ş'), ('Sh', 'Ş'), ('sh', 'ş'),
        ('CH', 'Ç'), ('Ch', 'Ç'), ('ch', 'ç'),
    )
    for legacy, current in replacements:
        text = text.replace(legacy, current)
    return text


def canonical_uzbek_text(text):
    """Canonical key for matching UI strings written in either alphabet."""
    text = to_new_uzbek_alphabet(text)
    text = (
        text.replace('Ö', 'O').replace('ö', 'o')
        .replace('Ğ', 'G').replace('ğ', 'g')
        .replace('Ş', 'Sh').replace('ş', 'sh')
        .replace('Ç', 'Ch').replace('ç', 'ch')
    )
    return ''.join(
        character for character in text.casefold()
        if character not in {"'", '‘', 'ʼ', 'ʻ'}
    )


UI_TRANSLATIONS = {
    'Asosiy': {'ru': 'Главная', 'en': 'Home'},
    "Litsey va ta'lim": {'ru': 'Лицей и образование', 'en': 'Lyceum and education'},
    'Rahbariyat': {'ru': 'Руководство', 'en': 'Leadership'},
    "Kafedralar va yo'nalishlar": {'ru': 'Кафедры и направления', 'en': 'Departments and programs'},
    'Litsey Tarixi va Nizomi': {'ru': 'История и устав лицея', 'en': 'Lyceum history and charter'},
    'Litsey nizomi va odob-axloq qoidasi': {'ru': 'Устав лицея и правила внутреннего распорядка', 'en': 'Lyceum charter and conduct rules'},
    "O'quvchilar uchun": {'ru': 'Ученикам', 'en': 'For students'},
    'Dars va imtihon jadvali': {'ru': 'Расписание занятий и экзаменов', 'en': 'Class and exam schedules'},
    'To\'garaklar va Klubatlar': {'ru': 'Кружки и клубы', 'en': 'Clubs and activities'},
    "To'garaklar va klublar": {'ru': 'Кружки и клубы', 'en': 'Clubs and activities'},
    'Elektron kutubxona': {'ru': 'Электронная библиотека', 'en': 'Digital library'},
    'Yangiliklar': {'ru': 'Новости', 'en': 'News'},
    "Ma'lumotlar": {'ru': 'Информация', 'en': 'Information'},
    'Statistika va yutuqlar': {'ru': 'Статистика и достижения', 'en': 'Statistics and achievements'},
    'Ochiq ma\'lumotlar': {'ru': 'Открытые данные', 'en': 'Open data'},
    'Davlat ramzlari': {'ru': 'Государственные символы', 'en': 'National symbols'},
    'Murojaatlar': {'ru': 'Обращения', 'en': 'Requests'},
    'Qabul 2027-2028': {'ru': 'Приём 2027-2028', 'en': 'Admissions 2027-2028'},
    'Qabul 2026-2027': {'ru': 'Приём 2026-2027', 'en': 'Admissions 2026-2027'},
    'Fan olimpiadalari': {'ru': 'Предметные олимпиады', 'en': 'Subject Olympiads'},
    "Olimpiada e'lonlari": {'ru': 'Объявления об олимпиадах', 'en': 'Olympiad announcements'},
    'Natijalar': {'ru': 'Результаты', 'en': 'Results'},
    'Litsey Haqida': {'ru': 'О лицее', 'en': 'About the lyceum'},
    'Tezkor Havolalar': {'ru': 'Быстрые ссылки', 'en': 'Quick links'},
    "Yangiliklar va E'lonlar": {'ru': 'Новости и объявления', 'en': 'News and announcements'},
    'Asosiy sahifa': {'ru': 'Главная страница', 'en': 'Home page'},
    'Rahbariyat tarkibi': {'ru': 'Руководство', 'en': 'Leadership team'},
    'Fan olimpiadalari': {'ru': 'Предметные олимпиады', 'en': 'Subject Olympiads'},
    'Bog\'lanish': {'ru': 'Контакты', 'en': 'Contact'},
    "Barcha huquqlar himoyalangan.": {'ru': 'Все права защищены.', 'en': 'All rights reserved.'},
    "O'quvchilar Soni": {'ru': 'Количество учеников', 'en': 'Number of students'},
    "Malakali O'qituvchilar": {'ru': 'Квалифицированные преподаватели', 'en': 'Qualified teachers'},
    'Zamonaviy Laboratoriyalar': {'ru': 'Современные лаборатории', 'en': 'Modern laboratories'},
    'Otm Kiriş Körsatkiç %': {'ru': 'Показатель поступления в ООТГ %', 'en': 'OOTG Admission Rate %'},
    'Zamonaviy öquv xonalari': {'ru': 'Современные учебные помещения', 'en': 'Modern classrooms'},
    'Mirzo Uluğbek nomidagi Samarqand davlat texnika universiteti akademik litseyi.': {
        'ru': 'Академический лицей Самаркандского государственного технического университета имени Мирзо Улугбека.',
        'en': 'Mirzo Ulugbek Samarkand State Technical University Academic Lyceum.',
    },
    "Litseyimizdagi eng so'nggi yangilik va voqealar bilan tanishing": {'ru': 'Последние новости и события нашего лицея', 'en': 'The latest news and events from our lyceum'},
    'Barcha yangiliklar': {'ru': 'Все новости', 'en': 'All news'},
    "Batafsil o'qish": {'ru': 'Читать далее', 'en': 'Read more'},
    'Hozircha yangiliklar joylanmagan.': {'ru': 'Пока новостей нет.', 'en': 'No news has been published yet.'},
    'Litsey Rahbariyati': {'ru': 'Руководство лицея', 'en': 'Lyceum leadership'},
    'Kafedralar va O\'quv Yo\'nalishlari': {'ru': 'Кафедры и учебные направления', 'en': 'Departments and academic programs'},
    'Fan Olimpiadalari va Musobaqalar': {'ru': 'Предметные олимпиады и соревнования', 'en': 'Subject Olympiads and competitions'},
    'O\'zbekiston Respublikasi Davlat Ramzlari': {'ru': 'Государственные символы Республики Узбекистан', 'en': 'State symbols of the Republic of Uzbekistan'},
    'Ramzlar menyusi': {'ru': 'Меню символов', 'en': 'Symbols menu'},
    'Ma\'lumot topilmadi.': {'ru': 'Информация не найдена.', 'en': 'Information not found.'},
    'Qidirish': {'ru': 'Поиск', 'en': 'Search'},
    'Barchasi': {'ru': 'Все', 'en': 'All'},
    'Qidirish...': {'ru': 'Поиск...', 'en': 'Search...'},
    "Sizning so'rovingiz bo'yicha hech qanday yangilik topilmadi.": {'ru': 'По вашему запросу ничего не найдено.', 'en': 'No news matched your search.'},
    "Shuningdek o'qing": {'ru': 'Читайте также', 'en': 'Related stories'},
    "Biz Bilan Bog'lanish": {'ru': 'Свяжитесь с нами', 'en': 'Contact us'},
    "Savol, taklif yoki murojaatlaringiz bo'lsa bizga xabar qoldiring": {'ru': 'Оставьте нам сообщение, если у вас есть вопрос, предложение или обращение', 'en': 'Send us a message if you have a question, suggestion, or request'},
    "Aloqa Ma'lumotlari": {'ru': 'Контактная информация', 'en': 'Contact information'},
    'Manzil': {'ru': 'Адрес', 'en': 'Address'},
    'Telefon raqamlar': {'ru': 'Телефоны', 'en': 'Phone numbers'},
    'Elektron Pochta': {'ru': 'Электронная почта', 'en': 'Email'},
    'Ish tartibi': {'ru': 'График работы', 'en': 'Working hours'},
    'Murojaat Yuborish': {'ru': 'Отправить обращение', 'en': 'Send a message'},
    'Ismingiz *': {'ru': 'Ваше имя *', 'en': 'Your name *'},
    'Ism va familiyangiz': {'ru': 'Имя и фамилия', 'en': 'First and last name'},
    'Telefon raqam *': {'ru': 'Номер телефона *', 'en': 'Phone number *'},
    'E-pochta (ixtiyoriy)': {'ru': 'Электронная почта (необязательно)', 'en': 'Email (optional)'},
    'Mavzu': {'ru': 'Тема', 'en': 'Subject'},
    'Murojaat mavzusi': {'ru': 'Тема обращения', 'en': 'Message subject'},
    'Xabar matni *': {'ru': 'Текст сообщения *', 'en': 'Message *'},
    'Xabaringizni shu yerga yozing...': {'ru': 'Напишите сообщение здесь...', 'en': 'Write your message here...'},
    'Xabarni Yuborish': {'ru': 'Отправить сообщение', 'en': 'Send message'},
    'Qabul muddati': {'ru': 'Сроки приёма', 'en': 'Admission period'},
    'Umumiy kvota': {'ru': 'Общая квота', 'en': 'Total quota'},
    'Imtihon shakli': {'ru': 'Формат экзамена', 'en': 'Exam format'},
    'Talabgor': {'ru': 'Кандидаты', 'en': 'Applicants'},
    'Qabul 2025-2026': {'ru': 'Приём 2025-2026', 'en': 'Admissions 2025-2026'},
    'Ta\'lim yo\'nalishlari': {'ru': 'Направления обучения', 'en': 'Study programs'},
    'Kerakli hujjatlar ro\'yxati': {'ru': 'Список необходимых документов', 'en': 'Required documents'},
    'Qabul komissiyasi': {'ru': 'Приёмная комиссия', 'en': 'Admissions office'},
    'Savollaringiz bo\'lsa, biz bilan bog\'laning:': {'ru': 'Если у вас есть вопросы, свяжитесь с нами:', 'en': 'Contact us if you have any questions:'},
    'Qabul bosqichlari': {'ru': 'Этапы приёма', 'en': 'Admission steps'},
    'Hujjat topshirish': {'ru': 'Подача документов', 'en': 'Submit documents'},
    'Natijalar e\'lon qilinishi': {'ru': 'Объявление результатов', 'en': 'Results announcement'},
    'Fan olimpiadalari e\'lonlari va natijalari': {'ru': 'Объявления и результаты предметных олимпиад', 'en': 'Subject Olympiad announcements and results'},
    'Natijalar faylini yuklab olish (PDF)': {'ru': 'Скачать файл с результатами (PDF)', 'en': 'Download results (PDF)'},
    'Hozirda faol fan olimpiadalari e\'lon qilinmagan.': {'ru': 'Активные предметные олимпиады пока не объявлены.', 'en': 'There are no active Olympiad announcements yet.'},
    'Asosiy — SamDTU Akademik Litseyi': {'ru': 'Главная — Академический лицей SamDTU', 'en': 'Home — SamDTU Academic Lyceum'},
    'Oldingi': {'ru': 'Предыдущий', 'en': 'Previous'},
    'Keyingi': {'ru': 'Следующий', 'en': 'Next'},
    'OOTG Kirish Ko\'rsatkich %': {'ru': 'Показатель поступления по ООТГ %', 'en': 'OOTG Admission Rate %'},
    'Litseyimizni samarali boshqarayotgan rahbarlar va mutaxassislar': {'ru': 'Руководители и специалисты, эффективно управляющие нашим лицейем', 'en': 'Leaders and specialists effectively managing our lyceum'},
    'Barcha rahbariyat': {'ru': 'Вся руководство', 'en': 'All leadership'},
    'Rahbariyat a\'zolari kiritilmagan.': {'ru': 'Члены руководства не указаны.', 'en': 'Leadership members have not been added.'},
    'Litseyimizdagi barcha rasmiy yangiliklar va e\'lonlar arxivi': {'ru': 'Архив всех официальных новостей и объявлений лицея', 'en': 'Archive of all official news and announcements from the lyceum'},
    'marta ko\'rildi': {'ru': 'просмотров', 'en': 'views'},
    'Mirzo Ulug\'bek nomidagi Samarqand Davlat Texnika Universiteti Akademik Litseyining rahbariyati va kafedra mudirlari': {'ru': 'Руководство и заведующие кафедрами Академического лицея Самаркандского государственного технического университета имени Мирзо Улугбека', 'en': 'Leadership and department heads of the Mirzo Ulugbek Samarkand State Technical University Academic Lyceum'},
    'Telefon': {'ru': 'Телефон', 'en': 'Phone'},
    'Email': {'ru': 'Эл. почта', 'en': 'Email'},
    'Qabul kunlari': {'ru': 'Дни приёма', 'en': 'Reception days'},
    'Rahbariyat ma\'lumotlari kiritilmoqda.': {'ru': 'Информация о руководстве добавляется.', 'en': 'Leadership information is being added.'},
    'Litseyimizda faoliyat yuritayotgan kafedralar va yo\'nalishlar haqida ma\'lumot': {'ru': 'Информация о действующих кафедрах и направлениях нашего лицея', 'en': 'Information about departments and programs at our lyceum'},
    'Kafedra mudiri': {'ru': 'Заведующий кафедрой', 'en': 'Department head'},
    'Kafedralar ma\'lumotlari tez orada joylashtiriladi.': {'ru': 'Информация о кафедрах будет размещена в ближайшее время.', 'en': 'Department information will be published soon.'},
    'Vatanimizning muqaddas ramzlari va davlat timsollari': {'ru': 'Священные символы и государственные символы нашей Родины', 'en': 'The sacred symbols and national emblems of our homeland'},
    'Davlat ramzlari ro\'yxati': {'ru': 'Список государственных символов', 'en': 'List of national symbols'},
    'Mirzo Ulug\'bek nomidagi Samarqand Davlat Texnika Universiteti Akademik Litseyi': {'ru': 'Академический лицей Самаркандского государственного технического университета имени Мирзо Улугбека', 'en': 'Mirzo Ulugbek Samarkand State Technical University Academic Lyceum'},
    'Mirzo Ulug\'bek nomidagi Samarqand Davlat Texnika Universiteti Akademik Litseyi — aniq va tabiiy fanlar bo\'yicha chuqurlashtirilgan bilim beruvchi zamonaviy ta\'lim maskani.': {'ru': 'Академический лицей Самаркандского государственного технического университета имени Мирзо Улугбека — современный учебный центр углубленного образования по точным и естественным наукам.', 'en': 'Mirzo Ulugbek Samarkand State Technical University Academic Lyceum is a modern educational institution providing in-depth education in exact and natural sciences.'},
    'Samarqand shahri, Dagbitskaya ko\'chasi 45-uy': {'ru': 'г. Самарканд, улица Дагбитская, дом 45', 'en': '45 Dagbitskaya Street, Samarkand'},
    'Samarqand shahri, Dagbitskaya ko\'chasi 45-uy (SamDAQI bosh binosi ro\'parasi)': {'ru': 'г. Самарканд, улица Дагбитская, дом 45 (напротив главного корпуса SamDAQI)', 'en': '45 Dagbitskaya Street, Samarkand (opposite the main SamDAQI building)'},
    'Dushanba - Shanba': {'ru': 'Понедельник - Суббота', 'en': 'Monday - Saturday'},
    'Yakshanba': {'ru': 'Воскресенье', 'en': 'Sunday'},
    'Dam olish kuni': {'ru': 'Выходной', 'en': 'Day off'},
    'Murojaatingiz yuborildi. Rahmat!': {'ru': 'Ваше обращение отправлено. Спасибо!', 'en': 'Your message has been sent. Thank you!'},
    'Qabul 2026-2027': {'ru': 'Приём 2026-2027', 'en': 'Admissions 2026-2027'},
    'Qabul muddati': {'ru': 'Сроки приёма', 'en': 'Admission period'},
    'Umumiy kvota': {'ru': 'Общая квота', 'en': 'Total quota'},
    'Imtihon shakli': {'ru': 'Формат экзамена', 'en': 'Exam format'},
    'Talabgor': {'ru': 'Кандидаты', 'en': 'Applicants'},
    '2 bosqichli: yozma + DTM test': {'ru': '2 этапа: письменный экзамен + тест DTM', 'en': 'Two stages: written exam + DTM test'},
    '9-sinfni bitirganlar': {'ru': 'Выпускники 9-х классов', 'en': '9th-grade graduates'},
    'Ta\'lim yo\'nalishlari': {'ru': 'Направления обучения', 'en': 'Study programs'},
    'Aniq fanlar — Texnika yo\'nalishi': {'ru': 'Точные науки — техническое направление', 'en': 'Exact sciences — technical program'},
    'Aniq fanlar — Iqtisod yo\'nalishi': {'ru': 'Точные науки — экономическое направление', 'en': 'Exact sciences — economics program'},
    'Tabiiy fanlar yo\'nalishi': {'ru': 'Направление естественных наук', 'en': 'Natural sciences program'},
    'Xorijiy filologiya yo\'nalishi': {'ru': 'Направление иностранной филологии', 'en': 'Foreign philology program'},
    'Kerakli hujjatlar ro\'yxati': {'ru': 'Список необходимых документов', 'en': 'Required documents'},
    '9-sinf shahodatnomasi (attestat) nusxasi': {'ru': 'Копия аттестата об окончании 9-го класса', 'en': 'Copy of 9th-grade certificate'},
    'Tug\'ilganlik haqida guvohnoma yoki ID-karta nusxasi': {'ru': 'Копия свидетельства о рождении или ID-карты', 'en': 'Copy of birth certificate or ID card'},
    '3×4 o\'lchamdagi 6 dona rangli fotosurat': {'ru': '6 цветных фотографий размером 3×4', 'en': 'Six 3×4 color photographs'},
    'Tibbiy ma\'lumotnoma (086-U shakl)': {'ru': 'Медицинская справка (форма 086-У)', 'en': 'Medical certificate (Form 086-U)'},
    'Qabul komissiyasi': {'ru': 'Приёмная комиссия', 'en': 'Admissions office'},
    'Savollaringiz bo\'lsa, biz bilan bog\'laning:': {'ru': 'Если у вас есть вопросы, свяжитесь с нами:', 'en': 'If you have questions, please contact us:'},
    'Ish vaqti': {'ru': 'Часы работы', 'en': 'Working hours'},
    'Du–Ju, 8:00–17:00': {'ru': 'Пн–Сб, 8:00–17:00', 'en': 'Mon–Sat, 8:00–17:00'},
    'Qabul bosqichlari': {'ru': 'Этапы приёма', 'en': 'Admission stages'},
    'Hujjat topshirish': {'ru': 'Подача документов', 'en': 'Submit documents'},
    'Birinchi bosqich — Yozma imtihon': {'ru': 'Первый этап — письменный экзамен', 'en': 'First stage — written exam'},
    'Ikkinchi bosqich — DTM test': {'ru': 'Второй этап — тест DTM', 'en': 'Second stage — DTM test'},
    'Natijalar e\'lon qilinishi': {'ru': 'Объявление результатов', 'en': 'Results announcement'},
    'Tanlangan yönaliş böyiça test topshiriqlari': {
        'ru': 'Тестовые задания по выбранному направлению',
        'en': 'Test tasks according to the selected program',
    },
    "Umumiy örta ta'lim maktabining 9-sinf bitiruvçilari": {
        'ru': 'Выпускники 9-х классов общеобразовательных школ',
        'en': 'Graduates of grade 9 of general secondary schools',
    },
    'Yangi öquv yili': {'ru': 'Новый учебный год', 'en': 'New academic year'},
    'Akademik litseyni bitirgan öquvçilarga diplom va yönalişi böyiça mutaxassislik sertifikati beriladi.': {
        'ru': 'Выпускникам академического лицея выдаются диплом и сертификат специалиста по направлению.',
        'en': 'Academic lyceum graduates receive a diploma and a specialist certificate in their program.',
    },
    'Öqiş muddati-2 yil, qöşni viloyatlar va uzoq tumanlardan kelgan öquvçilar imtiyozli ovqatlanish hamda yotoqxona bilan taʼminlanadi.': {
        'ru': 'Срок обучения — 2 года. Учащиеся из соседних областей и отдалённых районов обеспечиваются льготным питанием и общежитием.',
        'en': 'The study period is 2 years. Students from neighboring regions and remote districts are provided with preferential meals and dormitory accommodation.',
    },
    'Ota-ona passport nusxasi': {'ru': 'Копия паспорта родителей', 'en': 'Copy of the parents’ passports'},
    'Hujjatlarni my.edu.uz platformasi orqali topshirish mumkin.': {
        'ru': 'Документы можно подать через платформу my.edu.uz.',
        'en': 'Documents can be submitted through the my.edu.uz platform.',
    },
    'Birinchi bosqich — Ijodiy ish': {'ru': 'Первый этап — творческая работа', 'en': 'First stage — creative work'},
    "Faqat Aniq fanlar-3 (Dizayn-matematika, rasm, chizmachilik) yönalishi uchun ijodiy ish.": {
        'ru': 'Творческая работа только для направления «Точные науки-3 (дизайн-математика, рисунок, черчение)».',
        'en': 'Creative work only for the Exact sciences-3 (Design-mathematics, drawing, drafting) program.',
    },
    'Ikkinchi bosqich — Test topshiriqlari': {'ru': 'Второй этап — тестовые задания', 'en': 'Second stage — test tasks'},
    "Tanlangan yönaliş böyiça Bilim va malakalarni baholaş agentligi tamonidan test topshiriqlari.": {
        'ru': 'Тестовые задания Агентства по оценке знаний и квалификации по выбранному направлению.',
        'en': 'Test tasks by the Agency for Assessment of Knowledge and Skills according to the selected program.',
    },
    'Akademik Litseyning Ustavi': {'ru': 'Устав академического лицея', 'en': 'Academic Lyceum Charter'},
    'Mundarija': {'ru': 'Содержание', 'en': 'Contents'},
    'Kirish': {'ru': 'Введение', 'en': 'Introduction'},
    "O'zbekiston Respublikasi davlat bayrog'i": {'ru': 'Государственный флаг Республики Узбекистан', 'en': 'State Flag of the Republic of Uzbekistan'},
    "O'zbekiston Respublikasi davlat gerbi": {'ru': 'Государственный герб Республики Узбекистан', 'en': 'State Emblem of the Republic of Uzbekistan'},
    "O'zbekiston Respublikasi davlat madhiyasi": {'ru': 'Государственный гимн Республики Узбекистан', 'en': 'State Anthem of the Republic of Uzbekistan'},
    "O'zbekiston Respublikasi konstitutsiyasi": {'ru': 'Конституция Республики Узбекистан', 'en': 'Constitution of the Republic of Uzbekistan'},
    'Asosiy — SamDTU Akademik Litseyi': {'ru': 'Главная — Академический лицей SamDTU', 'en': 'Home — SamDTU Academic Lyceum'},
    "3×4 o'lchamdagi 6 dona rangli fotosurat": {'ru': '6 цветных фотографий размером 3×4', 'en': 'Six 3×4 color photographs'},
    "Kvotalar va yo'nalishlar": {'ru': 'Квоты и направления', 'en': 'Quotas and programs'},
    'Qabul komissiyasiga barcha talab etilgan hujjatlarni taqdim eting': {'ru': 'Предоставьте в приемную комиссию все необходимые документы', 'en': 'Submit all required documents to the admissions office'},
    "Tanlangan yo'nalish fanlari bo'yicha yozma sinov": {'ru': 'Письменный экзамен по предметам выбранного направления', 'en': 'Written examination in the subjects of the selected program'},
    "Davlat Test Markazi tomonidan o'tkaziladigan test sinovi": {'ru': 'Тестовые испытания Государственного центра тестирования', 'en': 'Test examination conducted by the State Testing Center'},
    "Tanlov natijalari e'lon qilinib, qabul qilingan o'quvchilar ro'yxati chiqariladi": {'ru': 'Результаты конкурса объявляются, и публикуется список принятых учащихся', 'en': 'Competition results are announced and the list of admitted students is published'},
}


@register.simple_tag(takes_context=True)
def localized(context, instance, field_name):
    language_code = context['request'].LANGUAGE_CODE
    if language_code in {'ru', 'en'}:
        translated_value = getattr(instance, f'{field_name}_{language_code}', '')
        if translated_value:
            return translated_value
    value = getattr(instance, field_name, '')
    if language_code == 'uz':
        return to_new_uzbek_alphabet(value)
    return value


@register.simple_tag(takes_context=True)
def ui(context, text):
    language_code = context['request'].LANGUAGE_CODE
    canonical_text = canonical_uzbek_text(text)
    for source_text, translations in UI_TRANSLATIONS.items():
        if canonical_uzbek_text(source_text) == canonical_text:
            if language_code in {'ru', 'en'}:
                return translations.get(language_code, text)
            break
    if language_code == 'uz':
        return to_new_uzbek_alphabet(text)
    return text
