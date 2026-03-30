from django.shortcuts import render
from reports.models import Report

def my_reports(request):
    reports = Report.objects.all()
    return render(request, 'tracker/my_reports.html', {'reports': reports})
