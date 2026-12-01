import pandas as pd

def load_data():
    data = pd.read_csv("data/SPX.csv")
    data = data.sort_values("Date")
    return data

if __name__ == "__main__":
    data = load_data()
    print(data.head())
    print("Total records:", len(data))