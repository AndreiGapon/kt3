def array_diff(a: list, b: list) -> list:
    result = []
    for item in a:
        if item not in b:
            result.append(item)
    return result

def sum_pairs(nums: list, sum: int) -> list:
    check = set()
    for num in nums:
        complement = sum - num
        if complement in check:
            return [complement, num]
        check.add(num)
    return None


def remove_duplicate_ids(obj: dict) -> dict:
    sort_keys = sorted(obj.keys(), key=int, reverse=True)
    used_char = set()
    result = {}
    for key in (sort_keys):
        unique_char = []
        for char in obj[key]:
            if char not in used_char and char not in unique_char:
                unique_char.append(char)
                used_char.add(char)
        result[key] = unique_char
    return result

# В данной функции определите самостоятельно, что она принимает, а что возвращает
def lazy(num):
    def decorator(func):
        count = 0
        def wrapper(*args, **kwargs):
            nonlocal count
            count += 1
            if num > 0:
                if (count - 1) % num == 0:
                    return func(*args, **kwargs)
                else:
                    return None
            elif num < 0:
                m = -num
                if count % m == 0:
                    return None
                else:
                    return func(*args, **kwargs)
        return wrapper
    return decorator
