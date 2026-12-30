from django.shortcuts import render,redirect
from django.views.decorators.http import require_POST
def main_index(req): return render(req,'home.html')
def main_about(req): return render(req,'about.html')
def main_contact(req): return render(req,'support.html')
def safety(req): return render(req,'safety.html')
@require_POST
def logout_view(req): req.session.flush(); return redirect('main_index')
