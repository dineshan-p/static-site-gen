class HTMLNode:
    def __init__(self, tag=None, value=None, children=None, props=None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def __repr__(self):
        repr_str = "Current HTML Node:\n"
        repr_str += f"Tag: {self.tag}\n Value: {self.value}\n Children: {self.children}\n Props: {self.props}"
        return repr_str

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
        super().__init__(tag, value, None, props)

    def __repr__(self):
        repr_str = "Current HTML Node:\n"
        repr_str += f"Tag: {self.tag}\n Value: {self.value}\n Props: {self.props}"
        return repr_str
        

    def to_html(self):
        if not self.value:
            raise ValueError("Leaf nodes must have a value to convert to HTML.")
        elif not self.tag:
            return str(self.value)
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
        
    

