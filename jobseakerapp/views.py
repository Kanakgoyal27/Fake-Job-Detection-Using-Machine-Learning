from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import make_password, check_password
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from functools import wraps
from .models import User, URL, Survey, Feedback
import re
from .models import Screening, SavedRole
from django.http import HttpResponse
from django.views.decorators.http import require_POST
import csv

def approved_user(fn):
    @wraps(fn)
    def wrapped(req,*a,**kw):
        if not User.objects.filter(pk=req.session.get('user_id'),user_otp_status='Accepted').exists(): return redirect('jobseaker_login')
        return fn(req,*a,**kw)
    return wrapped

def jobseaker_login(req):
    if req.method=='POST':
        u=User.objects.filter(user_email=req.POST.get('email','').strip().lower(),user_otp_status='Accepted').first()
        if u and check_password(req.POST.get('password',''),u.user_password):
            req.session.flush(); req.session['user_id']=u.pk; return redirect('jobseaker_index')
        messages.error(req,'Invalid credentials or approval pending.')
    return render(req,'login.html',{'heading':'Job seeker login'})

def jobseaker_register(req):
    if req.method=='POST':
        email=req.POST.get('email','').strip().lower(); name=req.POST.get('username','').strip(); password=req.POST.get('password','')
        try:
            validate_email(email); validate_password(password)
            if not name or len(name)>100 or len(email)>100 or User.objects.filter(user_email=email).exists(): raise ValidationError('Check name and email.')
        except ValidationError as e: messages.error(req,' '.join(e.messages))
        else:
            User.objects.create(user_username=name,user_email=email,user_password=make_password(password),user_otp_status='otp verified'); messages.success(req,'Account created. Ask an administrator to approve it.'); return redirect('jobseaker_login')
    return render(req,'register.html')

def otp_verification(req): return redirect('jobseaker_login')

@approved_user
def jobseaker_index(req): return render(req,'dashboard.html',{'heading':'Your safety workspace','count':URL.objects.filter(user_url_id=req.session['user_id']).count(), 'history':Screening.objects.filter(owner_id=req.session['user_id']).order_by('-created')[:20]})

RULES=[(r'\b(registration fee|security deposit|processing fee|pay upfront|training fee)\b','Upfront payment request',40),(r'\b(guaranteed job|no interview|instant hiring)\b','Unusual hiring promise',25),(r'\b(otp|bank password|credit card details)\b','Sensitive information request',35),(r'\b(urgent|act now|limited time)\b','Pressure language',15)]
def screen(text):
    flags=[(label,weight) for pattern,label,weight in RULES if re.search(pattern,text,re.I)]; return min(100,sum(w for _,w in flags)),[label for label,_ in flags]

@approved_user
def jobseaker_analyze_job_post(req):
    if req.method=='POST':
        text=req.POST.get('description','').strip()
        if not 20<=len(text)<=12000: messages.error(req,'Enter 20–12,000 characters of job advertisement text.')
        else:
            score,flags=screen(text); Screening.objects.create(owner_id=req.session['user_id'],score=score,flags=flags); req.session['screen_result']={'score':score,'flags':flags}; URL.objects.create(user_url_id=req.session['user_id'],url='Text screening'); return redirect('jobseaker_job_details_page')
    return render(req,'screen.html')

@approved_user
def jobseaker_job_details_page(req):
    result=req.session.get('screen_result')
    return render(req,'result.html',result) if result is not None else redirect('jobseaker_analyze_job_post')

@approved_user
def jobseaker_survey(req):
    if req.method=='POST':
        answers={f'option{i}':req.POST.get(f'radio{i}','')[:50] for i in range(1,13)}
        if not all(answers.values()): messages.error(req,'Complete all questions.')
        else: Survey.objects.create(user_id_id=req.session['user_id'],**answers); messages.success(req,'Survey saved.'); return redirect('jobseaker_analysis_report')
    return render(req,'survey.html',{'questions':['Industry','Employment type','Encountered suspicious ads?','Experience level','Education','Role sought','Where do you search?','Expected salary range','Asked to pay?','Information requested','Reported suspicious ads?','Preferred platform']})

@approved_user
def jobseaker_analysis_report(req): return render(req,'report.html',{'heading':'Your activity','history':Screening.objects.filter(owner_id=req.session['user_id']).order_by('-created')[:100],'personal':True,'rows':[('Screenings',URL.objects.filter(user_url_id=req.session['user_id']).count()),('Surveys',Survey.objects.filter(user_id_id=req.session['user_id']).count()),('Feedback',Feedback.objects.filter(feedback_user_id=req.session['user_id']).count())]})

@approved_user
def jobseaker_feedback(req):
    if req.method=='POST':
        desc=req.POST.get('feedback','').strip(); rating=req.POST.get('rating','')
        if not desc or len(desc)>2000 or rating not in ['1','2','3','4','5']: messages.error(req,'Enter feedback and a rating from 1 to 5.')
        else: Feedback.objects.create(feed_desc=desc,feed_rating=rating,feedback_sentiment='Not analyzed',feedback_user_id=req.session['user_id']); messages.success(req,'Feedback saved.'); return redirect('jobseaker_index')
    return render(req,'feedback.html')

ROLES={'Data Analyst':'Technology','Python Developer':'Technology','Machine Learning Intern':'Technology','Graphic Designer':'Creative','Content Writer':'Creative','Sales Associate':'Business','Business Analyst':'Business'}
@approved_user
def opportunities(req):
    uid=req.session['user_id']; q=req.GET.get('q','').lower(); category=req.GET.get('category','')
    roles=[(r,c) for r,c in ROLES.items() if q in r.lower() and (not category or category==c)]
    return render(req,'opportunities.html',{'roles':roles,'saved':list(SavedRole.objects.filter(owner_id=uid).values_list('role',flat=True)),'q':q,'category':category})

@approved_user
@require_POST
def save_role(req):
    role=req.POST.get('role',''); uid=req.session['user_id']
    if role in ROLES:
        obj,created=SavedRole.objects.get_or_create(owner_id=uid,role=role)
        if not created: obj.delete()
    return redirect('opportunities')

@approved_user
def profile(req):
    user=User.objects.get(pk=req.session['user_id'])
    if req.method=='POST':
        name=req.POST.get('name','').strip()
        if 1<=len(name)<=100:
            user.user_username=name; user.save(update_fields=['user_username']); messages.success(req,'Profile updated.')
        else: messages.error(req,'Enter a valid name.')
    return render(req,'profile.html',{'profile':user})

@approved_user
def download_report(req):
    response=HttpResponse(content_type='text/csv'); response['Content-Disposition']='attachment; filename="reveal-screenings.csv"'
    writer=csv.writer(response); writer.writerow(['Date','Warning score','Signals'])
    for item in Screening.objects.filter(owner_id=req.session['user_id']).order_by('-created'):
        writer.writerow([item.created.isoformat(),item.score,'; '.join(item.flags)])
    return response
