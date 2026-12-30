import sys

w = int(sys.stdin.read())
# Два чётных положительных куска существуют, если w чётно и w > 2: например, 2 и w - 2.
print("YES" if w % 2 == 0 and w > 2 else "NO")
