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
            if '[' not in node_str or ']' not in node_str:
                raise ValueError("properties without delimiter")
            key_end = node_str.index('[')
            key = node_str[:key_end]
            if not key.isupper():
                raise ValueError("property must be in uppercase")
            value_start = key_end + 1
            value_end = node_str.index(']')
            value = node_str[value_start:value_end]
            # Replace escape sequences
            value = value.replace('\\', '\\').replace('\n', '\n').replace('\t', '\t')
            if key in properties:
                properties[key].append(value)
            else:
                properties[key] = [value]
            node_str = node_str[value_end + 1:]
        return properties

    def parse_tree(tree_str):
        if tree_str[0] != '(' or tree_str[-1] != ')':
            raise ValueError("tree missing")
        tree_str = tree_str[1:-1]
        children = []
        while tree_str:
            if tree_str[0] == '(':
                end_index = tree_str.find(')')
                if end_index == -1:
                    raise ValueError("tree missing")
                children.append(parse_tree(tree_str[:end_index + 1]))
                tree_str = tree_str[end_index + 1:]
            elif tree_str[0] == ';':
                end_index = tree_str.find(';')
                if end_index == -1:
                    raise ValueError("node missing")
                children.append(SgfTree(properties=parse_node(tree_str[:end_index + 1])))
                tree_str = tree_str[end_index + 1:]
            else:
                raise ValueError("tree missing")
        return SgfTree(children=children)

    return parse_tree(input_string)
