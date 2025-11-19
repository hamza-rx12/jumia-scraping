# Quick Start Guide

## Installation

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt
```

## Usage

### Test with 5 pages (recommended first run)
```bash
python main.py --max-pages 5 --delay 1
```

### Standard audit (30 pages)
```bash
python main.py
```

### Full audit (100 pages)
```bash
python main.py --max-pages 100 --delay 2
```

### Custom category
```bash
python main.py --category-url "https://www.jumia.ma/phones-tablettes/" --max-pages 50
```

## Output Files

After running the tool, you will get:

1. **jumia_audit_seo.csv** - Detailed data with all metrics
2. **jumia_dashboard.png** - Visual dashboard with 4 charts
3. **jumia_executive_summary.txt** - Executive summary report
4. **jumia_interactive_dashboard.html** - Interactive Plotly dashboard

## Project Files

- `scraper.py` - Web scraping module (196 lines)
- `validator.py` - SEO validation rules (270 lines)
- `analyzer.py` - Data analysis & visualization (344 lines)
- `main.py` - Main orchestrator (202 lines)

**Total: 1012 lines of clean, documented code**

## Key Features

✅ Automated scraping of up to 100 product pages
✅ SEO validation (Title, Meta Description, H1/H2, ALT, Content)
✅ CSV export with detailed metrics
✅ Visual dashboards (static + interactive)
✅ Executive summary report
✅ Respectful scraping (configurable delays)
✅ Comprehensive error handling
✅ Progress tracking

## Assignment Requirements Checklist

- ✅ Object-oriented architecture
- ✅ All required data points extracted
- ✅ SEO validation rules implemented
- ✅ CSV report generated
- ✅ Dashboard with 4+ visualizations
- ✅ Executive summary (200-300 words)
- ✅ Comprehensive documentation
- ✅ 2-second delay between requests
- ✅ Error handling and logging
- ✅ PEP 8 compliant

## Sample Output

```
AUDIT COMPLETE
═══════════════════════════════════════
Analyzed: 30 pages
Pass Rate: 45.0%
Avg Score: 62.5/100

Top Issues:
  - Meta Description: 18 pages
  - Title Tag: 12 pages
  - Content: 8 pages
```

## Troubleshooting

**Issue**: No product URLs found
**Solution**: Check internet connection and verify category URL is correct

**Issue**: Scraping errors
**Solution**: Increase delay with `--delay 3`

**Issue**: Import errors
**Solution**: Make sure virtual environment is activated and dependencies are installed

## Tips

1. Always test with 5-10 pages first
2. Use delay of 2-3 seconds for large audits
3. Check the interactive dashboard for detailed insights
4. Review the CSV file for raw data analysis

