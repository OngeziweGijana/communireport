from django.test import TestCase
from django.urls import reverse

from .models import Report


class CommuniReportFlowTests(TestCase):
    def test_home_renders(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)

    def test_report_form_get(self):
        response = self.client.get(reverse('report_issue'))
        self.assertEqual(response.status_code, 200)

    def test_report_post_invalid_shows_errors(self):
        response = self.client.post(
            reverse('report_issue'),
            {
                'category': '',
                'location': 'ab',
                'description': 'short',
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context['form'].errors)
        self.assertEqual(Report.objects.count(), 0)

    def test_report_post_valid_redirects_and_creates(self):
        response = self.client.post(
            reverse('report_issue'),
            {
                'category': 'water',
                'location': '12 Main Street, Kimberley',
                'description': 'A visible water leak at the curb for several days.',
            },
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Report.objects.count(), 1)
        report = Report.objects.get()
        self.assertTrue(report.reference_number.startswith('CR-2026-'))
        self.assertRedirects(
            response,
            reverse('success', kwargs={'reference': report.reference_number}),
            fetch_redirect_response=False,
        )

    def test_success_page_renders(self):
        report = Report.objects.create(
            category='roads',
            description='Large pothole near the taxi rank.',
            location='Corner of Bultfontein and Quinn Street',
        )
        response = self.client.get(
            reverse('success', kwargs={'reference': report.reference_number})
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, report.reference_number)

    def test_success_unknown_reference_404(self):
        response = self.client.get(
            reverse('success', kwargs={'reference': 'CR-2026-FFFFFFFF'})
        )
        self.assertEqual(response.status_code, 404)

    def test_tracker_lists_reports(self):
        Report.objects.create(
            category='waste',
            description='Illegal dumping of building rubble.',
            location='Open plot behind the school',
        )
        response = self.client.get(reverse('my_reports'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Community reports')
