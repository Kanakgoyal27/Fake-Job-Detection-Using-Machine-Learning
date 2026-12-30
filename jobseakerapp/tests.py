from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse
from .models import User,Feedback,Survey
class Workflow(TestCase):
    def test_workflow(self):
        c=self.client
        for name in ['main_index','main_about','main_contact','admin_login','jobseaker_login','jobseaker_register']:
            self.assertEqual(c.get(reverse(name)).status_code,200,name)
        self.assertEqual(c.get(reverse('jobseaker_index')).status_code,302)
        self.assertEqual(c.post(reverse('jobseaker_register'),{'username':'Example','email':'example@example.com','password':'Long!Sample-Password-784'}).status_code,302)
        u=User.objects.get(); self.assertNotEqual(u.user_password,'Long!Sample-Password-784')
        get_user_model().objects.create_superuser('staff','staff@example.com','Long!Admin-Password-784')
        self.assertEqual(c.post(reverse('admin_login'),{'username':'staff','password':'Long!Admin-Password-784'}).status_code,302)
        for name in ['admin_index','admin_all_users','admin_user_profile','admin_analysis_report','admin_feedback','admin_feedback_analysis']:
            self.assertEqual(c.get(reverse(name)).status_code,200,name)
        self.assertEqual(c.get(reverse('change_status_users',args=[u.pk])).status_code,405)
        c.post(reverse('change_status_users',args=[u.pk])); u.refresh_from_db(); self.assertEqual(u.user_otp_status,'Accepted')
        c.post(reverse('logout')); c.post(reverse('jobseaker_login'),{'email':u.user_email,'password':'Long!Sample-Password-784'})
        for name in ['jobseaker_index','jobseaker_analyze_job_post','jobseaker_survey','jobseaker_analysis_report','jobseaker_feedback']:
            self.assertEqual(c.get(reverse(name)).status_code,200,name)
        c.post(reverse('jobseaker_analyze_job_post'),{'description':'Pay upfront registration fee for this job. No interview.'}); self.assertContains(c.get(reverse('jobseaker_job_details_page')),'65 / 100')
        c.post(reverse('jobseaker_survey'),{f'radio{i}':'Example' for i in range(1,13)}); self.assertEqual(Survey.objects.count(),1)
        c.post(reverse('jobseaker_feedback'),{'rating':'5','feedback':'Helpful'}); self.assertEqual(Feedback.objects.count(),1)
        self.assertEqual(c.get(reverse('admin_index')).status_code,302)

    def test_new_features(self):
        from .models import Screening, SavedRole
        u=User.objects.create(user_username='Example',user_email='test@example.com',user_otp_status='Accepted')
        other=User.objects.create(user_username='Other',user_email='other@example.com',user_otp_status='Accepted')
        c=self.client
        self.assertEqual(c.get(reverse('download_report')).status_code,302)
        session=c.session; session['user_id']=u.pk; session.save()
        c.post(reverse('jobseaker_analyze_job_post'),{'description':'Pay upfront registration fee for this job.'})
        Screening.objects.create(owner=other,score=99,flags=['Private'])
        self.assertContains(c.get(reverse('jobseaker_index')),'40/100')
        self.assertContains(c.get(reverse('download_report')),'Upfront payment request')
        self.assertNotContains(c.get(reverse('download_report')),'Private')
        self.assertContains(c.get(reverse('opportunities'),{'q':'Python'}),'Python Developer')
        self.assertNotContains(c.get(reverse('opportunities'),{'q':'Python'}),'Graphic Designer')
        self.assertEqual(c.get(reverse('save_role')).status_code,405)
        c.post(reverse('save_role'),{'role':'Python Developer'}); self.assertEqual(SavedRole.objects.count(),1)
        c.post(reverse('save_role'),{'role':'Python Developer'}); self.assertEqual(SavedRole.objects.count(),0)
        self.assertContains(c.get(reverse('profile')),'test@example.com')
        c.post(reverse('profile'),{'name':'Updated'}); u.refresh_from_db(); self.assertEqual(u.user_username,'Updated')
