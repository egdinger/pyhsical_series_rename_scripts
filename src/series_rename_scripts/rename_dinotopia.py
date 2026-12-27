import os

#Dinotopia order on disc

Disc_1 = [
"S1E1 Marooned",
"S1E2 Making Good",
"S1E3 Handful of Dust",
"S1E8 Le Sage",
"S1E9 Car Wars"
]

Disc_2 = [
"S1E5 The Matriarch",
"S1E7 Night of the Wartosa",
"S1E6 The Big Fight",
"S1E4 Contact",
"S1E10 Lost & Found",
]

Disc_3 = [
"S1E11 The Cure Part 1",
"S1E12 The Cure Part 2",
"S1E13 Crossroads",
]

master_list = [Disc_1, Disc_2, Disc_3]

path = "/home/eric/DINOTOPIA{number}"

for i in range(0, 4):
    folder_path = path.format(number=i)
    ep_list = master_list[i-1]
    if os.path.exists(folder_path):
    # Loop through all files in the directory
        for count, filename in enumerate(os.listdir(folder_path)):
            # Get the file extension
            file_extension = os.path.splitext(filename)[1]

            # Create a new name (e.g., file_0.jpg, file_1.jpg)
            new_name = f"Dinotopia {ep_list[count]}{file_extension}"
            print(new_name)

            # Get full old and new paths
            old_path = os.path.join(folder_path, filename)
            new_path = os.path.join(folder_path, new_name)

            # Rename the file (only if it is a file, not a subfolder)
            if os.path.isfile(old_path):
                os.rename(old_path, new_path)
                pass

        print("All files have been renamed successfully!")
    else:
        print("The specified folder does not exist.")
