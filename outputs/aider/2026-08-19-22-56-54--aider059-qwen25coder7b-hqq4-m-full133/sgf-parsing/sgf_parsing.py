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

    if input_string[0] != '(' or input_string[-1] != ')':
        raise ValueError("tree missing")

    input_string = input_string[1:-1]

    def parse_node(node_str):
        if node_str[0] != ';':
            raise ValueError("node missing")
        node_str = node_str[1:]
        properties = {}
        while node_str:
            key, value = parse_property(node_str)
            properties[key] = value
            node_str = node_str[len(key) + len(value):]
        return SgfTree(properties)

    def parse_property(prop_str):
        key = ''
        value = []
        i = 0
        while i < len(prop_str):
            if prop_str[i] == '[':
                break
            key += prop_str[i]
            i += 1
        if i >= len(prop_str):
            raise ValueError("property missing")
        i += 1
        while i < len(prop_str):
            if prop_str[i] == ']':
                value.append(''.join(value).replace('\\', ''))
                break
            elif prop_str[i] == '\\':
                if i + 1 < len(prop_str):
                    value.append(prop_str[i+1])
                    i += 2
                else:
                    raise ValueError("escape sequence incomplete")
            else:
                value.append(prop_str[i])
                i += 1
        return key.upper(), ''.join(value)

    def parse_tree(tree_str):
        if tree_str[0] != '(':
            raise ValueError("tree missing")
        trees = []
        stack = [(tree_str, 0)]
        while stack:
            current_str, start_index = stack.pop()
            end_index = current_str.find(')', start_index)
            if end_index == -1:
                raise ValueError("unmatched parentheses")
            node_str = current_str[start_index:end_index]
            trees.append(parse_node(node_str))
            next_start = end_index + 1
            while next_start < len(current_str):
                if current_str[next_start] == '(':
                    stack.append((current_str, next_start))
                    break
                next_start += 1
        return trees

    trees = parse_tree(input_string)
    if len(trees) > 1:
        raise ValueError("more than one top-level tree")
    return trees[0]
