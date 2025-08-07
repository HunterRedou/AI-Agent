from functions.get_files_info import get_files_info
from functions.get_files_info import get_file_content
from functions.get_files_info import write_file


if __name__ == "__main__":
    
    
    print(write_file("calculator", "lorem.txt", "wait, this isn't lorem input"))
    print(write_file("calculator", "okg/morelorem.txt", "lorem ipsum dolor sit amet"))
    print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))