from datetime import datetime
import os


def generate_log(data):
    # Check that the input is a list
    if not isinstance(data, list):
        raise ValueError("Input must be a list")

    # Generate a filename using today's date
    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    # Write each entry into the file
    with open(filename, "w") as file:
        for entry in data:
            file.write(f"{entry}\n")

    # Print a confirmation message
    print(f"Log written to {filename}")

    return filename
