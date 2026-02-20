import unittest

from generate_page import extract_title

class TestExtractTitle(unittest.TestCase):
    def test_eq(self):
        actual = extract_title("# This is a title")
        self.assertEqual(actual, "This is a title")

    def test_eq_double(self):
        actual = extract_title(
            """
# This is a title

# This is a second title that should be ignored
"""
        )
        self.assertEqual(actual, "This is a title")

    def test_eq_long(self):
        actual = extract_title(
            """
# title

this is a bunch

of text

- and
- a
- list
"""
        )
        self.assertEqual(actual, "title")

    def test_none(self):
        try:
            extract_title(
                """
no title
"""
            )
            self.fail("Should have raised an exception")
        except Exception as e:
            pass

    def test_extract_title_success(self):
        markdown = "# This is a title\n\nThis is some content."
        self.assertEqual(extract_title(markdown), "This is a title")

    def test_extract_title_no_header(self):
        markdown = "This is some content without a header."
        with self.assertRaises(Exception) as context:
            extract_title(markdown)
        self.assertEqual(str(context.exception), "No header found in markdown")
    
    def test_extract_title_multiple_headers(self):
        markdown = "# First Title\n\n# Second Title\n\nThis is some content."
        self.assertEqual(extract_title(markdown), "First Title")
    
    def test_extract_title_header_with_extra_spaces(self):
        markdown = "#    This is a title with extra spaces   \n\nThis is some content."
        self.assertEqual(extract_title(markdown), "This is a title with extra spaces")
    
    def test_extract_title_header_with_hashes_in_title(self):
        markdown = "# This is a title with # in it\n\nThis is some content."
        self.assertEqual(extract_title(markdown), "This is a title with")
    
    def test_extract_title_header_with_leading_hashes(self):
        markdown = "## This is a title with leading hashes\n\nThis is some content."
        with self.assertRaises(Exception) as context:
            extract_title(markdown)
        self.assertEqual(str(context.exception), "No header found in markdown")
    
    def test_extract_title_header_with_trailing_hashes(self):
        markdown = "# This is a title with trailing hashes ###\n\nThis is some content."
        self.assertEqual(extract_title(markdown), "This is a title with trailing hashes ###")

if __name__ == "__main__":
    unittest.main()
