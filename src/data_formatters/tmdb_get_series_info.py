import requests
import configparser
import pdb

config = configparser.ConfigParser()
config.read("creds.ini")

token = config["auth"]["api_key"]

series_id = int(input("Series ID: "))

series_url = f"https://api.themoviedb.org/3/tv/{series_id}"
#season_url = f"https://api.themoviedb.org/3/tv/{series_id}/season/{season}?language=en-US"
episode_group_url = f"https://api.themoviedb.org/3/tv/{series_id}/episode_groups"

headers = {
    "accept": "application/json",
    "Authorization": f"Bearer {token}"
}

series_response = requests.get(series_url, headers=headers)
#season_response = requests.get(season_url, headers=headers)
episode_group_response = requests.get(episode_group_url, headers=headers)


series_info = series_response.json()
#season_info = season_response.json()
episode_group_info = episode_group_response.json()
#episode_info = season_info["episodes"]

series_name = series_info["name"].replace("!", "").replace("/", "")



for i in range(0, len(episode_group_info['results'])):
    print(f"{i}:{episode_group_info['results'][i]['name']}")

selection = int(input(":"))

episode_list_url = f"https://api.themoviedb.org/3/tv/episode_group/{episode_group_info['results'][selection]['id']}"

response = requests.get(episode_list_url, headers=headers)
episode_list_info = response.json()

file_name_list = []
runtime = 0

file_name = ""

ep1 = None

for season in episode_list_info['groups']:
    for episode in season['episodes']:
        # single episode case
        if episode['runtime'] > 15:
            file_name = f"{series_name} S{episode["season_number"]:02d}E{episode['episode_number']:02d} {episode['name']}"
            runtime = episode['runtime']
        # start of two episode block
        elif episode['runtime'] < 15 and runtime == 0:
            ep1 = episode
            runtime = episode['runtime']
        # second of two episod block
        elif episode['runtime'] < 15 and runtime > 0:
            file_name = f"{series_name} S{episode["season_number"]:02d}E{ep1['episode_number']:02d}-E{episode['episode_number']:02d} {ep1['name']} _ {episode['name']}"
            runtime = runtime + episode['runtime']
        if runtime > 20:
            runtime = 0
            file_name_list.append(file_name)

for name in file_name_list:
    print(name)

#pdb.set_trace()
