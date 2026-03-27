import requests
from bs4 import BeautifulSoup

url = "https://kamarajengg.edu.in/"
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')
title = soup.title.string
with open("page_title.txt", "w", encoding="utf-8") as file:
    file.write(title)
print("Title saved to page_title.txt")

links = soup.find_all('a')
link=[]
with open("hreflinks.txt", "w", encoding="utf-8") as file:
    for link in links:
        href = link.get('href')
        if href:
           file.write(href+"\n") 
print("The href content is saved in hreflinks.txt")

paragraphs = soup.find_all('p')
with open("Paragraph_content.txt", "w", encoding="utf-8") as file:
    for para in paragraphs:
        file.write(para.get_text()+"\n")
print("The paragraph content is saved in paragraph_content.txt")
