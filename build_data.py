"""Run once: generate data, clean it and load the database."""
from modules.data_generator import generate
from modules.data_cleaning import clean
from database.database import load

if __name__ == "__main__":
    generate()
    data, log = clean()
    load(data, log)
    print(log.to_string(index=False))
