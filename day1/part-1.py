## imports ##
import os

## variables ##
expectedTestOutputPart1 = 186276
expectedTestOutputPart2 = 0

## Methods ##
def get_input_files():
    current_file_path = os.path.abspath(__file__)
    current_folder_path = os.path.dirname(current_file_path)
    file_paths = {
        'input': current_folder_path + '\\input.txt',
        'inputTest': current_folder_path + '\\inputTest.txt',
    }
    return file_paths

def parse_input_file(file_path):
    file_list = []
    with open(file_path, 'r') as file:
        for line in file:
            file_list.append(line.strip())
    return file_list

def count_container_ids(parsed_file):
    counted_container_ids_dict = {}
    for id in parsed_file:
        if id in counted_container_ids_dict:
            counted_container_ids_dict[id] = counted_container_ids_dict[id] + 1
        else:
            counted_container_ids_dict[id] = 1
    return counted_container_ids_dict

def calculate_score(counted_container_ids_dict):
    top_three = sorted(counted_container_ids_dict, key=counted_container_ids_dict.get, reverse=True)[:3]
    first_id, second_id, third_id = top_three
    return int(first_id) * int(second_id) * int(third_id)

## Main method ##
if __name__ == "__main__":
    file_paths = get_input_files()
    file_path = file_paths['input']
    # file_path = file_paths['inputTest'] #debug
    print(file_path) 
    parsed_file = parse_input_file(file_path)
    print(parsed_file)
    count_container_ids = count_container_ids(parsed_file)
    score = calculate_score(count_container_ids)
    print(score)
    