# Exercise 4: CSV Parser


def parse_csv(csv_text):
    """Parse CSV string into list of dicts.
    First line = headers."""
    lines = csv_text.strip().split("\n")
    if not lines:
        return []

    headers = lines[0].split(",")
    headers = [h.strip() for h in headers]

    result = []
    for line in lines[1:]:
        values = line.split(",")
        values = [v.strip() for v in values]
        row = dict(zip(headers, values))
        result.append(row)
    return result


# Test
data = """name,age,city
Alice,30,NYC
Bob,25,LA
Charlie,35,Chicago"""

records = parse_csv(data)
for record in records:
    print(record)

# {'name': 'Alice', 'age': '30', ...}
# {'name': 'Bob', 'age': '25', ...}
# {'name': 'Charlie', 'age': '35', ...}
