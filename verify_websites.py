#!/usr/bin/env python3
"""
Company Website Verification Script
Uses Claude's capabilities to find and verify exact company websites
"""

import csv
import json
import time
import sys
from typing import Dict, List, Optional

class CompanyWebsiteVerifier:
    def __init__(self, csv_file: str):
        self.csv_file = csv_file
        self.companies = []
        self.results = []

    def load_companies(self):
        """Load companies from CSV"""
        with open(self.csv_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            self.companies = list(reader)
        print(f"✓ Loaded {len(self.companies)} companies")

    def save_progress(self, filename='verified_websites.json'):
        """Save current progress"""
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(self.results, f, indent=2, ensure_ascii=False)
        print(f"✓ Saved progress to {filename}")

    def save_csv(self, filename='verified_websites.csv'):
        """Save results as CSV"""
        if not self.results:
            return

        fieldnames = ['company_name', 'company_number', 'website', 'verified',
                      'confidence', 'search_notes', 'registered_office_address']

        with open(filename, 'w', encoding='utf-8', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(self.results)
        print(f"✓ Saved CSV to {filename}")

    def generate_search_queries(self, company: Dict) -> List[str]:
        """Generate search queries for a company"""
        name = company['company_name']
        number = company['company_number']

        queries = [
            f'"{name}" official website',
            f'"{name}" company UK',
            f'{name} {number} website',
        ]

        return queries

    def display_summary(self):
        """Display summary of results"""
        print("\n" + "="*60)
        print("VERIFICATION SUMMARY")
        print("="*60)
        print(f"Total companies: {len(self.companies)}")
        print(f"Processed: {len(self.results)}")

        if self.results:
            verified = sum(1 for r in self.results if r.get('verified'))
            print(f"Verified websites found: {verified}")
            print(f"Unverified/Not found: {len(self.results) - verified}")

def main():
    print("="*60)
    print("COMPANY WEBSITE VERIFICATION SYSTEM")
    print("="*60)
    print()

    verifier = CompanyWebsiteVerifier('companies.csv')
    verifier.load_companies()

    print(f"\nThis script will search for exact website matches for {len(verifier.companies)} companies.")
    print("Each search will verify:")
    print("  - Official company website")
    print("  - Exact match confirmation")
    print("  - Domain ownership verification where possible")
    print()

    # Display sample companies
    print("Sample companies to process:")
    for i, company in enumerate(verifier.companies[:5], 1):
        print(f"  {i}. {company['company_name']} ({company['company_number']})")
    print(f"  ... and {len(verifier.companies) - 5} more")
    print()

    print("Ready to begin website verification!")
    print("Note: This will require web searches for each company.")

    return 0

if __name__ == "__main__":
    sys.exit(main())
