import pandas as pd
import numpy as np

# --- 1. Define filenames and vote range ---
input_filename = 'output.csv'
output_filename = 'data_with_votes.csv' 

min_votes = 200000
max_votes = 4000000 

try:
    # --- 2. Read your CSV file with the correct encoding ---
    # !! THIS IS THE LINE THAT'S FIXED
    df = pd.read_csv(input_filename, encoding='windows-1252')

    # --- 3. Generate Random Votes ---
    num_rows = len(df)
    random_votes = np.random.randint(min_votes, max_votes + 1, size=num_rows)

    # --- 4. Add the new column ---
    df['total_votes'] = random_votes

    # --- 5. Show the result and save ---
    print("Updated data with random 'total_votes' column:")
    print(df.to_string())

    # Save the updated DataFrame to a new file
    # We save as UTF-8 by default, which is good practice
    df.to_csv(output_filename, index=False)

    print(f"\nSuccessfully read from '{input_filename}' and saved new data to '{output_filename}'")

except FileNotFoundError:
    print(f"ERROR: The file '{input_filename}' was not found.")
except UnicodeDecodeError:
    print(f"ERROR: The encoding 'windows-1252' also failed.")
    print(f"Try changing it to 'latin1' instead. (e.g., encoding='latin1')")
except Exception as e:
    print(f"An error occurred: {e}")