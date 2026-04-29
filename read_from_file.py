from utils import clean_my_list
import random

def read_data(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        data = clean_my_list(f.readlines())
        return data


def get_random_item(data_list):
    return random.choice(data_list)

