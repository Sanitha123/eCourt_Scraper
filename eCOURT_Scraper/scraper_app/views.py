from django.shortcuts import render
from django.http import JsonResponse
import json
from datetime import datetime

# Import your scraper
import sys
import os

# Add parent directory to path to import scraper
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scraper import ECourtsScraper


def home(request):
    """Home page with search form"""
    return render(request, 'scraper_app/home.html')


# def search_case(request):
#     """Handle case search requests"""
#     if request.method == 'POST':
#         search_type = request.POST.get('search_type')
#
#         scraper = ECourtsScraper()
#
#         if search_type == 'cnr':
#             cnr_number = request.POST.get('cnr_number')
#             case_data = scraper.search_case(cnr_number=cnr_number)
#
#         elif search_type == 'details':
#             case_type = request.POST.get('case_type')
#             case_number = request.POST.get('case_number')
#             case_year = request.POST.get('case_year')
#             case_data = scraper.search_case(
#                 case_type=case_type,
#                 case_number=case_number,
#                 case_year=case_year
#             )
#         else:
#             case_data = None
#
#         return render(request, 'scraper_app/results.html', {'case_data': case_data})
#
#     return render(request, 'scraper_app/home.html')


# def download_causelist(request):
#     """Download and display cause list"""
#     scraper = ECourtsScraper()
#     causelist = scraper.download_causelist()
#
#     return render(request, 'causelist.html', {'causelist': causelist})


def api_search(request):
    """API endpoint for JSON responses"""
    if request.method == 'GET':
        cnr = request.GET.get('cnr')
        case_type = request.GET.get('type')
        case_number = request.GET.get('number')
        case_year = request.GET.get('year')

        scraper = ECourtsScraper()

        if cnr:
            case_data = scraper.search_case(cnr_number=cnr)
        elif case_type and case_number and case_year:
            case_data = scraper.search_case(
                case_type=case_type,
                case_number=case_number,
                case_year=case_year
            )
        else:
            return JsonResponse({'error': 'Invalid parameters'}, status=400)

        return JsonResponse(case_data if case_data else {'error': 'Case not found'})

    return JsonResponse({'error': 'Method not allowed'}, status=405)


def download_causelist(request):
    if request.method == 'POST':
        court_complex = request.POST.get('court_complex')
        selected_date = request.POST.get('date')

        # TODO: Add your scraping logic here to fetch causelist data
        # For now, using dummy data
        causelist = [
            {
                'case_number': 'CRL.M.C. 1234/2024',
                'case_type': 'Criminal',
                'petitioner': 'State vs',
                'respondent': 'John Doe',
                'court_room': 'Court Room 5',
                'judge_name': 'Hon\'ble Justice XYZ',
                'hearing_time': '10:30 AM',
                'purpose': 'Arguments'
            },
            # Add more dummy cases or fetch from eCourts website
        ]

        context = {
            'causelist': causelist,
            'selected_date': selected_date,
            'court_complex': court_complex,
            'court_name': f'Court Complex {court_complex}'
        }

        return render(request, 'scraper_app/causelist.html', context)

    # GET request - show empty form
    return render(request, 'scraper_app/causelist.html')


def search_case(request):
    if request.method == 'POST':
        search_type = request.POST.get('search_type')

        # Collect search parameters
        search_params = {
            'search_type': search_type,
        }

        # Handle different search types
        if search_type == 'case_number':
            search_params['case_type'] = request.POST.get('case_type')
            search_params['case_number'] = request.POST.get('case_number')
            search_params['year'] = request.POST.get('year')

        elif search_type == 'party_name':
            search_params['party_name'] = request.POST.get('party_name')
            search_params['year'] = request.POST.get('year')

        elif search_type == 'filing_number':
            search_params['filing_number'] = request.POST.get('filing_number')
            search_params['year'] = request.POST.get('year')

        elif search_type == 'advocate':
            search_params['advocate_name'] = request.POST.get('advocate_name')

        # TODO: Add your actual scraping logic here
        # For now, using dummy data for testing
        results = [
            {
                'case_number': 'CRL.M.C. 1234/2024',
                'case_type': 'Criminal Miscellaneous',
                'filing_date': '15/01/2024',
                'registration_date': '20/01/2024',
                'status': 'Active',
                'court_name': 'District Court, Delhi',
                'petitioner': 'State',
                'respondent': 'John Doe',
                'petitioner_advocate': 'Public Prosecutor',
                'respondent_advocate': 'Adv. Jane Smith',
                'judge_name': 'Hon\'ble Justice ABC',
                'court_number': 'Court Room 5',
                'next_hearing_date': '25/10/2025',
                'hearings': [
                    {'date': '20/09/2025', 'purpose': 'Arguments', 'judge': 'Justice ABC'},
                    {'date': '15/08/2025', 'purpose': 'Filing of documents', 'judge': 'Justice ABC'},
                ]
            },
            {
                'case_number': 'CS 5678/2024',
                'case_type': 'Civil Suit',
                'filing_date': '10/02/2024',
                'registration_date': '15/02/2024',
                'status': 'Disposed',
                'court_name': 'District Court, Delhi',
                'petitioner': 'ABC Pvt Ltd',
                'respondent': 'XYZ Corporation',
                'judge_name': 'Hon\'ble Justice XYZ',
                'court_number': 'Court Room 3',
                'disposal_date': '10/10/2025',
            }
        ]

        context = {
            'results': results,
            'search_params': search_params,
            'error': None  # Set this if there's an error during scraping
        }

        return render(request, 'scraper_app/results.html', context)

    # If GET request, redirect to home
    return redirect('home')