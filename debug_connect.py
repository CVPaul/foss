from utils.wifi import connect
try:
    print("Calling connect()...")
    res = connect()
    print(f"Result: {res}")
except Exception as e:
    import sys
    sys.print_exception(e)
