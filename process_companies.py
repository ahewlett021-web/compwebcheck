#!/usr/bin/env python3
"""
Automated Company Website Finder
Processes companies in batches and generates search queries
"""

import csv
import json
import os
from typing import Dict, List, Optional

class CompanyProcessor:
    def __init__(self):
        self.companies = []
        self.verified = []
        self.pending = []
        self.batch_size = 20

    def load_companies(self, filename='companies.csv'):
        """Load companies from CSV"""
        with open(filename, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            self.companies = list(reader)
        print(f"✓ Loaded {len(self.companies)} companies")

    def load_verified(self, filename='verified_websites.csv'):
        """Load already verified companies"""
        if not os.path.exists(filename):
            return

        with open(filename, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            self.verified = list(reader)
        print(f"✓ Loaded {len(self.verified)} verified websites")

    def get_pending_companies(self):
        """Get companies that haven't been verified yet"""
        verified_numbers = {v['company_number'] for v in self.verified}
        self.pending = [c for c in self.companies
                        if c['company_number'] not in verified_numbers]
        print(f"✓ Found {len(self.pending)} companies pending verification")

    def generate_search_batch(self, start_idx=0, count=20):
        """Generate search queries for a batch of companies"""
        end_idx = min(start_idx + count, len(self.pending))
        batch = self.pending[start_idx:end_idx]

        print(f"\n{'='*70}")
        print(f"BATCH {start_idx // count + 1}: Companies {start_idx+1} to {end_idx}")
        print(f"{'='*70}\n")

        queries = []
        for i, company in enumerate(batch, start=start_idx+1):
            name = company['company_name']
            number = company['company_number']

            # Generate optimized search query
            query = f'"{name}" {number} official website UK'

            queries.append({
                'index': i,
                'company_name': name,
                'company_number': number,
                'query': query
            })

            print(f"{i}. {name} ({number})")

        print(f"\n{'='*70}")
        print(f"Search queries generated for {len(queries)} companies")
        print(f"{'='*70}\n")

        return queries

    def save_search_plan(self, filename='search_plan.json'):
        """Save the search plan for all pending companies"""
        all_queries = []

        for i in range(0, len(self.pending), self.batch_size):
            batch_queries = self.generate_search_batch(i, self.batch_size)
            all_queries.extend(batch_queries)

        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(all_queries, f, indent=2)

        print(f"\n✓ Saved search plan to {filename}")
        return all_queries

    def add_verified_website(self, company_number, website, confidence='medium', notes=''):
        """Add a verified website to the results"""
        # Find the company
        company = next((c for c in self.companies
                       if c['company_number'] == company_number), None)

        if not company:
            print(f"✗ Company {company_number} not found")
            return

        result = {
            'company_name': company['company_name'],
            'company_number': company_number,
            'website': website,
            'verified': 'yes' if website else 'no',
            'confidence': confidence,
            'search_notes': notes
        }

        self.verified.append(result)
        print(f"✓ Added: {company['company_name']} -> {website}")

    def save_verified(self, filename='verified_websites.csv'):
        """Save verified websites to CSV"""
        if not self.verified:
            return

        fieldnames = ['company_name', 'company_number', 'website',
                     'verified', 'confidence', 'search_notes']

        with open(filename, 'w', encoding='utf-8', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(self.verified)

        print(f"✓ Saved {len(self.verified)} verified websites to {filename}")

    def generate_report(self):
        """Generate a progress report"""
        total = len(self.companies)
        verified = len(self.verified)
        pending = len(self.pending)

        print(f"\n{'='*70}")
        print("PROGRESS REPORT")
        print(f"{'='*70}")
        print(f"Total companies:      {total:>6}")
        print(f"Verified websites:    {verified:>6} ({verified/total*100:>5.1f}%)")
        print(f"Pending verification: {pending:>6} ({pending/total*100:>5.1f}%)")
        print(f"{'='*70}\n")

def main():
    processor = CompanyProcessor()

    # Load data
    processor.load_companies()
    processor.load_verified()
    processor.get_pending_companies()

    # Generate report
    processor.generate_report()

    # Show next batch to process
    if processor.pending:
        print("\nNext batch of companies to verify:")
        processor.generate_search_batch(0, 10)

        print("\n" + "="*70)
        print("To continue verification, search for these companies online")
        print("and use processor.add_verified_website() to add results")
        print("="*70)

if __name__ == "__main__":
    main()
