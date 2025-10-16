# Read names from a file and count occurrences
filename = "names.txt"

# Create an empty dictionary to store counts
name_counts = {}

# Open the file and read lines
with open(filename, "r", encoding="utf-8") as file:
    for line in file:
        name = line.strip()
        if name:
            if name in name_counts:
                name_counts[name] += 1
            else:
                name_counts[name] = 1    

# Print the counts
print("Name counts in the file:")
for name, count in name_counts.items():
    print(f"{name}: {count}")                