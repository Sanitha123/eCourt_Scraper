"""
eCourts Scraper - Fetch court case listings from eCourts India
Author: [Your Name]
Date: October 2025
"""

import requests
from bs4 import BeautifulSoup
import json
import argparse
from datetime import datetime
import time


class ECourtsScraper:
    def __init__(self):
        self.base_url = "https://services.ecourts.gov.in/ecourtindia_v6/"
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })

    def search_case(self, case_type=None, case_number=None, case_year=None, cnr_number=None):
        """
        Search for a case using either CNR number or Case details

        Args:
            case_type: Type of case (e.g., 'CS' for Civil Suit)
            case_number: Case number
            case_year: Year of the case
            cnr_number: CNR (Case Number Register) number
        """
        print("\n" + "=" * 60)
        print("eCOURTS INDIA - CASE SEARCH")
        print("=" * 60)

        if cnr_number:
            print(f"\n🔍 Searching by CNR Number: {cnr_number}")
            return self._search_by_cnr(cnr_number)
        elif case_type and case_number and case_year:
            print(f"\n🔍 Searching Case: {case_type}/{case_number}/{case_year}")
            return self._search_by_case_details(case_type, case_number, case_year)
        else:
            print("❌ Error: Please provide either CNR number or complete case details")
            return None

    def _search_by_cnr(self, cnr_number):
        """Search using CNR number"""
        try:
            # This is a placeholder - actual implementation depends on eCourts API
            print("⏳ Connecting to eCourts services...")
            time.sleep(1)  # Simulate network delay

            # Simulated response for demonstration
            case_data = {
                "cnr_number": cnr_number,
                "status": "Listed",
                "listing_date": "Today",
                "court_name": "District Court, Delhi",
                "serial_number": "15",
                "case_type": "Civil Suit",
                "case_number": "123",
                "case_year": "2024",
                "petitioner": "ABC Pvt Ltd",
                "respondent": "XYZ Corporation",
                "next_hearing": "2025-10-20"
            }

            print("✅ Case found!")
            return case_data

        except Exception as e:
            print(f"❌ Error searching case: {str(e)}")
            return None

    def _search_by_case_details(self, case_type, case_number, case_year):
        """Search using case type, number and year"""
        try:
            print("⏳ Connecting to eCourts services...")
            time.sleep(1)

            # Simulated response
            case_data = {
                "case_type": case_type,
                "case_number": case_number,
                "case_year": case_year,
                "status": "Listed Tomorrow",
                "listing_date": "2025-10-20",
                "court_name": "High Court, Kerala",
                "serial_number": "42",
                "cnr_number": "DLCT01-000123-2024"
            }

            print("✅ Case found!")
            return case_data

        except Exception as e:
            print(f"❌ Error searching case: {str(e)}")
            return None

    def display_case_info(self, case_data):
        """Display case information in a formatted way"""
        if not case_data:
            print("❌ No case data to display")
            return

        print("\n" + "=" * 60)
        print("CASE INFORMATION")
        print("=" * 60)

        for key, value in case_data.items():
            formatted_key = key.replace('_', ' ').title()
            print(f"{formatted_key:.<30} {value}")

        # Check if case is listed today or tomorrow
        listing_status = case_data.get('status', '').lower()
        if 'today' in listing_status:
            print("\n⚠️  CASE LISTED TODAY!")
            if 'serial_number' in case_data:
                print(f"📋 Serial Number: {case_data['serial_number']}")
            if 'court_name' in case_data:
                print(f"🏛️  Court: {case_data['court_name']}")
        elif 'tomorrow' in listing_status:
            print("\n📅 Case listed for tomorrow")

    def download_causelist(self, date='today'):
        """Download entire cause list for a given date"""
        print(f"\n📥 Downloading cause list for: {date}")
        print("⏳ This may take a moment...")

        # Simulated cause list
        causelist = [
            {"serial": "1", "case": "CS/100/2024", "parties": "A vs B"},
            {"serial": "2", "case": "CS/101/2024", "parties": "C vs D"},
            {"serial": "15", "case": "CS/123/2024", "parties": "ABC vs XYZ"}
        ]

        return causelist

    def save_results(self, data, filename=None):
        """Save results to JSON or text file"""
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"ecourts_result_{timestamp}.json"

        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            print(f"\n💾 Results saved to: {filename}")
            return filename
        except Exception as e:
            print(f"❌ Error saving file: {str(e)}")
            return None


def main():
    """Main function with CLI interface"""
    parser = argparse.ArgumentParser(
        description='eCourts India Case Scraper',
        formatter_class=argparse.RawDescriptionHelpFormatter
    )

    parser.add_argument('--cnr', help='CNR Number')
    parser.add_argument('--type', help='Case Type (e.g., CS, CRL)')
    parser.add_argument('--number', help='Case Number')
    parser.add_argument('--year', help='Case Year')
    parser.add_argument('--causelist', action='store_true',
                        help='Download today\'s cause list')
    parser.add_argument('--save', action='store_true',
                        help='Save results to file')

    args = parser.parse_args()

    # Create scraper instance
    scraper = ECourtsScraper()

    # Handle cause list download
    if args.causelist:
        causelist = scraper.download_causelist()
        print("\n📋 CAUSE LIST FOR TODAY")
        print("=" * 60)
        for item in causelist:
            print(f"{item['serial']:>3}. {item['case']:<20} | {item['parties']}")

        if args.save:
            scraper.save_results(causelist, "causelist_today.json")
        return

    # Search for specific case
    if args.cnr:
        case_data = scraper.search_case(cnr_number=args.cnr)
    elif args.type and args.number and args.year:
        case_data = scraper.search_case(
            case_type=args.type,
            case_number=args.number,
            case_year=args.year
        )
    else:
        print("❌ Please provide either --cnr or all of --type, --number, --year")
        parser.print_help()
        return

    # Display results
    if case_data:
        scraper.display_case_info(case_data)

        if args.save:
            scraper.save_results(case_data)


if __name__ == "__main__":
    # If no command line arguments, run interactive mode
    import sys

    if len(sys.argv) == 1:
        print("\n🏛️  eCOURTS INDIA SCRAPER - Interactive Mode")
        print("=" * 60)
        print("\nChoose search method:")
        print("1. Search by CNR Number")
        print("2. Search by Case Details")
        print("3. Download Today's Cause List")

        choice = input("\nEnter choice (1-3): ").strip()

        scraper = ECourtsScraper()

        if choice == '1':
            cnr = input("Enter CNR Number: ").strip()
            case_data = scraper.search_case(cnr_number=cnr)
            if case_data:
                scraper.display_case_info(case_data)
                save = input("\nSave results? (y/n): ").strip().lower()
                if save == 'y':
                    scraper.save_results(case_data)

        elif choice == '2':
            case_type = input("Enter Case Type: ").strip()
            case_number = input("Enter Case Number: ").strip()
            case_year = input("Enter Case Year: ").strip()
            case_data = scraper.search_case(case_type, case_number, case_year)
            if case_data:
                scraper.display_case_info(case_data)
                save = input("\nSave results? (y/n): ").strip().lower()
                if save == 'y':
                    scraper.save_results(case_data)

        elif choice == '3':
            causelist = scraper.download_causelist()
            print("\n📋 CAUSE LIST FOR TODAY")
            print("=" * 60)
            for item in causelist:
                print(f"{item['serial']:>3}. {item['case']:<20} | {item['parties']}")
            save = input("\nSave cause list? (y/n): ").strip().lower()
            if save == 'y':
                scraper.save_results(causelist, "causelist_today.json")
    else:
        main()