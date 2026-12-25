from django.template import Context, Template
from django.conf import settings
from django.test import RequestFactory, SimpleTestCase, TestCase
from django.urls import reverse

from .models import Banner, News


class LocalizedContentTests(SimpleTestCase):
	def setUp(self):
		self.request = RequestFactory().get('/')

	def render_title(self, language_code, **values):
		self.request.LANGUAGE_CODE = language_code
		banner = Banner(title='Uzbek title', **values)
		template = Template("{% load language_tags %}{% localized banner 'title' %}")
		return template.render(Context({'request': self.request, 'banner': banner}))

	def test_uses_selected_translation(self):
		self.assertEqual(self.render_title('ru', title_ru='Русский заголовок'), 'Русский заголовок')

	def test_falls_back_to_uzbek_when_translation_is_empty(self):
		self.assertEqual(self.render_title('en', title_en=''), 'Uzbek title')

	def test_uzbek_fallback_uses_new_alphabet(self):
		self.request.LANGUAGE_CODE = 'uz'
		banner = Banner(title="Oʻzbek tili: togʻ, shahar, choy")
		template = Template("{% load language_tags %}{% localized banner 'title' %}")
		rendered = template.render(Context({'request': self.request, 'banner': banner}))
		self.assertEqual(rendered, 'Özbek tili: toğ, şahar, çoy')


class NewUzbekAlphabetUITests(SimpleTestCase):
	def setUp(self):
		self.request = RequestFactory().get('/')

	def render_ui(self, language_code, text):
		self.request.LANGUAGE_CODE = language_code
		template = Template("{% load language_tags %}{% ui text %}")
		return template.render(Context({'request': self.request, 'text': text}))

	def test_ui_text_is_converted_for_uzbek(self):
		self.assertEqual(
			self.render_ui('uz', "O'quvchilar uchun"),
			'Öquvçilar uçun',
		)

	def test_ui_translations_still_work_with_new_alphabet_source(self):
		self.assertEqual(self.render_ui('ru', 'Öquvchilar uçun'), 'Ученикам')
		self.assertEqual(self.render_ui('en', 'Öquvchilar uçun'), 'For students')

	def test_stats_and_footer_text_are_translated(self):
		self.assertEqual(
			self.render_ui('ru', 'Otm Kiriş Körsatkiç %'),
			'Показатель поступления в ООТГ %',
		)
		self.assertEqual(
			self.render_ui('en', 'Zamonaviy öquv xonalari'),
			'Modern classrooms',
		)
		self.assertEqual(
			self.render_ui(
				'en',
				'Mirzo Uluğbek nomidagi Samarqand davlat texnika universiteti akademik litseyi.',
			),
			'Mirzo Ulugbek Samarkand State Technical University Academic Lyceum.',
		)


class SiteLanguageTests(TestCase):
	def test_home_page_only_lists_featured_news(self):
		News.objects.create(
			title='Featured news',
			slug='featured-news',
			image='news/featured.jpg',
			summary='Featured summary',
			content='Featured content',
			is_featured=True,
		)
		News.objects.create(
			title='Regular news',
			slug='regular-news',
			image='news/regular.jpg',
			summary='Regular summary',
			content='Regular content',
			is_featured=False,
		)

		response = self.client.get('/')

		self.assertContains(response, 'Featured news')
		self.assertNotContains(response, 'Regular news')

	def test_main_pages_render_in_all_supported_languages(self):
		paths = [
			'/', '/yangiliklar/', '/rahbariyat/', '/kafedralar/',
			'/davlat-ramzlari/', '/fan-olimpiadalari/',
			'/qabul-2026-2027/', '/litsey-tarixi-va-nizomi/', '/boglanish/',
		]
		for language_code in ('uz', 'ru', 'en'):
			self.client.cookies[settings.LANGUAGE_COOKIE_NAME] = language_code
			for path in paths:
				with self.subTest(language=language_code, path=path):
					self.assertEqual(self.client.get(path).status_code, 200)

	def test_leadership_uses_technical_university_name(self):
		expected_names = {
			'uz': "Mirzo Ulug'bek nomidagi Samarqand Davlat Texnika Universiteti Akademik Litseyi",
			'ru': 'Академического лицея Самаркандского государственного технического университета имени Мирзо Улугбека',
			'en': 'Mirzo Ulugbek Samarkand State Technical University Academic Lyceum',
		}
		for language_code, expected_name in expected_names.items():
			with self.subTest(language=language_code):
				self.client.cookies[settings.LANGUAGE_COOKIE_NAME] = language_code
				response = self.client.get('/rahbariyat/')
				if language_code == 'uz':
					self.assertContains(response, 'Texnika Universiteti Akademik Litseyi')
					self.assertNotContains(response, 'Arxitektura-Qurilish')
				else:
					self.assertContains(response, expected_name)

	def test_language_switch_translates_navigation(self):
		response = self.client.post(reverse('set_language'), {'language': 'ru', 'next': '/'})
		self.assertEqual(response.status_code, 302)
		self.assertContains(self.client.get('/'), 'Главная')

	def test_russian_charter_and_admission_render_full_sections(self):
		self.client.cookies[settings.LANGUAGE_COOKIE_NAME] = 'ru'
		charter = self.client.get('/litsey-tarixi-va-nizomi/')
		admission = self.client.get('/qabul-2026-2027/')
		self.assertContains(charter, 'Общие положения')
		self.assertContains(charter, 'Руководство академическим лицеем')
		self.assertContains(admission, 'Приём')
