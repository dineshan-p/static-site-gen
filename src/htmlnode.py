class HTMLNode:
    def __init__(self, tag=None, value=None, children=None, props=None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def __repr__(self):
        return f"HTMLNode(tag={self.tag}, value={self.value}, children={self.children}, props={self.props})"

    def to_html(self):
        raise NotImplementedError
    
    def props_to_html(self):
        prop_str = ""
        if self.props:
            for item in self.props:
                prop_str += f" {item}=\"{self.props[item]}\""
        return prop_str

class LeafNode(HTMLNode):
    def __init__(self, tag, value=None, props=None):
        super().__init__(tag=tag, value=value, children=None, props=props)
        
    def to_html(self):
        if self.value is None:
            raise ValueError("Leaf nodes must have a value to convert to HTML.")
        elif not self.tag:
            return self.value
        else:
            return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"

class ParentNode(HTMLNode):
    def __init__(self, tag, children, props=None):
        super().__init__(tag, None, children, props)

    def to_html(self):
        if not self.tag:
            raise ValueError("Parent nodes must have a tag to convert to HTML.")
        if not self.children:
            raise ValueError("Parent nodes must have children to convert to HTML.")
        else:
            html = f"<{self.tag}{self.props_to_html()}>"
            
            for child in self.children:
                html += child.to_html()
            
            html += f"</{self.tag}>"
            return html
        
    

