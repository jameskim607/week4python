# step1_read_write.py

def read_and_write_file():
    try:
        file = open("input.txt", "r")
        content = file.read()
        file.close()

        # Modify the content
        modified_content = content.upper()

        file = open("output.txt", "w")
        file.write(modified_content)
        file.close()

        print("File read and modified content written to 'output.txt'")

    except Exception as e:
        print(f"Error: {e}")

read_and_write_file()
