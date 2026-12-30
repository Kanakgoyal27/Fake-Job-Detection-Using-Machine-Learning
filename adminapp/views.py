from django.contrib.auth import authenticate,login
from django.contrib.admin.views.decorators import staff_member_required
from django.views.decorators.http import require_POST
from django.shortcuts import render,redirect,get_object_or_404
from django.contrib import messages
from jobseakerapp.models import User,URL,Survey,Feedback
from django.db.models import Count
staff=staff_member_required(login_url='admin_login')
def admin_login(req):
    if req.method=='POST':
        u=authenticate(req,username=req.POST.get('username'),password=req.POST.get('password'))
        if u and u.is_staff: req.session.flush(); login(req,u); return redirect('admin_index')
        messages.error(req,'Invalid administrator credentials.')
    return render(req,'login.html',{'heading':'Administrator login','staff_login':True})
@staff
def admin_index(req): return render(req,'report.html',{'heading':'Administration overview','rows':[('Accounts',User.objects.count()),('Pending approval',User.objects.filter(user_otp_status='otp verified').count()),('Screenings',URL.objects.count()),('Feedback',Feedback.objects.count())]})
@staff
def admin_all_users(req): return render(req,'users.html',{'users':User.objects.order_by('-pk')})
admin_user_profile=admin_all_users
@staff
def admin_user_profile_view(req,user_id): return render(req,'users.html',{'users':[get_object_or_404(User,pk=user_id)]})
@staff
@require_POST
def change_status_users(req,user_id):
    u=get_object_or_404(User,pk=user_id); u.user_otp_status='Restricted' if u.user_otp_status=='Accepted' else 'Accepted'; u.save(update_fields=['user_otp_status']); return redirect('admin_all_users')
@staff
@require_POST
def remove_users(req,user_id):
    get_object_or_404(User,pk=user_id).delete(); return redirect('admin_all_users')
@staff
def admin_analysis_report(req): return render(req,'report.html',{'heading':'Survey overview','rows':[('Responses',Survey.objects.count()),('Screenings',URL.objects.count())]})
@staff
def admin_feedback(req): return render(req,'adminfeedback.html',{'entries':Feedback.objects.order_by('-pk')})
@staff
def admin_feedback_analysis(req): return render(req,'report.html',{'heading':'Feedback ratings','rows':[(x['feed_rating']+' stars',x['total']) for x in Feedback.objects.values('feed_rating').annotate(total=Count('pk')).order_by('feed_rating')]})
