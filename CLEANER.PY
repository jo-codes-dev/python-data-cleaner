import csv

def read_data():
    data = []
    try:
        with open("simple.csv","r") as file:
            reader = csv.reader(file)
            for row in reader:
                data.append(row)
    except FileNotFoundError:
        print("File not found!")
    return data
def clean_data(data):
    cleaned = []
    for row in data:
        if row:
            cleaned.append([item.strip() for item in row])
    return cleaned

def remove_duplicates(data):
    unique = []
    seen = set()
    for row in data:
        row_tuple = tuple(row)
        if row_tuple not in seen:
            seen.add(row_tuple)
            unique.append(row)
    duplicates_removed = len(data) - len(unique)
    return unique, duplicates_removed

def write_clean_data(data):
    with open("cleaned_data.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(data)

def generate_report(total, duplicates, final):
    with open("report.txt", "w") as file:
        file.write(f"Total Records: {total}\n")
        file.write(f"Duplicates Removed: {duplicates}\n")
        file.write(f"Final Records : {final}\n")
def main():
    data = read_data()
    total = len(data)

    data = clean_data(data)
    unique_data, duplicates = remove_duplicates(data)

    write_clean_data(unique_data)
    generate_report(total, duplicates, len(unique_data))

    print("Data cleaning completed successfully!")
    


if __name__ == "__main__":
    main()