user_input = input("Please enter some text: ")
with open('output.txt', 'w') as file:
    file.write(user_input + '\n')
additional_data = input("Enter additional information to append to the file: ")
with open('output.txt', 'a') as file:
    file.write(additional_data + '\n')
try:
    with open('output.txt', 'r') as file:
        print("\nFinal content of the file:")
        for line in file:
            print(line.strip())
except FileNotFoundError:
    print("Error: The file 'output.txt' does not exist.")
