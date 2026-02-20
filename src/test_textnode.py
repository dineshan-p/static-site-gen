import unittest

from textnode import TextNode, TextType, text_node_to_html_node


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)
    
    def test_neq(self):
        node = TextNode("This is a bold node", TextType.BOLD)
        node2 = TextNode("This is an alt text node", TextType.IMAGE)
        self.assertNotEqual(node, node2)
    
    def test_null_url(self):
        node = TextNode("this is a text node", TextType.TEXT)
        self.assertEqual(node.url, None)
    
    def test_has_url(self):
        node = TextNode("this text node has a url property!", TextType.LINK, "https://www.linkedin.com/in/dineshan-p/")
        self.assertEqual(node.url, "https://www.linkedin.com/in/dineshan-p/")

    def test_diff_text(self):
        node = TextNode("This is node1's text", TextType.TEXT)
        node2 = TextNode("This is node2's text", TextType.TEXT)
        self.assertNotEqual(node.text, node2.text)
    
    def test_diff_texttype(self):
        node = TextNode("This is a text node", TextType.TEXT)
        node2 = TextNode("This is a text node", TextType.IMAGE)
        self.assertNotEqual(node.text_type, node2.text_type)
    
class TestTextNodeToHTML(unittest.TestCase):
    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")
    
    def test_bold(self):
        node = TextNode("This is a bold node", TextType.BOLD)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "This is a bold node")

    def test_italic(self):
        node = TextNode("This is an italic node", TextType.ITALIC)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "i")
        self.assertEqual(html_node.value, "This is an italic node")
    
    def test_code(self):
        node = TextNode("This is a code node", TextType.CODE)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "code")
        self.assertEqual(html_node.value, "This is a code node")
    
    def test_link(self):
        node = TextNode("This is a link node", TextType.LINK, "https://www.google.com")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, "This is a link node")
        self.assertEqual(html_node.props, {"href": "https://www.google.com"})

    def test_image(self):
        node = TextNode("This is an image node", TextType.IMAGE, "https://www.example.com/image.jpg")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, None)
        self.assertEqual(html_node.props, {"src": "https://www.example.com/image.jpg", "alt": "This is an image node"})

    def test_unsupported_text_type(self):
        node = TextNode("This is an unsupported text type node", "unsupported_type")
        with self.assertRaises(ValueError):
            text_node_to_html_node(node)
    
    def test_unsupported_text_type_non_enum(self):
        node = TextNode("This is an unsupported text type node", "unsupported_type")
        with self.assertRaises(ValueError):
            text_node_to_html_node(node)
    
    def test_unsupported_text_type_empty_string(self):
        node = TextNode("This is an unsupported text type node", "")
        with self.assertRaises(ValueError):
            text_node_to_html_node(node)

    def test_unsupported_text_type_none(self):
        node = TextNode("This is an unsupported text type node", None)
        with self.assertRaises(ValueError):
            text_node_to_html_node(node)

if __name__ == "__main__":
    unittest.main()