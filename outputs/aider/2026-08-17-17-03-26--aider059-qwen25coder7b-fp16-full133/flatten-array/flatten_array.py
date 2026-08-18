def flatten(iterable):
    def _flatten(sub_iterable, result):
        for item in sub_iterable:
            if isinstance(item, list):
                _flatten(item, result)
            elif item is not None:
                result.append(item)

    result = []
    _flatten(iterable, result)
    return result
