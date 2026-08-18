class SgfTree:
    def __init__(self, properties=None, children=None):
        self.properties = properties or {}
        self.children = children or []

    def __eq__(self, other):
        if not isinstance(other, SgfTree):
            return False
        for key, value in self.properties.items():
            if key not in other.properties:
                return False
            if other.properties[key] != value:
                return False
        for key in other.properties.keys():
            if key not in self.properties:
                return False
        if len(self.children) != len(other.children):
            return False
        for child, other_child in zip(self.children, other.children):
            if child != other_child:
                return False
        return True

    def __ne__(self, other):
        return not self == other


def parse(input_string):
    if not input_string:
        raise ValueError("tree missing")

    if input_string.strip() == "":
        raise ValueError("tree with no nodes")

    if input_string[0] != '(' or input_string[-1] != ')':
        raise ValueError("tree missing")

    input_string = input_string[1:-1]

    def parse_node(node_str):
        properties = {}
        children = []
        i = 0
        while i < len(node_str):
            if node_str[i] == ';':
                i += 1
            elif node_str[i] == '(':
                j = node_str.find(')', i)
                if j == -1:
                    raise ValueError("unbalanced parentheses")
                children.append(parse_node(node_str[i:j + 1]))
                i = j + 1
            else:
                key_end = node_str.find('[', i)
                if key_end == -1:
                    raise ValueError("missing '[' for property key")
                key = node_str[i:key_end]
                if not key.isupper():
                    raise ValueError("property must be in uppercase")
                i = key_end + 1
                value_start = i
                while i < len(node_str) and node_str[i] != ']':
                    if node_str[i] == '\\':
                        i += 2
                    else:
                        i += 1
                if i >= len(node_str):
                    raise ValueError("unclosed property value")
                value = node_str[value_start:i]
                value = value.replace('\\n', '\n').replace('\\', '')
                if key in properties:
                    properties[key].append(value)
                else:
                    properties[key] = [value]
                i += 1
        return SgfTree(properties, children)

    return parse_node(input_string)
