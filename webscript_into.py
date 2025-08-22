from sys import *
import urllib.request
import webbrowser
import re
import urllib


def is_connected():
    try :
        
        urllib.request.urlopen('https://www.google.com', timeout=5)
        return True
    except Exception as err:
            print("Error ",err)
            return False        
        
        
        
        
     

def validate_url(line):
    regex = r"(https?://[^\s]+)"
    return re.findall(regex,line)


 
 
def weblauncher(path):
    with open(path, 'r') as fp:
        lines = fp.readlines()
        for line in lines:
            print("Line:",line.strip())
            url_breakdown= validate_url(line)
            print("Line:",line)
        
            print("URL FOUND:",url_breakdown)
            for url in url_breakdown:
                
                print("OPENING URL :",url)
                webbrowser.open(url,new = 2)    
    
def main():
    
    print("----------------DSDA AUTOMATION SCRIPT----------")
    print("----------DSDA WEB LAUNCHER------------")
    
    print("SCRIPT NAME",argv[0])
    
    if len(argv) < 2:
        print("Insufficient Argument !!!")
        print("Enter txt file name to scan the urls")
    else:
        if is_connected():
            weblauncher(argv[1])
        else:
            print("NO INTERNET CONNECTION")
        
        
    print("THNAK U FOR USEING AUTOMATION SCRIP !!!")
     
 
 

     
     
     
if __name__ =="__main__":
     main()
     
    