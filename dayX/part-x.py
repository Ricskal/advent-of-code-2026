## imports ##
from pathlib import Path

## variables ##
EXPECTED_TEST_OUTPUT_PART_1 = None
EXPECTED_TEST_OUTPUT_PART_2 = None
HERE = Path(__file__).parent

## Methods ##
def parse_input(file_path):
    parsed_file = []
    with open(file_path, 'r') as file:
        for line in file:
            parsed_file.append(line.rstrip('\n'))
    return parsed_file

def solve_part_1(program):
    raise NotImplementedError('Implement part 1')

def solve_part_2(program):
    raise NotImplementedError('Implement part 2')

## Main method ##
if __name__ == "__main__":
    program = parse_input(HERE / "input.txt")
    # program = parse_input(HERE / "input-test.txt")
    score_part_1 = solve_part_1(program)
    score_part_2 = solve_part_2(program)
    print(f'Answer part 1: {score_part_1}')
    print(f'Answer part 2: {score_part_2}')