import ndjson
import os
import pandas as pd
import pprint

# Function to load and process each NDJSON file
def load_ndjson_files(folder_path, find_video):
    all_data = []
    
    # Iterate through each file in the folder
    for filename in os.listdir(folder_path):
        if filename.endswith(".ndjson"):
            if find_video:
                if "comments" not in filename:
                    file_path = os.path.join(folder_path, filename)
                    
                    # Open the NDJSON file and load its contents
                    with open(file_path, 'r') as f:
                        data = ndjson.load(f)
                        all_data.extend(data)
            else:
                if "comments" in filename:
                    file_path = os.path.join(folder_path, filename)
                    
                    # Open the NDJSON file and load its contents
                    with open(file_path, 'r') as f:
                        data = ndjson.load(f)
                        all_data.extend(data)
    
    return all_data

Chinese_pangolin_data_video = load_ndjson_files('Tony_Zeeschuimer_Data/穿山甲', True)
Chinese_pangolin_data_comments = load_ndjson_files('Tony_Zeeschuimer_Data/穿山甲', False)

Malay_pangolin_data_video = load_ndjson_files('Tony_Zeeschuimer_Data/Tenggiling', True)
Malay_pangolin_data_comments = load_ndjson_files('Tony_Zeeschuimer_Data/Tenggiling', False)

print(f"Loaded {len(Chinese_pangolin_data_video)} Chinese pangolin video files.")
print(f"Loaded {len(Chinese_pangolin_data_comments)} Chinese pangolin comments files.")
print(f"Loaded {len(Malay_pangolin_data_video)} Malay pangolin video files.")
print(f"Loaded {len(Malay_pangolin_data_comments)} Malay pangolin comments files.")

with open('raw_Chinese_pangolin_data_comments.txt', 'w') as f:
    pprint.pprint(Chinese_pangolin_data_comments, indent=2, stream=f)

with open('raw_Chinese_pangolin_data_video.txt', 'w') as f:
    pprint.pprint(Chinese_pangolin_data_video, indent=2, stream=f)



#Separate dataframe for comments and video data 
#In each dataframe, there is a column for which language we searched pangolin in 



df_comments = pd.DataFrame(columns=['language', 'comment', 'source_video_url'])

for i in range(len(Chinese_pangolin_data_comments)):
    comment = Chinese_pangolin_data_comments[i]['data']['text']
    url = Chinese_pangolin_data_comments[i]['source_platform_url']
    
    new_row = pd.DataFrame({'language': ["Chinese"], 'comment': [comment], 'source_video_url': [url]})
    df_comments = pd.concat([df_comments, new_row], ignore_index=True)

    # print (comment)
    # print (url)

for i in range(len(Malay_pangolin_data_comments)):
    comment = Malay_pangolin_data_comments[i]['data']['text']
    url = Malay_pangolin_data_comments[i]['source_platform_url']
    
    new_row = pd.DataFrame({'language': ["Malay"], 'comment': [comment], 'source_video_url': [url]})
    df_comments = pd.concat([df_comments, new_row], ignore_index=True)

    # print (comment)
    # print (url)

df_videos = pd.DataFrame(columns=['language', 'description', 'source_video_url'])

for i in range(len(Chinese_pangolin_data_video)):
    desc = Chinese_pangolin_data_video[i]['data']['desc']
    url = Chinese_pangolin_data_video[i]['source_platform_url']
    
    new_row = pd.DataFrame({'language': ["Chinese"], 'description': [desc], 'source_video_url': [url]})
    df_videos = pd.concat([df_videos, new_row], ignore_index=True)

    # print (desc)
    # print (url)

for i in range(len(Malay_pangolin_data_video)):
    desc = Malay_pangolin_data_video[i]['data']['desc']
    url = Malay_pangolin_data_video[i]['source_platform_url']
    
    new_row = pd.DataFrame({'language': ["Malay"], 'description': [desc], 'source_video_url': [url]})
    df_videos = pd.concat([df_videos, new_row], ignore_index=True)

    # print (desc)
    # print (url)

print(df_comments)
print("-"*50)
print(df_videos)