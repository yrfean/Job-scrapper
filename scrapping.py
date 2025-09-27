import requests
from bs4 import BeautifulSoup

website_url = 'https://infopark.in/companies/job-search'
output_file = open("jobs.text",'w')
res = requests.get(website_url,verify=False) #requesting the website for information

soup = BeautifulSoup(res.text,'lxml') #object of beautiful soup class

rows = soup.find_all('tr')

jobs = []

for row in rows:

    cols = row.find_all('td')

    if not cols:
        continue
    
    job = {
        "job_title" :  cols[1].text.strip(),
        "company" :  cols[2].text.strip(),
        "last_date" :  cols[3].text.strip(),
        'company_link':cols[-1].find('a')['href']
    }

    jobs.append(job)


for j in jobs:
    output_file.write(j['job_title']+"---"+j['company']+j['last_date']+' '+j['company_link']+" "+"\n\n")