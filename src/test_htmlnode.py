import unittest

from htmlnode import HTMLNode, LeafNode, ParentNode


class TestHTMLNode(unittest.TestCase):
    def test_init(self):
        node = HTMLNode("div", "This is a div node", None, {"class": "my-div"})
        self.assertEqual(node.tag, "div")
        self.assertEqual(node.value, "This is a div node")
        self.assertEqual(node.children, None)
        self.assertEqual(node.props, {"class": "my-div"})

    def test_props_to_html(self):
        node = HTMLNode("div", "This is a div node", None, {"class": "my-div", "id": "div1"})
        self.assertEqual(node.props_to_html(), ' class="my-div" id="div1"')

    def test_repr(self):
        node = HTMLNode("p", "This is a paragraph node", None, {"style": "color: red;"})
        expected_output = "Current HTML Node:\nTag: p\n Value: This is a paragraph node\n Children: None\n Props: {'style': 'color: red;'}"
        self.assertEqual(repr(node), expected_output)

    # subject to change once to_html is implemented
    def test_to_html_not_implemented(self):
        node = HTMLNode("span", "This is a span node", None, {"class": "my-span"})
        with self.assertRaises(NotImplementedError):
            node.to_html()

    def test_empty_props_to_html(self):
        node = HTMLNode("div", "This is a div node", None, {})
        self.assertEqual(node.props_to_html(), '')
    
    def test_empty_children(self):
        node = HTMLNode("ul", None, [], {"class": "my-list"})
        self.assertEqual(node.children, [])

    def test_none_children(self):
        node = HTMLNode("ul", None, None, {"class": "my-list"})
        self.assertEqual(node.children, None)

    def test_nested_htmlnode(self):
        child_node = HTMLNode("li", "Item 1", None, None)
        parent_node = HTMLNode("ul", None, [child_node], {"class": "my-list"})
        self.assertEqual(parent_node.children[0], child_node)

class TestLeafNode(unittest.TestCase):
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_span_with_props(self):
        node = LeafNode("span", "This is a span with props", {"class": "my-span", "style": "color: blue;"})
        self.assertEqual(node.to_html(), '<span class="my-span" style="color: blue;">This is a span with props</span>')

    def test_leaf_to_html_no_tag(self):
        node = LeafNode(None, "This is just text")
        self.assertEqual(node.to_html(), "This is just text")

    def test_leaf_to_html_no_value(self):
        node = LeafNode("p", None)
        with self.assertRaises(ValueError):
            node.to_html()
    
    def test_leaf_to_html_empty_value(self):
        node = LeafNode("p", "")
        with self.assertRaises(ValueError):
            node.to_html()

    def test_leaf_to_html_no_props(self):
        node = LeafNode("h1", "This is a heading")
        self.assertEqual(node.to_html(), "<h1>This is a heading</h1>")

class TestParentNode(unittest.TestCase):
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )
    
    def test_to_html_no_tag(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode(None, [child_node])
        with self.assertRaises(ValueError):
            parent_node.to_html()
    
    def test_to_html_no_children(self):
        parent_node = ParentNode("div", None)
        with self.assertRaises(ValueError):
            parent_node.to_html()
    
    def test_to_html_empty_children(self):
        parent_node = ParentNode("div", [])
        with self.assertRaises(ValueError):
            parent_node.to_html()

    def test_to_html_with_props(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node], {"class": "my-div"})
        self.assertEqual(parent_node.to_html(), '<div class="my-div"><span>child</span></div>')

    def test_to_html_with_empty_props(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node], {})
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")
    
    def test_to_html_with_none_props(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node], None)
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")
    
    def test_nested_parent_nodes(self):
        grandchild_node = LeafNode("i", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><i>grandchild</i></span></div>",
        )

    def test_parent_node_repr(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node], {"class": "my-div"})
        expected_output = "Current HTML Node:\nTag: div\n Value: None\n Children: [Current HTML Node:\nTag: span\n Value: child\n Props: None]\n Props: {'class': 'my-div'}"
        self.assertEqual(repr(parent_node), expected_output)

if __name__ == "__main__":
    unittest.main()