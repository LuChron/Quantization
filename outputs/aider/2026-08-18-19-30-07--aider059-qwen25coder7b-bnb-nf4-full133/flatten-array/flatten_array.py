def flatten(iterable):
    result = []
    
    def _flatten(sub_iterable):
        for item in sub_iterable:
            if isinstance(item, list):
                _flatten(item)
            elif item is not None:
                result.append(item)
    
    _flatten(iterable)
    return result
