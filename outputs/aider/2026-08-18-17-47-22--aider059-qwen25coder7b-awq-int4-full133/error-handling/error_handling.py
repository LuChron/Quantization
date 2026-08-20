def handle_error_by_throwing_exception():
    raise Exception("An error occurred")


def handle_error_by_returning_none(input_data):
    try:
        # Convert input_data to an integer
        input_data = int(input_data)
        # Simulate some operation that might fail
        result = input_data / 0
    except ZeroDivisionError:
        return None
    else:
        return result


def handle_error_by_returning_tuple(input_data):
    try:
        # Convert input_data to an integer
        input_data = int(input_data)
        # Simulate some operation that might fail
        result = input_data / 0
    except ZeroDivisionError:
        return (None, True)
    else:
        return (result, False)


def filelike_objects_are_closed_on_exception(filelike_object):
    try:
        with filelike_object as f:
            f.do_something()
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        if not filelike_object.closed:
            filelike_object.close()
