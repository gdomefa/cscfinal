artist = ["The Really Terrible Band",
           "KATSEYE",
           "Lana Del Ray",
           "BTS",
          "The Really Great Band"]

def cancel(name): 
    global artist
    for name in artist:
        if name in artist:
            artist.remove(name)
    
    
def addNew(spot, name):
    global artist
    

def main():
    print(artist)
#     cancel("KATSEYE")
#     print(artist)
#     addNew(2,"SZA")
#     print(artist)
if __name__ == "__main__":
    main()