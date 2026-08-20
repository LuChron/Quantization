class CustomSet:
    def __init__(self, elements=[]):
        self.elements = list(set(elements))

    def isempty(self):
        return len(self.elements) == 0

    def __contains__(self, element):
        return element in self.elements

    def issubset(self, other):
        return all(item in other.elements for item in self.elements)

    def isdisjoint(self, other):
        return not any(item in other.elements for item in self.elements)

    def __eq__(self, other):
        return sorted(self.elements) == sorted(other.elements)

    def add(self, element):
        if element not in self.elements:
            self.elements.append(element)
            self.elements = list(set(self.elements))

    def intersection(self, other):
        return CustomSet([item for item in self.elements if item in other.elements])

    def __sub__(self, other):
        return CustomSet([item for item in self.elements if item not in other.elements])

    def __add__(self, other):
        combined_elements = self.elements + other.elements
        return CustomSet(combined_elements)
