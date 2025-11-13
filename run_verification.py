#!/usr/bin/env python3
"""
Company Website Verification Runner
This script coordinates the automated verification process
"""

import csv
import json
import os
from typing import Dict, List, Tuple


class VerificationRunner:
    def __init__(self):
        self.all_companies = []
        self.with_websites = []
        self.without_websites = []
        self.pending = []

    def load_all_data(self):
        """Load all data files"""
        # Load all companies
        with open('all_companies.csv', 'r', encoding='utf-8') as f:
            self.all_companies = list(csv.DictReader(f))

        # Load verified companies
        if os.path.exists('companies_with_websites.csv'):
            with open('companies_with_websites.csv', 'r', encoding='utf-8') as f:
                self.with_websites = list(csv.DictReader(f))

        if os.path.exists('companies_without_websites.csv'):
            with open('companies_without_websites.csv', 'r', encoding='utf-8') as f:
                self.without_websites = list(csv.DictReader(f))

        # Find pending
        checked = set()
        for c in self.with_websites:
            checked.add(c['company_number'])
        for c in self.without_websites:
            checked.add(c['company_number'])

        self.pending = [c for c in self.all_companies
                       if c['company_number'] not in checked]

    def get_next_batch(self, batch_size=5) -> List[Dict]:
        """Get next batch of companies to check"""
        return self.pending[:batch_size]

    def generate_search_commands(self, companies: List[Dict]) -> List[str]:
        """Generate WebSearch commands for Claude"""
        commands = []
        for company in companies:
            name = company['company_name']
            number = company['company_number']
            query = f'"{name}" {number} official website UK'
            commands.append(query)
        return commands

    def print_batch_info(self, batch: List[Dict]):
        """Print information about current batch"""
        print("="*70)
        print(f"PROCESSING {len(batch)} COMPANIES")
        print("="*70)
        for i, company in enumerate(batch, 1):
            print(f"{i}. {company['company_name']} ({company['company_number']})")
        print("="*70)

    def save_result(self, company_number: str, website: str = None,
                   has_website: bool = True, notes: str = ''):
        """Save verification result"""
        company = next((c for c in self.all_companies
                       if c['company_number'] == company_number), None)

        if not company:
            return

        if has_website and website:
            # Add to companies with websites
            self.with_websites.append({
                'company_name': company['company_name'],
                'company_number': company_number,
                'website': website,
                'verified': 'yes',
                'confidence': 'high'
            })
        else:
            # Add to companies without websites
            self.without_websites.append({
                'company_name': company['company_name'],
                'company_number': company_number,
                'website_status': 'NO WEBSITE',
                'notes': notes or 'Only directory listings - no official website',
                'registered_address': company.get('registered_office_address', '')
            })

    def save_to_files(self):
        """Save all results to CSV files"""
        # Save WITH websites
        with open('companies_with_websites.csv', 'w', encoding='utf-8', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=[
                'company_name', 'company_number', 'website', 'verified', 'confidence'
            ])
            writer.writeheader()
            writer.writerows(self.with_websites)

        # Save WITHOUT websites
        with open('companies_without_websites.csv', 'w', encoding='utf-8', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=[
                'company_name', 'company_number', 'website_status', 'notes', 'registered_address'
            ])
            writer.writeheader()
            writer.writerows(self.without_websites)

        print(f"\n✓ Saved {len(self.with_websites)} companies WITH websites")
        print(f"✓ Saved {len(self.without_websites)} companies WITHOUT websites")

    def print_stats(self):
        """Print statistics"""
        total = len(self.all_companies)
        checked = len(self.with_websites) + len(self.without_websites)
        pending = len(self.pending)

        print(f"\n{'='*70}")
        print("STATISTICS")
        print(f"{'='*70}")
        print(f"Total:              {total:>6}")
        print(f"Checked:            {checked:>6} ({checked/total*100:>5.1f}%)")
        print(f"  WITH websites:    {len(self.with_websites):>6}")
        print(f"  WITHOUT websites: {len(self.without_websites):>6}")
        print(f"Pending:            {pending:>6} ({pending/total*100:>5.1f}%)")
        print(f"{'='*70}\n")


def main():
    """Main entry point"""
    runner = VerificationRunner()
    runner.load_all_data()
    runner.print_stats()

    if runner.pending:
        batch = runner.get_next_batch(5)
        runner.print_batch_info(batch)

        print("\nSEARCH QUERIES:")
        print("-" * 70)
        for i, company in enumerate(batch, 1):
            query = f'"{company["company_name"]}" {company["company_number"]} official website UK'
            print(f"{i}. {query}")

        print("\n" + "="*70)
        print("Run these searches and record results")
        print("="*70)

    return runner


if __name__ == "__main__":
    runner = main()
