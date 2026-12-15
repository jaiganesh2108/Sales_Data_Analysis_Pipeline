from src.extract import extract_data
from src.transform import transform_data
from src.load import load_data

def run_pipeline():

    print("Starting Sales Data Pipeline...")

    raw_data = extract_data()
    clean_data = transform_data(raw_data)
    load_data(clean_data)

    print("Sales Data Pipeline Completed!")

if __name__ == "__main__":
    run_pipeline()