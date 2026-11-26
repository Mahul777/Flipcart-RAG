# utilis\custom_expection_3.py
#---------------------------
import sys

class CustomException(Exception):
    # function to initialize the exception
    def __init__(self, message: str, error_detail: Exception = None): # it will take the message and error detail
        self.error_message = self.get_detailed_error_message(message, error_detail) # it will return the detailed error message
        super().__init__(self.error_message) # it will call the parent class constructor
    
    # function to get the detailed error message
    @staticmethod
    def get_detailed_error_message(message, error_detail):
        _, _, exc_tb = sys.exc_info() # it will give the exception information
        file_name = exc_tb.tb_frame.f_code.co_filename if exc_tb else "Unknown File" # it will give the file name where the exception occurred
        line_number = exc_tb.tb_lineno if exc_tb else "Unknown Line" # it will give the line number where the exception occurred
        return f"{message} | Error: {error_detail} | File: {file_name} | Line: {line_number}" # it will return the detailed error message
    
    # function to return the error message
    def __str__(self):
        return self.error_message # it will return the error message