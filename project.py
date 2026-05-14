import os

# --- PART 1: Creating and Writing to a File ---
# Using 'with' is better because it closes the file automatically!
print("Step 1: Writing to Codingal.txt...")
with open('Codingal.txt', 'w') as file:
    file.write("Hi! I am Penguin and I am 1 yr old.\n")
    file.write("I love coding and learning new things.\n")
    file.write("Hi! I am Penguin and I am 1 yr old.") # Duplicate for later testing

# --- PART 2: Reading and Splitting into Words ---
print("\nStep 2: Splitting file into words...")
with open('Codingal.txt', 'r') as file:
    for line in file:
        words = line.split()
        print(words)

# --- PART 3: Eliminating Duplicate Lines ---
print("\nStep 3: Removing duplicate lines...")
lines_seen = set()
with open('Codingal.txt', 'r') as input_file, open('UpdatedFile.txt', 'w') as output_file:
    for line in input_file:
        if line not in lines_seen:
            output_file.write(line)
            lines_seen.add(line)
print("Duplicates removed. Check 'UpdatedFile.txt'.")

# --- PART 4: Checking Existence and Deleting ---
print("\nStep 4: Checking if 'New_File.txt' exists...")
# Create it first so we have something to check
with open('New_File.txt', 'w') as f:
    f.write("Temporary data")

if os.path.exists("New_File.txt"):
    print("File found! Deleting it now...")
    os.remove("New_File.txt")
else:
    print("The file does not exist.")

# --- PART 5: Merging Two Files ---
# Let's create a second dummy file to merge
with open('sample_doc.txt', 'w') as f:
    f.write("This is the second file content.")

print("\nStep 5: Merging 'Codingal.txt' and 'sample_doc.txt'...")
with open('Codingal.txt', 'r') as f1, open('sample_doc.txt', 'r') as f2:
    data1 = f1.read()
    data2 = f2.read()

with open('MergedFile.txt', 'w') as merged:
    merged.write(data1 + "\n" + data2)
print("Files merged into 'MergedFile.txt'.")