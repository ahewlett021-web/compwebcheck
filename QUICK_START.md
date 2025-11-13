# Quick Start - Automated Company Website Verification

## Find Companies WITHOUT Websites in 3 Steps

### Step 1: Run the Script
```bash
python3 run_verification.py
```

### Step 2: Review the Output
The script will show you:
- Statistics (how many checked, pending)
- Next batch of 5 companies to verify
- Search queries to use

### Step 3: Process Results
For each company, search and determine:
- **HAS WEBSITE** → Save website URL
- **NO WEBSITE** → Mark as no website (this is what you want!)

## Example Output

```
======================================================================
STATISTICS
======================================================================
Total:                  500
Checked:                100 ( 20.0%)
  WITH websites:         75
  WITHOUT websites:      25
Pending:                400 ( 80.0%)
======================================================================

PROCESSING 5 COMPANIES
======================================================================
1. COMPANY NAME A (01234567)
2. COMPANY NAME B (98765432)
3. COMPANY NAME C (11223344)
4. COMPANY NAME D (55667788)
5. COMPANY NAME E (99887766)
======================================================================

SEARCH QUERIES:
----------------------------------------------------------------------
1. "COMPANY NAME A" 01234567 official website UK
2. "COMPANY NAME B" 98765432 official website UK
...
```

## What You Get

After processing all companies, you'll have:

1. **`companies_without_websites.csv`** ← **YOUR MAIN OUTPUT**
   - All companies with NO website
   - Company name, number, address
   - Notes about what was found

2. **`companies_with_websites.csv`**
   - Companies that DO have websites
   - Website URLs and verification status

## How to Identify "NO WEBSITE"

A company has NO WEBSITE when:
- ✗ No official website found in search
- ✗ Only Yell/business directory listings
- ✗ No website on Companies House  
- ✗ Multiple searches confirm no site

## Current Results

Already found **4 companies WITHOUT websites**:
1. SELBYS GARAGE (WOODHOUSE) LIMITED
2. JOHNSONS (BURSCOUGH) LIMITED
3. ERIC GILLIE LIMITED
4. F. KNOWLES & SON LIMITED

Continue processing to find more!
