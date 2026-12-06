import sys
import re
inputs = [line.strip() for line in sys.stdin]


def use_button(button: str, cur):
    append = re.match(r'\[(\d)\]', button)
    if append:
        if not cur:
            return int(append.group(1))
        else:
            return cur * 10 + int(append.group(1))
    multi = re.match(r'\[\*(\d)\]', button)
    if multi:
        return cur * int(multi.group(1))
    div = re.match(r'\[\/(\d)\]', button)
    if div:
        return cur // int(div.group(1))
    replace = re.match(r'\[(\d)\-\>(\d)\]', button)
    if replace:
        return int(str(cur).replace(replace.group(1), replace.group(2)))
    if button == '[oct]':
        return int(f"{cur:o}")
    if button == '[bksp]':
        return cur // 10

def search(cur, depth, buttons):
    if depth == 3:
        return [cur]
    nums = set()
    for button in buttons:
        nums.update(search(use_button(button, cur), depth+1, buttons))
    return nums
    
buttons = inputs[0].split(' ')
nums = search(0, 0, buttons)
print(nums)
print(sum(nums))

