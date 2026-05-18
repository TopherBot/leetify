#!/usr/bin/env python3
import sys

def to_leet(text):
    mapping = {
        'a': '4', 'A': '4',
        'e': '3', 'E': '3',
        'i': '1', 'I': '1',
        'o': '0', 'O': '0',
        't': '7', 'T': '7',
        's': '5', 'S': '5',
        'b': '8', 'B': '8',
        'g': '6', 'G': '6',
        'z': '2', 'Z': '2'
    }
    return ''.join(mapping.get(ch, ch) for ch in text)

if __name__ == '__main__':
    # If data is piped in, read from stdin; otherwise use CLI args.
    if not sys.stdin.isatty():
        input_text = sys.stdin.read().strip()
    else:
        input_text = ' '.join(sys.argv[1:])
    if not input_text:
        sys.stderr.write('Usage: leetify.py <text> or pipe text into it\n')
        sys.exit(1)
    print(to_leet(input_text))
