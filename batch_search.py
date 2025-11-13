#!/usr/bin/env python3
"""
Batch Website Search Script
Processes companies in batches and outputs search commands for Claude
"""

import csv
import json
from typing import List, Dict


def load_companies(filename: str = 'all_companies.csv') -> List[Dict]:
    """Load companies from CSV"""
    companies = []
    with open(filename, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        companies = list(reader)
    return companies


def load_checked_companies() -> set:
    """Load company numbers that have already been checked"""
    checked = set()

    try:
        with open('companies_with_websites.csv', 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                checked.add(row['company_number'])
    except FileNotFoundError:
        pass

    try:
        with open('companies_without_websites.csv', 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                checked.add(row['company_number'])
    except FileNotFoundError:
        pass

    return checked


def generate_search_query(company: Dict) -> str:
    """Generate optimized search query"""
    name = company['company_name']
    number = company['company_number']

    # Clean up company name for search
    search_name = name.replace(' LIMITED', '').replace(' LTD', '')

    return f'"{search_name}" {number} official website UK'


def generate_batch_output(batch_num: int, companies: List[Dict], output_file: str):
    """Generate output file with search queries for a batch"""
    output = {
        'batch_number': batch_num,
        'total_companies': len(companies),
        'companies': []
    }

    for i, company in enumerate(companies, 1):
        output['companies'].append({
            'index': i,
            'company_name': company['company_name'],
            'company_number': company['company_number'],
            'search_query': generate_search_query(company),
            'address': company.get('registered_office_address', '')
        })

    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(output, f, indent=2)

    return output


def main():
    print("="*70)
    print("BATCH WEBSITE SEARCH - Query Generator")
    print("="*70)
    print()

    # Load data
    all_companies = load_companies()
    checked = load_checked_companies()

    pending = [c for c in all_companies if c['company_number'] not in checked]

    print(f"Total companies:     {len(all_companies)}")
    print(f"Already checked:     {len(checked)}")
    print(f"Pending:             {len(pending)}")
    print()

    if not pending:
        print("✓ All companies have been checked!")
        return

    # Generate batches
    batch_size = 5
    num_batches = (len(pending) + batch_size - 1) // batch_size

    print(f"Generating {num_batches} batches of {batch_size} companies each...")
    print()

    # Show first batch
    batch_1 = pending[:batch_size]

    print("BATCH 1 - SEARCH QUERIES:")
    print("="*70)
    for i, company in enumerate(batch_1, 1):
        query = generate_search_query(company)
        print(f"\n{i}. {company['company_name']} ({company['company_number']})")
        print(f"   Query: {query}")

    print("\n" + "="*70)
    print("\nCopy these search queries to use with WebSearch")
    print("="*70)

    # Generate JSON output
    generate_batch_output(1, batch_1, 'batch_1_searches.json')
    print(f"\n✓ Saved batch details to batch_1_searches.json")


if __name__ == "__main__":
    main()
