import os 
from urllib.request import *
from bs4 import BeautifulSoup

def scarpe_images(url):
    folder_name = "scarped_images"
    
    if not os.path.exists(folder_name):
        os.mkdir(folder_name)
        
    try:
        
        htmldata = urlopen(url)
        soup = BeautifulSoup(htmldata,'lxml')
        images = soup.find_all('img')
        
        for index , item in enumerate(images):
            img_url = item['src']
            
            if img_url.startswith('//'):
                img_url = 'https:'+img_url
            elif img_url.startswith('/'):
                 img_url = url + img_url.lstrip('/')
                 
            img_name = f"image_{index}.jpg"
            img_path = os.path.join(folder_name,img_name)
            
            urlretrieve(img_url,img_path)
            
            print("Download:",img_url)
    except Exception as err:
            print("Error while Scraping:",err)
                 
                 

def main():
    url = 'https://www.amazon.in/?&tag=googhydrabk1-21&ref=pd_sl_5szpgfto9i_e&adgrpid=155259813593&hvpone=&hvptwo=&hvadid=674893540034&hvpos=&hvnetw=g&hvrand=3076235892364009640&hvqmt=e&hvdev=c&hvdvcmdl=&hvlocint=&hvlocphy=9197695&hvtargid=kwd-64107830&hydadcr=14452_2316413&gad_source=1'
    print("----------------DSDA AUTOMATION SCRIPT----------")
    print("----------DSDA IMAGE SCRAPER------------")
    print("---------------DSDA IMAGE SCRAPER---------")
    
    print("IMAGE SCAPING INITATED!!!")
    
    scarpe_images(url)
    print()
    
    print("IMAGE SCRAPING DONE !!!")
    
    
    
    
    
    
if __name__ == "__main__":
    main()