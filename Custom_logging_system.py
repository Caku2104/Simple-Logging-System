from datetime import datetime

class Logger:
    
    def __init__(self, file_logged_in, filename="logs.txt"):
        self.filename = filename
        self.file_logged_in = file_logged_in

    def log(self, message):
        timestamp = datetime.now().strftime("[%Y-%m-%d %H:%M:%S]")
        display = f"{timestamp} -> {message}"

        if self.file_logged_in:
            with open(self.filename, "a") as file:
                file.write(display + "\n")
        else:
            print(display)

def log_function(logger):
    def decorator(func):
        def wrapper(*args, **kwargs):
            logger.log(f"The function {func.__name__} called with arguments:{args} and keyword arguments:{kwargs} .")
            result = func(*args, **kwargs)
            logger.log(f"The function {func.__name__} returned the result as {result}.")
            if logger.file_logged_in:
                print("The log is successfully written to the file.")
            return result
        return wrapper
    return decorator



if __name__ == '__main__':
    
    logger = Logger(file_logged_in=True)

    @log_function(logger)
    def Multiplication(a, b):
        return a * b

    Multiplication(4, 6)