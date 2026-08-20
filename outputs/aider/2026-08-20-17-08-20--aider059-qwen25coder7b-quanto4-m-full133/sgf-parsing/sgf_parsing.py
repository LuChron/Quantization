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

    if input_string[0] != ';' or input_string[-1] != ')':
        raise ValueError("tree missing")

    input_string = input_string[1:-1]  # Remove leading ';' and trailing ')'

    def parse_node(node_str):
        properties = {}
        children = []
        while node_str:
            if node_str.startswith('('):
                child_str = node_str[1:]
                end_index = child_str.find(')')
                if end_index == -1:
                    raise ValueError("properties without delimiter")
                child_str = child_str[:end_index]
                child = parse_node(child_str)
                children.append(child)
                node_str = node_str[end_index + 1:].strip()
            else:
                prop_str = node_str.split(';')[0]
                if not prop_str:
                    break
                key_value_pairs = prop_str.split('[')
                key = key_value_pairs[0].strip()
                if not key.isupper():
                    raise ValueError("property must be in uppercase")
                values = key_value_pairs[1].split(']')
                for value in values:
                    if value:
                        # Replace escape sequences
                        value = value.replace('\\t', '\t').replace('\\n', '').replace('\\\\', '\\')
                        properties[key] = properties.get(key, []) + [value]
                node_str = ';'.join(node_str.split(';')[1:]).strip()
        return SgfTree(properties, children)

    return parse_node(input_string)
