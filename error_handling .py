def read_and_modify_file():
    # Ask the user for the filename
    input_filename = input("Enter the name of the file to read from: ")

    try:
        # Try opening the file
        with open("my.txt", 'r') as infile:
            content = infile.read()

        print(f"\n✅ File processed successfully!")

    except FileNotFoundError:
        print(f"❌ Error: The file '{input_filename}' was not found.")
    except PermissionError:
        print(f"❌ Error: Permission denied when trying to read '{input_filename}'.")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")

# Run the function
read_and_modify_file()

