"""
SEO Validator Module
Validates scraped data against SEO best practices
"""

from typing import Dict, List


class SEOValidator:
    """Validates product page data against SEO rules"""

    # SEO Rule Definitions
    TITLE_MIN_OPTIMAL = 50
    TITLE_MAX_OPTIMAL = 60
    TITLE_MIN_ERROR = 40
    TITLE_MAX_ERROR = 70

    META_MIN_OPTIMAL = 150
    META_MAX_OPTIMAL = 160
    META_MIN_ERROR = 120

    H1_OPTIMAL_COUNT = 1

    ALT_ERROR_THRESHOLD = 30  # % of images without ALT

    CONTENT_OPTIMAL_WORDS = 200
    CONTENT_MIN_WORDS = 150

    H2_MIN_COUNT = 2

    def __init__(self):
        """Initialize the validator"""
        self.error_types = {
            'title_error': 'Title tag length issue',
            'meta_error': 'Meta description issue',
            'h1_error': 'H1 tag count issue',
            'alt_error': 'Missing ALT attributes',
            'content_error': 'Insufficient content',
            'h2_error': 'H2 structure issue'
        }

    def validate_page(self, page_data: Dict) -> Dict:
        """
        Validate a single page's SEO data

        Args:
            page_data: Dictionary containing scraped page data

        Returns:
            Dictionary with validation results and errors
        """
        errors = []
        warnings = []

        # Validate Title
        title_validation = self._validate_title(page_data)
        if title_validation['status'] == 'error':
            errors.append(title_validation)
        elif title_validation['status'] == 'warning':
            warnings.append(title_validation)

        # Validate Meta Description
        meta_validation = self._validate_meta_description(page_data)
        if meta_validation['status'] == 'error':
            errors.append(meta_validation)
        elif meta_validation['status'] == 'warning':
            warnings.append(meta_validation)

        # Validate H1
        h1_validation = self._validate_h1(page_data)
        if h1_validation['status'] == 'error':
            errors.append(h1_validation)

        # Validate Images ALT
        alt_validation = self._validate_images_alt(page_data)
        if alt_validation['status'] == 'error':
            errors.append(alt_validation)
        elif alt_validation['status'] == 'warning':
            warnings.append(alt_validation)

        # Validate Content
        content_validation = self._validate_content(page_data)
        if content_validation['status'] == 'error':
            errors.append(content_validation)
        elif content_validation['status'] == 'warning':
            warnings.append(content_validation)

        # Validate H2
        h2_validation = self._validate_h2(page_data)
        if h2_validation['status'] == 'error':
            errors.append(h2_validation)

        # Calculate overall score
        total_checks = 6
        error_count = len(errors)
        seo_score = ((total_checks - error_count) / total_checks) * 100

        return {
            'url': page_data['url'],
            'errors': errors,
            'warnings': warnings,
            'error_count': error_count,
            'warning_count': len(warnings),
            'seo_score': round(seo_score, 2),
            'status': 'PASS' if error_count == 0 else 'FAIL'
        }

    def _validate_title(self, data: Dict) -> Dict:
        """Validate title tag"""
        length = data['title_length']

        if length < self.TITLE_MIN_ERROR or length > self.TITLE_MAX_ERROR:
            return {
                'type': 'title_error',
                'status': 'error',
                'message': f"Title length {length} chars (should be 50-60)",
                'actual': length,
                'expected': f"{self.TITLE_MIN_OPTIMAL}-{self.TITLE_MAX_OPTIMAL}"
            }
        elif length < self.TITLE_MIN_OPTIMAL or length > self.TITLE_MAX_OPTIMAL:
            return {
                'type': 'title_warning',
                'status': 'warning',
                'message': f"Title length {length} chars (optimal: 50-60)",
                'actual': length,
                'expected': f"{self.TITLE_MIN_OPTIMAL}-{self.TITLE_MAX_OPTIMAL}"
            }

        return {'status': 'pass'}

    def _validate_meta_description(self, data: Dict) -> Dict:
        """Validate meta description"""
        length = data['meta_description_length']

        if length == 0 or length < self.META_MIN_ERROR:
            return {
                'type': 'meta_error',
                'status': 'error',
                'message': f"Meta description {'absent' if length == 0 else f'too short ({length} chars)'}",
                'actual': length,
                'expected': f"{self.META_MIN_OPTIMAL}-{self.META_MAX_OPTIMAL}"
            }
        elif length < self.META_MIN_OPTIMAL or length > self.META_MAX_OPTIMAL:
            return {
                'type': 'meta_warning',
                'status': 'warning',
                'message': f"Meta description length {length} chars (optimal: 150-160)",
                'actual': length,
                'expected': f"{self.META_MIN_OPTIMAL}-{self.META_MAX_OPTIMAL}"
            }

        return {'status': 'pass'}

    def _validate_h1(self, data: Dict) -> Dict:
        """Validate H1 tag count"""
        count = data['h1_count']

        if count != self.H1_OPTIMAL_COUNT:
            return {
                'type': 'h1_error',
                'status': 'error',
                'message': f"Found {count} H1 tags (should be exactly 1)",
                'actual': count,
                'expected': self.H1_OPTIMAL_COUNT
            }

        return {'status': 'pass'}

    def _validate_images_alt(self, data: Dict) -> Dict:
        """Validate image ALT attributes"""
        total = data['total_images']
        without_alt = data['images_without_alt']

        if total == 0:
            return {'status': 'pass'}

        percentage_without_alt = (without_alt / total) * 100

        if percentage_without_alt > self.ALT_ERROR_THRESHOLD:
            return {
                'type': 'alt_error',
                'status': 'error',
                'message': f"{round(percentage_without_alt, 1)}% images missing ALT (max 30%)",
                'actual': f"{without_alt}/{total}",
                'expected': "< 30% without ALT"
            }
        elif without_alt > 0:
            return {
                'type': 'alt_warning',
                'status': 'warning',
                'message': f"{without_alt} images missing ALT attribute",
                'actual': f"{without_alt}/{total}",
                'expected': "100% with ALT"
            }

        return {'status': 'pass'}

    def _validate_content(self, data: Dict) -> Dict:
        """Validate content word count"""
        word_count = data['content_word_count']

        if word_count < self.CONTENT_MIN_WORDS:
            return {
                'type': 'content_error',
                'status': 'error',
                'message': f"Insufficient content: {word_count} words (min 150)",
                'actual': word_count,
                'expected': f"> {self.CONTENT_MIN_WORDS}"
            }
        elif word_count < self.CONTENT_OPTIMAL_WORDS:
            return {
                'type': 'content_warning',
                'status': 'warning',
                'message': f"Content could be richer: {word_count} words (optimal: > 200)",
                'actual': word_count,
                'expected': f"> {self.CONTENT_OPTIMAL_WORDS}"
            }

        return {'status': 'pass'}

    def _validate_h2(self, data: Dict) -> Dict:
        """Validate H2 structure"""
        count = data['h2_count']

        if count < self.H2_MIN_COUNT:
            return {
                'type': 'h2_error',
                'status': 'error',
                'message': f"Insufficient H2 tags: {count} (min 2)",
                'actual': count,
                'expected': f">= {self.H2_MIN_COUNT}"
            }

        return {'status': 'pass'}

    def generate_summary(self, validation_results: List[Dict]) -> Dict:
        """
        Generate a summary of all validation results

        Args:
            validation_results: List of validation result dictionaries

        Returns:
            Summary statistics
        """
        total_pages = len(validation_results)
        pages_with_errors = sum(1 for r in validation_results if r['error_count'] > 0)
        total_errors = sum(r['error_count'] for r in validation_results)
        total_warnings = sum(r['warning_count'] for r in validation_results)

        # Count error types
        error_type_counts = {}
        for result in validation_results:
            for error in result['errors']:
                error_type = error['type']
                error_type_counts[error_type] = error_type_counts.get(error_type, 0) + 1

        # Calculate average SEO score
        avg_seo_score = sum(r['seo_score'] for r in validation_results) / total_pages if total_pages > 0 else 0

        return {
            'total_pages': total_pages,
            'pages_with_errors': pages_with_errors,
            'pages_passed': total_pages - pages_with_errors,
            'total_errors': total_errors,
            'total_warnings': total_warnings,
            'error_type_counts': error_type_counts,
            'average_seo_score': round(avg_seo_score, 2),
            'pass_rate': round((total_pages - pages_with_errors) / total_pages * 100, 2) if total_pages > 0 else 0
        }
