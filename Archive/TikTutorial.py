from TikTokApi import TikTokApi
import asyncio
import os
import json


ms_token = os.environ.get("ms_token", "7A9z-I_pyviUFSJ58oEvuB19dGRpo8l3JW8xjsp34HI5rVMoBT2QmBAyaO20_imVslQJQtmqR45VUpM49P9Fy9HzU1D1QL0F3El__-QzgXrKiC5UrsCWZ5GC4K1z2myQJa_j1ROvo2F2uuKCmcFRoGU=")  # set your own ms_token

async def trending_videos():
    async with TikTokApi() as api:
        await api.create_sessions(headless=False, ms_tokens=[ms_token], num_sessions=1, sleep_after=3)
        async for video in api.trending.videos(count=5):
            print(video)
            print(video.as_dict)
            # Writing the dictionary to a file
            with open("output.json", "w") as file:
                json.dump(video.as_dict, file)
            


if __name__ == "__main__":
    asyncio.run(trending_videos())