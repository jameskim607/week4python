# step2_read_write_with_errors.py

def read_and_write_file():
    filename = input("Enter the filename to read: ")

    try:
        # Read file 
        file = open(filename, "r")
        content = file.read()
        file.close()
        print("File read successfully!")

        # Modify content (example: uppercase)
        modified_content = content.upper()

        #  Write to new file
        output_file = "modified_" + filename
        file = open(output_file, "w")
        file.write(modified_content)
        file.close()

        print(f"Modified content saved as '{output_file}'")

    except FileNotFoundError:
        print(f"Error: The file '{filename}' does not exist.")
    except PermissionError:
        print(f"Error: You don't have permission to read '{filename}'.")
    except Exception as e:
        print(f"Unexpected error: {e}")

read_and_write_file()
