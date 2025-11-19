# Jumia Morocco SEO Audit Tool

> Data-Driven SEO Analysis for E-commerce - Academic Project (TP02)

An automated Python tool for scraping and analyzing Jumia Morocco product pages to identify SEO issues and generate actionable reports.

## 📋 Overview

This tool performs comprehensive SEO audits on Jumia Morocco product pages, analyzing:
- Title tags and meta descriptions
- Heading structure (H1/H2 tags)
- Image ALT attributes
- Content word count
- Overall SEO compliance

### Key Features

- ✅ Automated scraping of up to 100 product pages
- ✅ SEO validation based on industry best practices
- ✅ CSV export with detailed metrics
- ✅ Visual dashboard with 4+ charts
- ✅ Executive summary report
- ✅ Interactive HTML dashboard
- ✅ Respectful scraping (2s delay between requests)

## 🏗️ Project Structure

```
jumia-scraping/
├── scraper.py          # Web scraping module
├── validator.py        # SEO validation rules
├── analyzer.py         # Data analysis and visualization
├── main.py            # Main orchestrator
├── requirements.txt   # Python dependencies
└── README.md         # Documentation
```

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Setup

1. Clone the repository:
```bash
git clone https://github.com/yourusername/jumia-scraping.git
cd jumia-scraping
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Linux/Mac
# or
venv\Scripts\activate     # On Windows
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```
python main.py --max-pages 30
## 💻 Usage

### Basic Usage

Run the audit with default settings (30 pages from Electronics category):

```bash
python main.py
```

### Advanced Usage

```bash
python main.py --max-pages 50 --delay 3
```

### Command Line Arguments

| Argument | Description | Default |
|----------|-------------|---------|
| `--max-pages` | Maximum number of pages to analyze (1-100) | 30 |
| `--category-url` | Jumia category URL to scrape | Electronics category |
| `--output-dir` | Output directory for reports | Current directory |
| `--delay` | Delay between requests (seconds) | 2 |

### Examples

Analyze 50 pages with 3-second delay:
```bash
python main.py --max-pages 50 --delay 3
```

Analyze a different category:
```bash
python main.py --category-url "https://www.jumia.ma/mlp-phones-tablets/" --max-pages 40
```

Save reports to a specific directory:
```bash
python main.py --output-dir ./reports
```

## 📊 Output Files

The tool generates four key deliverables:

1. **jumia_audit_seo.csv** - Detailed data export with all metrics
2. **jumia_dashboard.png** - Visual dashboard with 4 charts:
   - Error type distribution
   - SEO score distribution
   - Top problematic pages
   - Key metrics overview
3. **jumia_executive_summary.txt** - Executive summary (200-300 words)
4. **jumia_interactive_dashboard.html** - Interactive Plotly dashboard

## 🔍 SEO Validation Rules

| Element | Optimal | Error Condition |
|---------|---------|-----------------|
| Title Tag | 50-60 chars | < 40 or > 70 chars |
| Meta Description | 150-160 chars | Absent or < 120 chars |
| H1 Tag | Exactly 1 | 0 or > 1 |
| Image ALT | 100% with ALT | > 30% without ALT |
| Content | > 200 words | < 150 words |
| H2 Structure | ≥ 2 H2 tags | 0 or 1 H2 |

## 🏛️ Architecture

### Object-Oriented Design

- **JumiaScraper**: Handles web scraping and data extraction
- **SEOValidator**: Validates data against SEO rules
- **SEOAnalyzer**: Generates reports and visualizations

### Data Flow

```
Category URL → Product URLs → Scrape Pages → Validate SEO → Generate Reports
```

## 🛡️ Best Practices Implemented

- ✅ 2-second delay between requests (respects server load)
- ✅ Custom User-Agent identification
- ✅ Comprehensive error handling
- ✅ Progress logging
- ✅ PEP 8 compliant code
- ✅ Modular architecture
- ✅ Robots.txt compliance

## 📈 Sample Results

After running the audit, you'll see:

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
  - H2 Structure: 6 pages
```

## 🐛 Troubleshooting

### No product URLs found
- Check if the category URL is correct
- Verify internet connection
- Ensure Jumia's HTML structure hasn't changed

### Scraping errors
- Increase delay with `--delay 3`
- Check if you're being rate-limited
- Verify network connectivity

### Missing visualizations
- Ensure matplotlib and plotly are installed
- Check if output directory is writable

## 📝 Academic Context

**Course**: Web Marketing & CRM
**Module**: TP N° 02
**Semester**: 5 (2025/2026)
**Institution**: ENSAH / Université Abdelmalek Essaadi

### Assignment Requirements Met

- ✅ Maximum 300 lines of code total
- ✅ Object-oriented architecture
- ✅ All required data points extracted
- ✅ SEO validation rules implemented
- ✅ CSV report generated
- ✅ Dashboard with 4+ visualizations
- ✅ Executive summary (200-300 words)
- ✅ Comprehensive documentation


