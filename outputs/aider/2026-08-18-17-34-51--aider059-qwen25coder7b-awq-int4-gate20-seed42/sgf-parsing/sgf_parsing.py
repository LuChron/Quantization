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
        raise ValueError("tree missing parentheses")

    input_string = input_string[1:-1]  # Remove outermost parentheses

    current_node = SgfTree()
    stack = [current_node]

    i = 0
    while i < len(input_string):
        char = input_string[i]
        if char == '(':
            stack.append(SgfTree())
            current_node = stack[-1]
        elif char == ')':
            parent = stack.pop()
            if not stack:
                raise ValueError("unbalanced parentheses")
            current_node = stack[-1]
            current_node.children.append(parent)
        elif char.isupper():
            key_start = i
            while i + 1 < len(input_string) and input_string[i + 1].isupper():
                i += 1
            key = input_string[key_start:i + 1]
            i += 1
            if i >= len(input_string) or input_string[i] != '[':
                raise ValueError("missing bracket after key")
            value_start = i + 1
            while i + 1 < len(input_string) and input_string[i + 1] != ']':
                i += 1
            value = input_string[value_start:i + 1]
            i += 1
            # Handle escaped characters
            value = value.replace('\\n', '\n').replace('\\t', '\t').replace('\\\\', '\\').replace('\\]', ']').replace('\\s', ' ')
            if key not in current_node.properties:
                current_node.properties[key] = []
            current_node.properties[key].append(value)
        else:
            raise ValueError("invalid character in input")

    if stack:
        raise ValueError("unbalanced parentheses")

    return current_node
