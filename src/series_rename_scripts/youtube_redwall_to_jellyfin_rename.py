import os
import re

# Define the directory containing your files ('.' means the current folder)
DIRECTORY = r'\\BucketoBits\Media\Video\Shows\Redwall (1999)\Season 3' 

# The Redwall TV series has 13 episodes per season
EPISODES_PER_SEASON = 13

# Regex to capture: Show Title, Episode Number, Title, and Extension
# Matches: "Redwall ｜ Episode 21： Feathered Friends And Foes ｜ Full Episode [Rbj0Dx-8qEk].webm"
pattern = re.compile(
    r"^(?P<show>.*?) ｜ Episode (?P<ep_num>\d+)： (?P<title>.*?) ｜ Full Episode \[[A-Za-z0-9_-]+\](?P<ext>\.[a-zA-Z0-9]+)$"
)

def get_season_episode(absolute_ep):
    """Converts a sequential episode number into SXXEXX format based on 13 eps/season."""
    season = ((absolute_ep - 1) // EPISODES_PER_SEASON) + 1
    episode = ((absolute_ep - 1) % EPISODES_PER_SEASON) + 1
    return f"S{season:02d}E{episode:02d}"

def batch_rename():
    print("Scanning files...")
    count = 0
    
    for filename in os.listdir(DIRECTORY):
        match = pattern.match(filename)
        if match:
            # Extract parts from the regex group matches
            show = match.group('show').strip()
            absolute_ep = int(match.group('ep_num'))
            title = match.group('title').strip()
            ext = match.group('ext')
            
            # Format the new season/episode string
            s_e_format = get_season_episode(absolute_ep)
            
            # Construct the new filename
            new_filename = f"{show} {s_e_format} {title}{ext}"
            
            # Formulate full file paths
            old_path = os.path.join(DIRECTORY, filename)
            new_path = os.path.join(DIRECTORY, new_filename)
            
            # Rename the file
            os.rename(old_path, new_path)
            print(f"Renamed: '{filename}' -> '{new_filename}'")
            count += 1
            
    print(f"\nDone! Successfully renamed {count} files.")

if __name__ == "__main__":
    batch_rename()
