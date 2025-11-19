#!/usr/bin/env python3
"""
Jumia SEO Audit Tool - Main Entry Point
Orchestrates scraping, validation, and analysis
"""

import time
import argparse
from scraper import JumiaScraper
from validator import SEOValidator
from analyzer import SEOAnalyzer


def print_banner():
    """Print application banner"""
    banner = """
    ╔═══════════════════════════════════════════════════════════╗
    ║         JUMIA MOROCCO SEO AUDIT TOOL                      ║
    ║         Data-Driven SEO Analysis for E-commerce           ║
    ╚═══════════════════════════════════════════════════════════╝
    """
    print(banner)


def main():
    """Main execution function"""
    # Parse command line arguments
    parser = argparse.ArgumentParser(description='Jumia Morocco SEO Audit Tool')
    parser.add_argument(
        '--max-pages',
        type=int,
        default=30,
        help='Maximum number of pages to analyze (default: 30, max: 100)'
    )
    parser.add_argument(
        '--category-url',
        type=str,
        default='https://www.jumia.ma/electronique/',
        help='Jumia category URL to scrape'
    )
    parser.add_argument(
        '--output-dir',
        type=str,
        default='.',
        help='Output directory for reports (default: current directory)'
    )
    parser.add_argument(
        '--delay',
        type=int,
        default=2,
        help='Delay in seconds between requests (default: 2)'
    )

    args = parser.parse_args()

    # Validate max_pages
    if args.max_pages > 100:
        print("Warning: Maximum pages limited to 100 per assignment requirements")
        args.max_pages = 100

    print_banner()
    print(f"Configuration:")
    print(f"  - Maximum pages: {args.max_pages}")
    print(f"  - Category URL: {args.category_url}")
    print(f"  - Output directory: {args.output_dir}")
    print(f"  - Request delay: {args.delay}s")
    print()

    # Initialize components
    print("[1/5] Initializing components...")
    scraper = JumiaScraper(delay=args.delay)
    validator = SEOValidator()
    analyzer = SEOAnalyzer(output_dir=args.output_dir)
    print("✓ Components initialized")
    print()

    # Step 1: Collect product URLs
    print(f"[2/5] Collecting product URLs from {args.category_url}...")
    start_time = time.time()

    product_urls = scraper.get_product_urls(args.category_url, max_products=args.max_pages)

    if not product_urls:
        print("✗ Error: No product URLs found. Please check the category URL.")
        return

    print(f"✓ Collected {len(product_urls)} product URLs in {time.time() - start_time:.1f}s")
    print()

    # Step 2: Scrape product pages
    print(f"[3/5] Scraping {len(product_urls)} product pages...")
    scraped_data = []
    failed_urls = []

    for i, url in enumerate(product_urls, 1):
        print(f"  Progress: {i}/{len(product_urls)} - Scraping page...")

        page_data = scraper.scrape_product_page(url)

        if page_data:
            scraped_data.append(page_data)
        else:
            failed_urls.append(url)

        # Add delay between requests
        if i < len(product_urls):
            time.sleep(args.delay)

    print(f"✓ Successfully scraped {len(scraped_data)} pages")
    if failed_urls:
        print(f"  ⚠ Failed to scrape {len(failed_urls)} pages")
    print()

    if not scraped_data:
        print("✗ Error: No data scraped. Exiting.")
        return

    # Step 3: Validate SEO
    print("[4/5] Validating SEO compliance...")
    validation_results = []

    for i, page_data in enumerate(scraped_data, 1):
        validation = validator.validate_page(page_data)
        validation_results.append(validation)

        status_icon = "✓" if validation['status'] == 'PASS' else "✗"
        print(f"  {status_icon} Page {i}/{len(scraped_data)}: "
              f"Score {validation['seo_score']}/100 - "
              f"{validation['error_count']} errors")

    # Generate summary
    summary = validator.generate_summary(validation_results)

    print()
    print(f"✓ Validation complete")
    print(f"  - Pass rate: {summary['pass_rate']:.1f}%")
    print(f"  - Average SEO score: {summary['average_seo_score']}/100")
    print(f"  - Total errors: {summary['total_errors']}")
    print()

    # Step 4: Generate reports and visualizations
    print("[5/5] Generating reports and visualizations...")

    # Create DataFrame
    df = analyzer.create_dataframe(scraped_data, validation_results)

    # Save CSV report
    analyzer.save_csv_report(df)

    # Create dashboard
    analyzer.create_dashboard(df, summary)

    # Generate executive summary
    analyzer.generate_executive_summary(summary, df)

    # Create interactive dashboard (bonus)
    try:
        analyzer.create_interactive_dashboard(df, summary)
    except Exception as e:
        print(f"  ⚠ Could not create interactive dashboard: {str(e)}")

    print("✓ All reports generated")
    print()

    # Final summary
    print("═" * 60)
    print("AUDIT COMPLETE")
    print("═" * 60)
    print(f"Analyzed: {len(scraped_data)} pages")
    print(f"Pass Rate: {summary['pass_rate']:.1f}%")
    print(f"Avg Score: {summary['average_seo_score']}/100")
    print()
    print("Generated files:")
    print(f"  - jumia_audit_seo.csv (detailed data)")
    print(f"  - jumia_dashboard.png (visual dashboard)")
    print(f"  - jumia_executive_summary.txt (executive summary)")
    print(f"  - jumia_interactive_dashboard.html (interactive charts)")
    print()

    # Display top error types
    if summary['error_type_counts']:
        print("Top Issues:")
        for error_type, count in sorted(summary['error_type_counts'].items(),
                                       key=lambda x: x[1], reverse=True)[:5]:
            error_name = error_type.replace('_error', '').replace('_', ' ').title()
            print(f"  - {error_name}: {count} pages")
    else:
        print("🎉 No errors found! All pages passed SEO validation.")

    print()
    print("Thank you for using Jumia SEO Audit Tool!")


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n✗ Audit interrupted by user")
    except Exception as e:
        print(f"\n✗ Error: {str(e)}")
        import traceback
        traceback.print_exc()
