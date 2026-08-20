def handle_error_by_throwing_exception():
    raise Exception("An error occurred")


def handle_error_by_returning_none(input_data):
    try:
        # Convert input data to integer and simulate some operation that might fail
        result = int(input_data) / 0
    except ZeroDivisionError:
        return None
    else:
        return result


def handle_error_by_returning_tuple(input_data):
    try:
        # Convert input data to integer and simulate some operation that might fail
        result = int(input_data) / 0
    except ZeroDivisionError as e:
        return (False, str(e))
    else:
        return (True, result)


def filelike_objects_are_closed_on_exception(filelike_object):
    try:
        with filelike_object as f:
            f.do_something()
    finally:
        if not filelike_object.closed:
            filelike_object.close()
