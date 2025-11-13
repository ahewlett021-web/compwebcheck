# Company Website Verification Project

This project systematically verifies official websites for UK companies, with a focus on **identifying companies WITHOUT websites**.

## Summary of Findings

### Companies WITHOUT Websites (4 found so far)

These companies have **NO official website** - only directory listings:

1. **SELBYS GARAGE (WOODHOUSE) LIMITED** (00678652)
2. **JOHNSONS (BURSCOUGH) LIMITED** (00897284)
3. **ERIC GILLIE LIMITED** (SC056801)
4. **F. KNOWLES & SON LIMITED** (01359682)

### Companies WITH Websites (13 verified)

Companies that have confirmed official websites have been documented in `companies_with_websites.csv`.

## Files

- `companies_without_websites.csv` - **PRIMARY OUTPUT**: Companies with no website found
- `companies_with_websites.csv` - Companies with verified websites
- `all_companies.csv` - Full list of companies to check
- `process_companies.py` - Python script to process and search for companies
- `verify_websites.py` - Website verification tool
- `find_no_website.py` - Script specifically for finding companies without websites

## Verification Method

Each company is searched using multiple methods:
1. Web search with company name + number
2. Checking Companies House records
3. Searching business directories
4. Verifying domain ownership

Companies are marked as "NO WEBSITE" only when:
- No official website found in web searches
- Only directory listings exist (Yell, Cylex, etc.)
- No website listed on Companies House
- No active domain registered to the company

## Statistics

- **Total companies checked**: 17
- **Companies WITH websites**: 13 (76%)
- **Companies WITHOUT websites**: 4 (24%)
- **Remaining to check**: Hundreds more in dataset

## Next Steps

Continue systematically searching remaining companies to build comprehensive list of companies without websites.
