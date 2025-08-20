# Python script to process input.txt and save results to output.txt

def process_file():
    try:
        # Step 1: Read the contents of input.txt
        with open("input.txt", "r") as infile:
            contents = infile.read()

        # Step 2: Count the number of words
        word_count = len(contents.split())

        # Step 3: Convert all text to uppercase
        processed_text = contents.upper()

        # Step 4: Write processed text and word count to output.txt
        with open("output.txt", "w") as outfile:
            outfile.write("----- PROCESSED TEXT -----\n")
            outfile.write(processed_text + "\n\n")
            outfile.write("----- WORD COUNT -----\n")
            outfile.write(f"Total words: {word_count}\n")

        print("Processing complete. Check output.txt for results.")
    except Exception as e:
        print(f"An error occurred: {e}")

 # Success message
        print("✅ Success! The file 'output.txt' has been created with processed text and word count.")

    except FileNotFoundError:
        print(f"❌ Error: The file 'input.txt' does not exist.")
    except PermissionError:
        print(f"❌ Error: You don’t have permission to read 'input.txt'.")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")
       
# Run the function
if __name__ == "__main__":
    process_file()



