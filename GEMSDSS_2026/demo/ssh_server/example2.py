import sys

def server_function1():
    print("python func test3")

def server_function2(p1):
    print(f"param test3 : {p1}")

if __name__ == '__main__':
    if len(sys.argv) > 1:
        server_function2(sys.argv[1])
    else:
        server_function1()