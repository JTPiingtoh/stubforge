from functools import wraps

def monitor(func):
    @wraps(func)
    def inner(*args, **kwargs):
        print(f"Fnction {func.__name__} has been monitored")
        result = func(*args)

        result = result * 2
        return result
    return inner