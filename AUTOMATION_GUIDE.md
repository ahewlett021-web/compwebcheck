# Automation Guide - Finding Companies Without Websites

This guide explains how to use the automated system to find companies WITHOUT websites.

## Quick Start

```bash
# Run the main automation script
python3 run_verification.py
```

This will show you the next batch of companies to check and generate search queries.

## How It Works

The automation system has 3 main components:

### 1. `auto_find_no_website.py` - Interactive Finder
- Load all data
- Find pending companies
- Generate search queries
- Manually add results
- Save to CSV files

### 2. `batch_search.py` - Batch Query Generator
- Generates batches of search queries
- Outputs JSON files for processing
- Shows 5 companies at a time

### 3. `run_verification.py` - Main Runner
- Coordinates the entire process
- Shows statistics
- Generates search commands
- Saves results automatically

## Usage Workflow

### Step 1: Check Status
```bash
python3 run_verification.py
```

This shows:
- How many companies checked
- How many have websites
- How many have NO websites
- How many pending

### Step 2: Process Next Batch

The script will show you 5 search queries like:

```
1. "COMPANY NAME" 01234567 official website UK
2. "ANOTHER COMPANY" 98765432 official website UK
...
```

### Step 3: Search and Classify

For each company, search and determine:

**HAS WEBSITE** - Found official company website
- Save: company number, website URL, confidence level

**NO WEBSITE** - Only directory listings, no official site
- Save: company number, notes about what was found

### Step 4: Save Results

Results are automatically saved to:
- `companies_with_websites.csv` - Companies WITH websites
- `companies_without_websites.csv` - Companies WITHOUT websites

## Example: Processing a Batch

```python
from run_verification import VerificationRunner

runner = VerificationRunner()
runner.load_all_data()

# Get next 5 companies
batch = runner.get_next_batch(5)

# After searching, save results:

# Company HAS website:
runner.save_result('01234567', website='https://example.com', has_website=True)

# Company has NO website:
runner.save_result('98765432', has_website=False, notes='Only directory listings')

# Save all results
runner.save_to_files()

# Check updated stats
runner.print_stats()
```

## Key Files

- **Input**: `all_companies.csv` - All companies to check
- **Output 1**: `companies_with_websites.csv` - Companies WITH websites
- **Output 2**: `companies_without_websites.csv` - **Companies WITHOUT websites** (PRIMARY OUTPUT)
- **Progress**: Automatically tracks which companies have been checked

## Search Criteria

A company is marked as "NO WEBSITE" when:
- ✓ No official company website found in web search
- ✓ Only business directory listings exist (Yell, Cylex, etc.)
- ✓ No website listed on Companies House
- ✓ Multiple search attempts confirm no website

A company is marked as "HAS WEBSITE" when:
- ✓ Official company website found and verified
- ✓ Domain matches company name/branding
- ✓ Website is active and functional

## Batch Processing

Process in batches of 5 companies to maintain accuracy:

1. Load next batch
2. Search all 5 companies
3. Classify each result
4. Save batch results
5. Repeat for next batch

## Statistics Tracking

The system automatically tracks:
- Total companies
- Number checked (with + without websites)
- Number WITH websites (percentage)
- Number WITHOUT websites (percentage)
- Number pending verification

## Tips for Accuracy

1. **Multiple searches**: Try different query variations
2. **Check Companies House**: Verify official records
3. **Look for redirects**: Some websites may have changed domains
4. **Check business directories**: If only directories found = NO WEBSITE
5. **Verify domains**: Ensure website actually belongs to the company

## Goal

The PRIMARY GOAL is to identify all companies that **DO NOT** have official websites. This data is saved to `companies_without_websites.csv`.
