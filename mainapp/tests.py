from django.test import TestCase

# Create your tests here.

from django.test import TestCase
from django.urls import reverse
class InformationPagesTest(TestCase):
    def test_information_pages(self):
        for name, marker in [('main_about','Kanak Goyal'),('main_contact','Help'),('safety','safety-progress')]:
            response=self.client.get(reverse(name))
            self.assertEqual(response.status_code,200)
            self.assertContains(response,marker, status_code=200) if name!='main_contact' else self.assertContains(response,'How can we help?')
