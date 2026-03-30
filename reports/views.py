from django.shortcuts import get_object_or_404, redirect, render

from .forms import ReportForm
from .models import Report


def home(request):
    return render(request, 'reports/home.html')


def report_issue(request):
    if request.method == 'POST':
        form = ReportForm(request.POST)
        if form.is_valid():
            report = form.save()
            return redirect('success', reference=report.reference_number)
    else:
        form = ReportForm()
    return render(request, 'reports/report_issue.html', {'form': form})


def success(request, reference):
    report = get_object_or_404(Report, reference_number=reference)
    return render(request, 'reports/success.html', {'report': report})
