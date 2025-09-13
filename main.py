#Basic Web Scraper 
import requests 
from bs4 import BeautifulSoup 

def scraper_h2_tags(url):
    
    response = requests.get(url)

    if response.status_code == 200:
        soup = BeautifulSoup(response.text, 'html.parser')
        h2_tags = soup.find_all('h2')
        print(f"List all the h2 tags you find from {url}:")
        for tag in h2_tags:
            print(tag)
    else:
        print(f"Failed to retrieve the webpage. Status code: {response.status_code}")


#url = "https://en.wikipedia.org/wiki/Main_Page"
#url="https://meerateachestech.blogspot.com/2022/11/welcome-to-my-blog-welcome-to-my-first.html"
#url="https://meerateachestech.blogspot.com/"
url="https://www.vogue.com/article/spring-2025-handbag-trends"
scraper_h2_tags(url)









