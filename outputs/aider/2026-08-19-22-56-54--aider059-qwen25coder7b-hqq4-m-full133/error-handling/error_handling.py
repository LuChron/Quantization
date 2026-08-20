def handle_error_by_throwing_exception():
    raise Exception("An error occurred")


def handle_error_by_returning_none(input_data):
    try:
        # Simulate some operation that might fail
        result = int(input_data)
        return result
    except ValueError:
        return None


def handle_error_by_returning_tuple(input_data):
    try:
        # Simulate some operation that might fail
        result = int(input_data)
        return (True, result)
    except ValueError:
        return (False, "Invalid input")


def filelike_objects_are_closed_on_exception(filelike_object):
    try:
        with filelike_object as f:
            f.do_something()
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        if not filelike_object.is_closed():
            filelike_object.close()
