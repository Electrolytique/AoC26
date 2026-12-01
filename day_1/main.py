"""
Filename: main.py
Author: Jason Collins
Date: 2026-12-01
Version: 1.0
Description:
    Takes a list of integers, finds the three most common and returns the
    result of multiplying the three together
License: MIT License
Contact: jasonpcollins@protonmail.com
Dependencies: sys
"""
import sys
from pathlib import Path

try:
    if len(sys.argv) == 3:

        if Path(sys.argv[1]).exists():
            File = str(sys.argv[1])
        else:
            raise (ValueError
                   ("Command must be 'main.py [input file] top' or 'main.py "
                    f"[input file] bottom'.\n{str(sys.argv[1])} does not exist"))
        if str(sys.argv[2]) == "top": Reverse_order = True
        elif str(sys.argv[2]) == "bottom": Reverse_order = False
        else:
            raise (ValueError
                   ("Command must be 'main.py [input file] top' or 'main.py "
                    "[input file] bottom'"))
    else: raise (ValueError
                 ("Command must be 'main.py [input file] top' or 'main.py "
                  "[input file] bottom'"))
except ValueError as e:
    print(e)
    sys.exit(1)



def txt_to_list(file_content) -> list[int]:
    i = 0
    str_num = ""
    ids: list[int] = []
    for char in file_content:
        if char == "\n":
            ids.append(int(str_num))
            str_num = ""
        else:
            str_num += char
        i += 1
    return ids

def count_ids(ids:list[int]) -> dict[int, int]:
    id_count:dict[int, int] = {}
    for this_id in ids:
        if this_id in id_count:
            id_count[this_id] += 1
        else:
            id_count[this_id] = 1
    return id_count

def main():
    file = open(File, "r")
    content = file.read()
    id_list: list[int] = txt_to_list(content)
    file.close()

    ids_count = count_ids(id_list)
    sorted_ids_count = sorted(ids_count.items(), key=lambda item: item[1], reverse=Reverse_order)
    print(sorted_ids_count[0][0] * sorted_ids_count[1][0] * sorted_ids_count[2][0])

main()