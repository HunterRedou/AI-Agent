from functions.run_python import run_python


def test():
    
    
    print(run_python("calculator", "main.py"))
    print(run_python("calculator", "main.py", ["3 + 5"]))
    print(run_python("calculator", "tests.py"))
    print(run_python("calculator", "../main.py"))
    print(run_python("calculator", "nonexistent.py"))
    
if __name__ == "__main__":
    test()