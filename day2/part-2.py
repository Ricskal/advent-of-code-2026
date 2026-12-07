## imports ##
import os
from pathlib import Path

## variables ##
EXPECTED_TEST_OUTPUT_PART_1 = {'roygbv':11, 'vbgyor':30, 'vvvvvv':35}
EXPECTED_TEST_OUTPUT_PART_2 = {'vrvbvg':33, 'groovyyoyo':55, 'roygbvroygbvroygbv':103}
HERE = Path(__file__).parent
WAYPOINTS = list('roygbv')
ORDER = {'r':0, 'o':5, 'y':4, 'g':3, 'b':2, 'v':1}

## Methods ##
def parse_input(file_path):
    parsed_file = []
    with open(file_path, 'r') as file: 
        for line in file: parsed_file = list(line)
    return parsed_file

def solve(program, WAYPOINTS):
    score = 0
    start_point_index = 0
    for instruction in program:
        second_point_index = WAYPOINTS.index(instruction)
        if start_point_index < second_point_index: 
            diff = abs(start_point_index - second_point_index)
        else: 
            diff = abs((start_point_index - second_point_index) -6)
        start_point_index = second_point_index
        score += diff
    return score
        
## Main method ##
if __name__ == "__main__":
    program = parse_input(HERE / "input.txt")
    score_part_1 = solve(program, WAYPOINTS)
    refactored_program = sorted(program, key=ORDER.get)
    score_part_2 = solve(refactored_program, WAYPOINTS)
    print(f'Answer part 1: {score_part_1}')
    print(f'Answer part 2: {score_part_2}')