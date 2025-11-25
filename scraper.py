import requests
import re
import csv
import json
from datetime import datetime

def scrape_tiktok(link):
#run the script
    print("Hi, trying to get number of subs")
    try:
        r = requests.get(link)
        print("request created, getting number of subs")
        txt = r.text
        pattern = r'<script id="__UNIVERSAL_DATA_FOR_REHYDRATION__" type="application/json">(.*?)</script>'
        x = re.search(pattern, txt)
        if x:
            print("HTML found, digging deeper...")
            htmlGarbage = x.group(1)
            data_dict = json.loads(htmlGarbage)
            stats = data_dict['__DEFAULT_SCOPE__']['webapp.user-detail']['userInfo']['stats']
            followers, following, likes, _ , videos, _, _ = stats.values()
            print(f"{'Followers:':<15} {followers}\n{'Following:':<15} {following}\n{'Likes:':<15} {likes}\n{'Videos:':<15} {videos}")
            
        else:
            print("Could not find follower count")
    except Exception as e:
        print(e)

    #save the follower count into a csv
    '''
    timestamp = datetime.now()
    with open("stats.csv" , "a" , newline='') as csvfile:
        writer = csv.writer(csvfile)
        if csvfile.tell() == 0:
            writer.writerow(['Timestamp', 'Followers', 'Following', 'Likes', 'Videos'])
        writer.writerow([timestamp, followers, following, likes, videos])
    '''
    
if __name__=="__main__":
    #set the link to whatever fits you
    link = "https://www.tiktok.com/@sample_user1234567"
    scrape_tiktok(link)


