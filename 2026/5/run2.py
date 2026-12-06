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

q = [0]
nums = set()
buttons = inputs[0].split(' ')

while q:
    v = q.pop()
    for button in buttons:
        n = use_button(button, v)
        if n <= 9999 and n not in nums:
            q.append(n)
            nums.add(n)

print(nums)
print(sum(nums))

