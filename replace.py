#!/usr/bin/env python3

import re
from sys import argv

OLDLINK = re.compile('\\[(?P<Text>.*?)\\]\\(.*?TrueDoctor/ratatosk/wiki/(?P<Site>.*?)\\)')

def replaced(text, sub, start, end):
    return text[:start] + sub + text[end:]

def linkify(text):
    matches = re.finditer(OLDLINK, text)
    matches = sorted(matches, key=lambda match: match.start(0), reverse=True)
    for match in matches:
        sub = f'[[{match["Text"]}|{match["Site"]}]]'
        text = replaced(text, sub, match.start(0), match.end(0))
    # for match in matches:
    #     print(match[0])
    #     print(f'"{match["Text"]}"/"{match["Site"]}"')
    #  print(text)
    return text

if __name__ == '__main__':
    for path in argv[1:]:
        with open(path) as file:
            linkified = linkify(file.read())
        with open(path, 'w') as file:
            file.write(linkified)
