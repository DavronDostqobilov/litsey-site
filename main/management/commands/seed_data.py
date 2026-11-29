from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
import os
from main.models import (
    Banner, NewsCategory, News, Leadership, Department,
    StateSymbol, AdmissionInfo, Olympiad
)

class Command(BaseCommand):
    help = "Seeds default data for SamDAQI Academic Lyceum site"

    def handle(self, *args, **kwargs):
        self.stdout.write("Seeding data...")

        # 1. Superuser creation
        if not User.objects.filter(username='admin').exists():
            password = os.getenv('DJANGO_SUPERUSER_PASSWORD')
            if password:
                User.objects.create_superuser(
                    os.getenv('DJANGO_SUPERUSER_USERNAME', 'admin'),
                    os.getenv('DJANGO_SUPERUSER_EMAIL', 'admin@litsey.uz'),
                    password,
                )
                self.stdout.write(self.style.SUCCESS("Superuser created from environment variables."))
            else:
                self.stdout.write(self.style.WARNING(
                    "Superuser not created: set DJANGO_SUPERUSER_PASSWORD."
                ))

        # 2. Hero Banner
        if not Banner.objects.exists():
            Banner.objects.create(
                title="MIRZO ULUGBEK NOMIDAGI SAMARQAND DAVLAT ARXITEKTURA-QURILISH UNIVERSITETI AKADEMIK LITSEYI",
                title_ru="АКАДЕММИЧЕСКИЙ ЛИЦЕЙ САМАРКАНДСКОГО ГОСУДАРСТВЕННОГО ТЕХНИЧЕСКОГО УНИВЕРСИТЕТА ИМЕНИ МИРЗО УЛУГБЕКА",
                title_en="ACADEMIC LYCEUM OF MIRZO ULUGBEK SAMARKAND STATE TECHNICAL UNIVERSITY",
                subtitle="Zamonaviy bilimlar va nufuzli ta'lim maskani",
                subtitle_ru="Современные знания и престижное образовательное учреждение",
                subtitle_en="Modern knowledge and a prestigious educational institution",
                image="hero_architectural.jpg",
                order=1,
                is_active=True
            )
            self.stdout.write(self.style.SUCCESS("Banner created."))

        # 3. News Categories
        cat_education, _ = NewsCategory.objects.get_or_create(name="Ta'lim va Fan", slug="talim-va-fan", defaults={'name_ru': 'Образование и наука', 'name_en': 'Education and Science'})
        cat_events, _ = NewsCategory.objects.get_or_create(name="Tadbirlar", slug="tadbirlar", defaults={'name_ru': 'Мероприятия', 'name_en': 'Events'})
        cat_sports, _ = NewsCategory.objects.get_or_create(name="Sport va Madaniyat", slug="sport-va-madaniyat", defaults={'name_ru': 'Спорт и культура', 'name_en': 'Sports and Culture'})

        # 4. News Articles
        if not News.objects.exists():
            News.objects.create(
                title="2026-2027 o'quv yili uchun qabul jarayonlari boshlandi",
                slug="2026-2027-oquv-yili-qabul-jarayonlari",
                category=cat_education,
                image="lyceum_building.jpg",
                summary="Mirzo Ulug'bek nomidagi Samarqand Davlat Texnika Universiteti Akademik Litseyiga 9-sinf bitiruvchilaridan arizalar qabul qilinmoqda.",
                content="SamDAQI Akademik Litseyiga 2026-2027 o'quv yili uchun qabul jarayonlari rasman boshlandi. Abituriyentlar online shaklda va litsey qabul komissiyasi orqali hujjat topshirishlari mumkin. Akademik litseyda aniq fanlar (texnika va iqtisod) hamda xorijiy filologiya yo'nalishlari bo'yicha chuqurlashtirilgan mashg'ulotlar olib boriladi.",
                is_featured=True,
                views_count=142
            )

            News.objects.create(
                title="Litsey o'quvchilari respublika fan olimpiadasida faxrli o'rinlarni egallashdi",
                slug="respublika-fan-olimpiadasi-yutuqlari",
                category=cat_events,
                image="hero_architectural.jpg",
                summary="Matematika va fizika fanlari bo'yicha o'tkazilgan respublika olimpiadasida litseyimiz o'quvchilari oltin va kumush medallarga sazovor bo'lishdi.",
                content="Joriy yilda o'tkazilgan Respublika fan olimpiadasining yakuniy bosqichida Samarqand Davlat Arxitektura-Qurilish Universiteti Akademik Litseyi 2-bosqich o'quvchilari yuqori natijalarni ko'rsatishdi. G'oliblarga oliy o'quv yurtlariga imtiyozli kirish sertifikatlari topshirildi.",
                is_featured=True,
                views_count=98
            )

            News.objects.create(
                title="Arxitektura va loyihalash laboratoriyasiga yangi zamonaviy uskunalar keltirildi",
                slug="arxitektura-laboratoriyasi-yangilandi",
                category=cat_education,
                image="hero_architectural.jpg",
                summary="3D modellashtirish va grafik dizayn mashg'ulotlari uchun mo'ljallangan yangi kompyuter laboratoriyasi foydalanishga topshirildi.",
                content="Litseyimizda iqtidorli yoshlarni qo'llab-quvvatlash va zamonaviy arxitektura asoslarini amalda o'rgatish maqsadida eng so'nggi rusumdagi grafik stansiyalar va 3D printerlar bilan jihozlangan laboratoriya tashkil etildi.",
                is_featured=False,
                views_count=75
            )
            self.stdout.write(self.style.SUCCESS("News articles created."))

        # 5. Leadership
        if not Leadership.objects.exists():
            Leadership.objects.create(
                full_name="Prof. Ergashev Nodirbek Rahmonovich",
                position="Litsey Direktori",
                degree="Texnika fanlari nomzodi, Dotsent",
                phone="+998 66 237-12-34",
                email="director@samdaqi-litsey.uz",
                reception_hours="Dushanba - Chorshanba (14:00 - 17:00)",
                bio="Ko'p yillik ta'lim va ilmiy-pedagogik tajribaga ega mutaxassis.",
                order=1
            )
            Leadership.objects.create(
                full_name="Karimov Jamshid Boburovich",
                position="O'quv ishlari bo'yicha direktor o'rinbosari",
                degree="Pedagogika fanlari bo'yicha falsafa doktori (PhD)",
                phone="+998 66 237-12-35",
                email="oquv@samdaqi-litsey.uz",
                reception_hours="Seshanba - Juma (10:00 - 13:00)",
                bio="O'quv rejalari va innovatsion pedagogik texnologiyalarni joriy etishga mas'ul.",
                order=2
            )
            Leadership.objects.create(
                full_name="Tursunova Nilufar Akbarovna",
                position="Ma'naviyat va ma'rifat ishlari bo'yicha o'rinbosar",
                degree="Katta o'qituvchi",
                phone="+998 66 237-12-36",
                email="manaviyat@samdaqi-litsey.uz",
                reception_hours="Dushanba - Payshanba (09:00 - 12:00)",
                bio="Ma'naviy-ma'rifiy va tarbiyaviy ishlarni tashkil etadi.",
                order=3
            )
            self.stdout.write(self.style.SUCCESS("Leadership seeded."))

        # 6. Departments
        if not Department.objects.exists():
            Department.objects.create(
                name="Aniq Fanlar (Texnika)",
                code="310001",
                description="Matematika, Fizika va Informatika fanlari chuqurlashtirilgan holda o'qitiladi. Arxitektura va muhandislik yo'nalishlariga tayyorlaydi.",
                head_name="Ismoilov Temur Malikovich"
            )
            Department.objects.create(
                name="Aniq Fanlar (Iqtisod)",
                code="310002",
                description="Matematika, Ingliz tili va Ona tili yo'nalishi bo'yicha tayyorgarlik ko'riladi.",
                head_name="Sharipova Malika Rustamovna"
            )
            Department.objects.create(
                name="Xorijiy Filologiya",
                code="320001",
                description="Ingliz, Nemis va Fransuz tillari hamda jahon adabiyoti chuqurlashtirib o'rgatiladi.",
                head_name="Jonibekov Shavkat Hamidovich"
            )
            self.stdout.write(self.style.SUCCESS("Departments seeded."))

        # 7. State Symbols
        if not StateSymbol.objects.exists():
            StateSymbol.objects.create(
                symbol_type="flag",
                title="O'zbekiston Respublikasi Davlat Bayrog'i",
                description="O'zbekiston Respublikasi Davlat bayrog'i 1991-yil 18-noyabrda qabul qilingan.",
                content="O'zbekiston Respublikasining Davlat bayrog'i O'zbekiston Respublikasi davlat suverenitetining ramzidir. Bayroqdagi moviy rang — musaffo osmon va obihayot ramzi. Oq rang — tinchlik va poklik timsoli. Yashil rang — tabiatning yangilanishi va serhosillik ramzi. Qizil chiziqlar — har bir tirik jonzotning tomirida jo'sh urayotgan hayotiy kuchdir."
            )
            StateSymbol.objects.create(
                symbol_type="emblem",
                title="O'zbekiston Respublikasi Davlat Gerbi",
                description="O'zbekiston Respublikasi Davlat gerbi 1992-yil 2-iyulda qabul qilingan.",
                content="O'zbekiston Respublikasi Davlat gerbi tasvirida: tog'lar, daryolar va so'l tomoni bug'doy boshoqlaridan, o'ng tomoni esa chanoqlari ochilgan paxta shoxlaridan iborat chambarakka o'ralgan cheksiz quyosh nurlari sochib turgan musaffo osmon aks etgan."
            )
            StateSymbol.objects.create(
                symbol_type="anthem",
                title="O'zbekiston Respublikasi Davlat Madhiyasi",
                description="O'zbekiston Respublikasi Davlat madhiyasi 1992-yil 10-dekabrda qabul qilingan. She'ri: Abdulla Oripov, Musiqasi: Mutal Burhonov.",
                content="Serquyosh hurlk o'lkam, elga baht, najot,\nSen o'zing do'stlarga yo'ldosh, mehribon!\nYashnagay to abad ilmu fan, ijod,\nShuhrating porlasin toki bor jahon!\n\nNaqorat:\nOltin bu vodiylar — jon O'zbekiston,\nAjdodlar mardona ruhi senga yor!\nUlug' el qudrati jo'sh urgan zamon,\nOlamni mahliyo aylagan diyor!"
            )
            StateSymbol.objects.create(
                symbol_type="constitution",
                title="O'zbekiston Respublikasi Konstitutsiyasi",
                description="O'zbekiston Respublikasi Konstitutsiyasi (Yangi tahrirdagi Konstitutsiya 2023-yil 30-aprelda umumxalq referendumi orqali qabul qilingan).",
                content="Konstitutsiya inson va fuqaroning huquq hamda erkinliklarini, davlat tuzilishi va hokimiyat organlari tizimini belgilovchi oliy yuridik kuchga ega davlat qonunidir."
            )
            self.stdout.write(self.style.SUCCESS("State symbols seeded."))

        # 8. Admission Info
        if not AdmissionInfo.objects.exists():
            AdmissionInfo.objects.create(
                academic_year="2026-2027",
                title="2026-2027 o'quv yili uchun abituriyentlarni qabul qilish tartibi",
                title_ru="Порядок приема абитуриентов на 2026-2027 учебный год",
                title_en="Admission procedure for the 2026-2027 academic year",
                content="Akademik litseyga hujjatlar qabul qilish 2026-yil 10-iyundan 10-iyulgacha davom etadi. Qabul imtihonlari 2 bosqichda: yozma ish va DTM test sinovlari shaklida o'tkaziladi.",
                content_ru="Прием документов осуществляется приемной комиссией лицея. Конкурс проводится в два этапа: письменная работа и тестовые испытания.",
                content_en="Documents are accepted by the lyceum admissions commission. The competition consists of two stages: a written exam and test examinations.",
                quota_info="Jami qabul kvotasi: 240 ta o'rin. Aniq fanlar (Texnika): 120 ta, Aniq fanlar (Iqtisod): 60 ta, Xorijiy filologiya: 60 ta.",
                quota_info_ru="Общая квота: 240 мест. Техническое направление: 120, экономическое направление: 60, иностранная филология: 60.",
                quota_info_en="Total quota: 240 places. Technical program: 120, economics program: 60, foreign philology: 60."
            )
            self.stdout.write(self.style.SUCCESS("Admission info seeded."))

        # 9. Olympiad
        if not Olympiad.objects.exists():
            Olympiad.objects.create(
                title="Matematika va Geometriya Fanidan Litsey Ochiq Olimpiadasi",
                subject="Matematika",
                event_date="2025-10-15",
                description="Umumta'lim maktablarining 9-sinf o'quvchilari o'rtasida o'tkaziladigan viloyat ochiq olimpiadasi.",
                is_active=True
            )
            self.stdout.write(self.style.SUCCESS("Olympiad seeded."))

        self.stdout.write(self.style.SUCCESS("Data seeding completed successfully!"))
