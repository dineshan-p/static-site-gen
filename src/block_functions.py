import re

from enum import Enum

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"

def markdown_to_blocks(markdown):
    block_strings = []
    blocks = markdown.split("\n\n")
    
    for block in blocks:
        block = block.strip()
        if block != "":
            block_strings.append(block)
    
    return block_strings
    
def block_to_block_type(block):
    # define regex for each block type
    heading_regex = r"^#{1,6} \w+"
    code_regex = r"^```.*\n[\s\S]*\n```$"
    quote_regex = r"^>\s+.*"
    unordered_list_regex = r"^(\s*[-*+]\s+.*\n)*"
    ordered_list_regex = r"^\\s*\\d+\\.\\s+(.+)$"

    if re.match(heading_regex, block):
        return BlockType.HEADING
    elif re.match(code_regex, block):
        return BlockType.CODE
    elif re.match(quote_regex, block):
        return BlockType.QUOTE
    elif re.match(unordered_list_regex, block):
        return BlockType.UNORDERED_LIST
    elif re.match(ordered_list_regex, block):
        return BlockType.ORDERED_LIST
    else:
        return BlockType.PARAGRAPH