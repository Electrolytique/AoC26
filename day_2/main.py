"""
Filename: main.py
Author: Jason Collins
Date: 2026-12-02
Version: 1.0
Description:
    Takes an input of letters 'r', 'o', 'y', 'g', 'b' and 'v' which represent
    sequential points on a path (in that order, repeating) and calculates the
    distances between each of them, then output the total of all combined
License: MIT License
Contact: jasonpcollins@protonmail.com
Dependencies: sys
"""
import sys
from pathlib import Path
from collections import Counter

try:
    if len(sys.argv) == 2:

        if Path(sys.argv[1]).exists():
            File = str(sys.argv[1])
        else:
            raise (ValueError
                   ("Command must be 'main.py [input file]'.\n"
                    "{str(sys.argv[1])} does not exist"))
    else: raise (ValueError
                 ("Command must be 'main.py [input file]'"))
except ValueError as e:
    print(e)
    sys.exit(1)

def letter_to_number(letter: str) -> int:
    match letter:
        case 'r':
            return int(1)
        case 'o':
            return int(2)
        case 'y':
            return int(3)
        case 'g':
            return int(4)
        case 'b':
            return int(5)
        case 'v':
            return int(6)
        case _:
            raise ValueError(f"Invalid instruction: {letter}")

def find_distance(u: str, v:str) -> int:
    u_val: int = letter_to_number(u)
    v_val: int = letter_to_number(v)

    distance_out: int = v_val - u_val
    if distance_out <= 0:
        distance_out = 6 + distance_out

    return distance_out

def total_distance(instructions: str):
    distance: int = find_distance('r', instructions[0])
    for i in range(1, len(instructions)):
        distance += find_distance(instructions[i - 1], instructions[i])
    return distance

def sort_directions(content):
    sorted_content = sorted(content, key=letter_to_number, reverse=True)
    sorted_content = ''.join(sorted_content)
    new_sorted_content = ""
    rs = ""
    for letter in sorted_content:
        if letter == 'r':
            rs += 'r'
        else:
            new_sorted_content += letter
    new_sorted_content = rs + new_sorted_content
    return new_sorted_content

def main():
    file = open(File, "r")
    content: str = file.read().rstrip("\n")
    file.close()

    print(total_distance(content))

    new_sorted_content = sort_directions(content)

    print(total_distance(new_sorted_content))

main()