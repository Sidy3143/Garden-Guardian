def garden_operations(operation_number):
    if operation_number == 0:
        int("abc")
    elif operation_number == 1:
        10/0
    elif operation_number == 2:
        open("sidy.txt")
    else:
        "hello" + 42


def test_error_types():
    try :
        garden_operations(0):
    except ValueError as e:
        print(f"Caught ValueError: {e}")
