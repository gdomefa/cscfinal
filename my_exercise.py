# Students will practice using list modification functions (e.g. append(), insert(), remove())
# Along with loops to learn how to modify list and different types of bugs
# Create music artist set list 
artist = ["Madonna",
           "Raye",
           "KATSEYE",
           "Lana Del Ray",
           "BTS"]

absent = ["KATSEYE", "BTS"] # Doesn't have to be a list. They could just decide which ones they want to remove

def cancel(name): # Write out the entire thing basically, and then teacher guidelines will just explain how something works or why it DOESNT work
    global artist
    global absent
    # 1: code that doesnt work, explain why and then fix it
    for name in artist:
        if name in artist:
            artist.remove(name)
    
    
def addNew(name): # explain how to add an object to a specific spot in a list (A new artist is performing third)
# Use the insert function to add an artist into a specific position
    global artist
    
    

def main():
    print(artist)
    cancel("KATSEYE")
    print(artist)


if __name__ == "__main__":
    main()