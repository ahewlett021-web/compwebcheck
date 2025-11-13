#!/usr/bin/env python3
"""
Automated Company Website Finder
Systematically checks companies and identifies those WITHOUT websites
"""

import csv
import json
import os
import sys
from typing import Dict, List, Optional, Tuple


class CompanyWebsiteFinder:
    def __init__(self):
        self.all_companies = []
        self.companies_with_websites = []
        self.companies_without_websites = []
        self.pending_companies = []

    def load_data(self):
        """Load all existing data"""
        # Load all companies
        if os.path.exists('all_companies.csv'):
            with open('all_companies.csv', 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                self.all_companies = list(reader)

        # Load companies with websites
        if os.path.exists('companies_with_websites.csv'):
            with open('companies_with_websites.csv', 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                self.companies_with_websites = list(reader)

        # Load companies without websites
        if os.path.exists('companies_without_websites.csv'):
            with open('companies_without_websites.csv', 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                self.companies_without_websites = list(reader)

        print(f"✓ Loaded {len(self.all_companies)} total companies")
        print(f"✓ {len(self.companies_with_websites)} companies WITH websites")
        print(f"✓ {len(self.companies_without_websites)} companies WITHOUT websites")

    def find_pending_companies(self):
        """Find companies that haven't been checked yet"""
        checked_numbers = set()

        for company in self.companies_with_websites:
            checked_numbers.add(company['company_number'])

        for company in self.companies_without_websites:
            checked_numbers.add(company['company_number'])

        self.pending_companies = [
            c for c in self.all_companies
            if c['company_number'] not in checked_numbers
        ]

        print(f"✓ {len(self.pending_companies)} companies pending verification")

    def generate_search_query(self, company: Dict) -> str:
        """Generate optimized search query for a company"""
        name = company['company_name']
        number = company['company_number']
        address = company.get('registered_office_address', '')

        # Extract location from address
        location = ''
        if address:
            parts = address.split()
            # Try to find city/town name
            for part in reversed(parts):
                if len(part) > 3 and not part.isdigit():
                    location = part.strip(',').strip()
                    break

        # Create search query
        query = f'"{name}" {number} official website'
        if location:
            query += f' {location}'

        return query

    def add_website_found(self, company_number: str, website: str,
                         confidence: str = 'medium', notes: str = ''):
        """Add a company with a website"""
        company = next((c for c in self.all_companies
                       if c['company_number'] == company_number), None)

        if not company:
            print(f"✗ Company {company_number} not found")
            return False

        result = {
            'company_name': company['company_name'],
            'company_number': company_number,
            'website': website,
            'verified': 'yes',
            'confidence': confidence
        }

        self.companies_with_websites.append(result)
        print(f"✓ Added WITH website: {company['company_name']} -> {website}")
        return True

    def add_no_website(self, company_number: str, notes: str = ''):
        """Add a company WITHOUT a website"""
        company = next((c for c in self.all_companies
                       if c['company_number'] == company_number), None)

        if not company:
            print(f"✗ Company {company_number} not found")
            return False

        result = {
            'company_name': company['company_name'],
            'company_number': company_number,
            'website_status': 'NO WEBSITE',
            'notes': notes if notes else 'Only directory listings - no official company website',
            'registered_address': company.get('registered_office_address', '')
        }

        self.companies_without_websites.append(result)
        print(f"✓ Added WITHOUT website: {company['company_name']}")
        return True

    def save_results(self):
        """Save results to CSV files"""
        # Save companies WITH websites
        if self.companies_with_websites:
            with open('companies_with_websites.csv', 'w', encoding='utf-8', newline='') as f:
                fieldnames = ['company_name', 'company_number', 'website', 'verified', 'confidence']
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(self.companies_with_websites)
            print(f"✓ Saved {len(self.companies_with_websites)} companies WITH websites")

        # Save companies WITHOUT websites
        if self.companies_without_websites:
            with open('companies_without_websites.csv', 'w', encoding='utf-8', newline='') as f:
                fieldnames = ['company_name', 'company_number', 'website_status', 'notes', 'registered_address']
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(self.companies_without_websites)
            print(f"✓ Saved {len(self.companies_without_websites)} companies WITHOUT websites")

    def generate_search_batch(self, batch_size: int = 10, start_idx: int = 0):
        """Generate search queries for a batch of companies"""
        end_idx = min(start_idx + batch_size, len(self.pending_companies))
        batch = self.pending_companies[start_idx:end_idx]

        print(f"\n{'='*70}")
        print(f"BATCH {start_idx // batch_size + 1}: Companies {start_idx + 1} to {end_idx}")
        print(f"{'='*70}\n")

        queries = []
        for i, company in enumerate(batch, start=start_idx + 1):
            query = self.generate_search_query(company)
            queries.append({
                'index': i,
                'company_name': company['company_name'],
                'company_number': company['company_number'],
                'query': query
            })
            print(f"{i}. {company['company_name']} ({company['company_number']})")
            print(f"   Query: {query}\n")

        return queries

    def export_search_plan(self, filename: str = 'search_plan.json'):
        """Export all pending companies as search plan"""
        plan = []
        for i, company in enumerate(self.pending_companies, 1):
            plan.append({
                'index': i,
                'company_name': company['company_name'],
                'company_number': company['company_number'],
                'query': self.generate_search_query(company),
                'address': company.get('registered_office_address', '')
            })

        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(plan, f, indent=2)

        print(f"✓ Exported search plan for {len(plan)} companies to {filename}")
        return plan

    def print_statistics(self):
        """Print current statistics"""
        total = len(self.all_companies)
        with_website = len(self.companies_with_websites)
        without_website = len(self.companies_without_websites)
        pending = len(self.pending_companies)
        checked = with_website + without_website

        print(f"\n{'='*70}")
        print("STATISTICS")
        print(f"{'='*70}")
        print(f"Total companies:           {total:>6}")
        print(f"Checked:                   {checked:>6} ({checked/total*100:>5.1f}%)")
        print(f"  - WITH websites:         {with_website:>6} ({with_website/total*100:>5.1f}%)")
        print(f"  - WITHOUT websites:      {without_website:>6} ({without_website/total*100:>5.1f}%)")
        print(f"Pending verification:      {pending:>6} ({pending/total*100:>5.1f}%)")
        print(f"{'='*70}\n")


def main():
    print("="*70)
    print("AUTOMATED COMPANY WEBSITE FINDER")
    print("Identifies companies WITHOUT websites")
    print("="*70)
    print()

    finder = CompanyWebsiteFinder()
    finder.load_data()
    finder.find_pending_companies()
    finder.print_statistics()

    if finder.pending_companies:
        print("\nNext 10 companies to check:")
        finder.generate_search_batch(10, 0)

        print("\n" + "="*70)
        print("USAGE INSTRUCTIONS")
        print("="*70)
        print("""
This script provides search queries for each company.
You need to:

1. Search for each company using the provided query
2. Determine if the company has a website or not
3. Use the following commands:

   # If company HAS a website:
   finder.add_website_found('COMPANY_NUMBER', 'https://website.com', 'high')

   # If company has NO website:
   finder.add_no_website('COMPANY_NUMBER', 'Only directory listings')

4. Save results:
   finder.save_results()

5. Check next batch:
   finder.generate_search_batch(10, 10)  # Next 10 companies
        """)
        print("="*70)
    else:
        print("\n✓ All companies have been checked!")

    return finder


if __name__ == "__main__":
    finder = main()
    # Return finder object for interactive use
    sys.exit(0)
