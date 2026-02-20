import unittest

from block_functions import (
    markdown_to_blocks,
    block_to_block_type
)

from block_functions import BlockType

class TestMarkdownToBlocks(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )
    
    def test_markdown_to_blocks_no_paragraphs(self):
        md = "This is a markdown with no paragraphs"
        blocks = markdown_to_blocks(md)
        self.assertEqual(blocks, ["This is a markdown with no paragraphs"])

    def test_markdown_to_blocks_multi_empty_line(self):
        markdown = """This is **bolded** paragraph

        

This is another paragraph with *italic* text and `code` here
This is the same paragraph on a new line



* This is a list
* with items"""
        result = markdown_to_blocks(markdown)
        self.assertListEqual(result, ["This is **bolded** paragraph", """This is another paragraph with *italic* text and `code` here
This is the same paragraph on a new line""", """* This is a list
* with items"""])
    
    def test_markdown_to_blocks_empty_markdown(self):
        markdown = ""
        result = markdown_to_blocks(markdown)
        self.assertListEqual(result, [])
    
    def test_markdown_to_blocks_only_empty_lines(self):
        markdown = """


        
        
        """
        result = markdown_to_blocks(markdown)
        self.assertListEqual(result, [])
        
    def test_markdown_to_blocks_no_empty_lines(self):
        markdown = """This is **bolded** paragraph
This is another paragraph with *italic* text and `code` here
This is the same paragraph on a new line
* This is a list
* with items"""
        result = markdown_to_blocks(markdown)
        self.assertListEqual(result, ["This is **bolded** paragraph\nThis is another paragraph with *italic* text and `code` here\nThis is the same paragraph on a new line\n* This is a list\n* with items"])

class TestBlockToBlockType(unittest.TestCase):
    def test_block_to_block_type_heading(self):
        block = "# This is a heading"
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.HEADING)

    def test_block_to_block_type_code(self):
        block = """```
This is a code block
```"""
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.CODE)
    
    def test_block_to_block_type_quote(self):
        block = """> This is a quote"""
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.QUOTE)
    
    def test_block_to_block_type_unordered_list(self):
        block = """- This is a list
- with items"""
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.UNORDERED_LIST)
    
    def test_block_to_block_type_ordered_list(self):
        block = """1. This is a list
2. with items"""
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.ORDERED_LIST)
    
    def test_block_to_block_type_paragraph(self):
        block = "This is a paragraph?"
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.ORDERED_LIST)