from pathlib import Path
import re
import pdb

#dir = "smb://Eric@bucketobits.local/Media/Video/Shows/Chip and Dale Rescue Rangers (1989)/"
dir = r"\\BucketoBits\Media\Video\Shows\Chip and Dale Rescue Rangers (1989)"

folder_name = "Chip \'n Dale Rescue Rangers- The Series (Disc {number})"

season_1_episode_names = [
    "S1E01 Piratsy Under the Seas",
    "S1E02 Catteries Not Included",
    "S1E03 Dale Beside Himself",
    "S1E04 Flash the Wonder Dog",
    "S1E05 Out to Launch",
    "S1E06 Kiwi's Big Adventure",
    "S1E07 Adventures in Squirrelsitting",
    "S1E08 Pound of the Baskervilles",
    "S1E09 Risky Beesness",
    "S1E10 Three Men and a Booby",
    "S1E11 The Carpetsnaggers",
    "S1E12 Bearing Up Baby",
    "S1E13 Parental Discretion Retired"
    ]

season_2_episode_names = [
    "S2E01 Rescue Rangers to the Rescue Part 1",
    "S2E02 Rescue Rangers to the Rescue Part 2",
    "S2E03 Rescue Rangers to the Rescue Part 3",
    "S2E04 Rescue Rangers to the Rescue Part 4",
    "S2E05 Rescue Rangers to the Rescue Part 5",
    "S2E06 A Lad in a Lamp",
    "S2E07 The Luck Stops Here",
    "S2E08 Battle of the Bulge",
    "S2E09 Ghost of a Chance",
    "S2E10 An Elephant Never Suspects",
    "S2E11 Fake Me to Your Leader",
    "S2E12 Last Train to Cashville",
    "S2E13 A Case of Stage Blight",
    "S2E14 The Case of the Cola Cult",
    "S2E15 Throw Mummy from the Train",
    "S2E16 A Wolf in Cheap Clothing",
    "S2E17 Robocat",
    "S2E18 Does Pavlov Ring a Bell",
    "S2E19 Prehysterical Pet",
    "S2E20 A Creep in the Deep",
    "S2E21 Normie's Science Project",
    "S2E22 Seer No Evil",
    "S2E23 Chipwrecked Shipmunks",
    "S2E24 When Mice Were Men",
    "S2E25 Chocolate Chips",
    "S2E26 The Last Leprechaun",
    "S2E27 Weather or Not",
    "S2E28 One-Upsman-Chip",
    "S2E29 Shell Shocked",
    "S2E30 Love is a Many Splintered Thing",
    "S2E31 Song of the Night 'n Dale",
    "S2E32 Double 'O Chipmunk",
    "S2E33 Gadget Goes Hawaiian",
    "S2E34 It's a Bird, It's Insane, It's Dale!",
    "S2E35 Short Order Crooks",
    "S2E36 Mind Your Cheese and Q's",
    "S2E37 Out of Scale",
    "S2E38 Dirty Rotten Diapers",
    "S2E39 Good Times, Bat Times",
    "S2E40 Pie in the Sky",
    "S2E41 Le Purrfect Crime",
    "S2E42 When You Fish Upon a Star",
    "S2E43 Rest Home Rangers",
    "S2E44 A Lean on the Property",
    "S2E45 The Pied Piper Power Play",
    "S2E46 Gorilla My Dreams",
    "S2E47 The S.S. Drainpipe"
    ]

season_3_episode_names = [
    "S3E1 Zipper Come Home",
    "S3E2 Puffed Rangers",
    "S3E3 A Fly in the Ointment",
    "S3E4 A Chorus Crime",
    "S3E5 They Shoot Dogs, Don't They"
    ]
    
all_episodes = season_1_episode_names + season_2_episode_names + season_3_episode_names

disc_episode_mapping = [
# disc 1 skipping for now since I hand renamed it
["Catteries Not Included",
"Three Men and a Booby",
"The Carpetsnaggers",
"Piratsy Under the Seas",
"Adventures in Squirrelsitting",
"Flash the Wonder Dog",
"Pound of the Baskervilles",
"Parental Discretion Retired",
"Risky Beesness",
"Bearing Up Baby",
"Out to Launch"
],
# disc 2
["Dale Beside Himself",
 "Kiwi's Big Adventure",
 "A Lad in a Lamp",
 "Battle of the Bulge",
 "Normie's Science Project",
 "Ghost of a Chance",
 "An Elephant Never Suspects",
 "A Case of Stage Blight",
 "The Luck Stops Here",
 "Fake Me to Your Leader",
 "Last Train to Cashville"
 ],
# disc 3
["The Case of the Cola Cult",
"Throw Mummy from the Train",
"A Wolf in Cheap Clothing",
"Prehysterical Pet",
"Robocat",
"Does Pavlov Ring a Bell",
"A Creep in the Deep",
"Seer No Evil",
"Chocolate Chips",
"The S.S. Drainpipe",
"Chipwrecked Shipmunks"
],
# disc 4
["The Last Leprechaun",
"Double 'O Chipmunk",
"Song of the Night 'n Dale",
"Love is a Many Splintered Thing",
"Weather or Not",
"Out of Scale",
"Gadget Goes Hawaiian",
"Rescue Rangers to the Rescue Part 1",
"Rescue Rangers to the Rescue Part 2",
"Rescue Rangers to the Rescue Part 3",
"Rescue Rangers to the Rescue Part 4",
"Rescue Rangers to the Rescue Part 5",
 ],
# disc 5
["Good Times, Bat Times",
"Short Order Crooks",
"When Mice Were Men",
"It's a Bird, It's Insane, It's Dale!",
"They Shoot Dogs, Don't They",
"One-Upsman-Chip",
"Zipper Come Home",
"Shell Shocked",
"Puffed Rangers",
"A Fly in the Ointment"
],
# disc 6
["Dirty Rotten Diapers",
"Mind Your Cheese and Q's",
"Pie in the Sky",
"A Chorus Crime",
"Le Purrfect Crime",
"When You Fish Upon a Star",
"A Lean on the Property",
"Rest Home Rangers",
"The Pied Piper Power Play",
"Gorilla My Dreams"
],
]

def get_files_in_folder(folder_path):
    files = []
    dir_path = Path(folder_path)
    for file_name in dir_path.iterdir():
        files.append(file_name)

    return files

#skip disc 1, I've already started renameing the episodes by hand
file_list = []
for i in range(2, 7):
    print(folder_name.format(number=i))
    directory_path = Path(dir)
    file_list.append(get_files_in_folder(directory_path.joinpath(folder_name.format(number=i))))

print(file_list)
num_ep = 0
for i in file_list:
    num_ep = num_ep + len(i)

print(num_ep)

pattern = re.compile (r"^(?P<show>.*?)- The Series \(Disc (?P<disc_num>\d+)\)_(?P<track_num>t\d+)(?P<ext>\.[a-zA-Z0-9]+)$")



for disc in file_list:
    print(f"==================================================")
    for file in disc:
        #pdb.set_trace()
        match = pattern.match(file.name)
		
        show = match.group("show").strip()
        disc_num = match.group("disc_num").strip()
        track_num = match.group("track_num").strip()
        ext = match.group("ext").strip()

        try:
            episode_name = disc_episode_mapping[int(disc_num)-1][int(track_num[1:], 10)]
        
            #should only ever have 1 match
            title = [episode_string for episode_string in all_episodes if episode_name in episode_string][0]
        except IndexError:
            print(f"{file.name} error")
            pdb.set_trace()
		
        print(f"{show} {title}{ext}")
	
pass
