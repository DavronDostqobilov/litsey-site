from django.template import Context, Template
from django.conf import settings
from django.test import RequestFactory, SimpleTestCase, TestCase
from django.urls import reverse

from .models import Banner
from .middleware import to_new_uzbek_alphabet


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

	def test_new_uzbek_alphabet_replacements(self):
		self.assertEqual(
			to_new_uzbek_alphabet("O'zbekiston, G'ani, Shahar, Choy, so'nggi"),
			"Özbekiston, Ğani, Şahar, Çoy, sönggi",
		)


class SiteLanguageTests(TestCase):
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
