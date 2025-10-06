#Step 1/2: Define Class Album

class Album:
    def __init__(self, album_name, number_of_songs, album_artist):
        self.album_name = album_name
        self.number_of_songs = number_of_songs
        self.album_artist = album_artist


    def __str__(self):
        return f"({self.album_name}, {self.album_artist}, {self.number_of_songs})"
    
#Step: Create a list of albums
albums1 = []

albums1 = [Album("Salt", 5, "Cam"),
          Album("Rock", 6, "Luke"),
          Album("Sand", 12, "Annabelle"),
          Album("Mud", 18, "Chris"),
          Album("Water", 28, "Slade")
          ]

# Sort the list according to the number of songs and print it out
# Using the key parameter with a lambda function to sort by the number of songs
albums1.sort(key=lambda album: album.number_of_songs)
print("\n Sorted by using Number of Songs:")
for album in albums1:
    print(album)

#Swap Elements at position 1 and 2
albums1[0], albums1[1] = albums1[1], albums1[0]
for album in albums1:
    print(album)


#Create Another list of albums
albums2 = []

albums2 = [Album("Avocado", 10, "Josh"),
          Album("Scrambled Eggs", 9, "Cam M"),
          Album("Toast", 17, "Ross"),
          Album("Butter", 7, "Erin"),
          Album("Ketchup", 23, "Peter")
          ]

# Print out the albums2 list
print("\nAlbums2 List:")
for album in albums2:
    print(album)

#Add all of album1 to album2
albums2.extend(albums1)

#Add 2 more albums to album2
albums2.append(Album("Dark Side of the Moon", 9, "Pink Floyd"))
albums2.append(Album("Oops!... I Did It Again", 16, "Britney Spears"))


#Sort Alphabetically 
albums2.sort(key=lambda album: album.album_name)
print("\nSorted by using Album Name:")
for album in albums2:
    print(album)


#Search for "Dark Side of the Moon" in albums2 and print the index
index = next((i for i, album in enumerate(albums2) if album.album_name == "Dark Side of the Moon"), None)
if index is not None:
    print(f"\n Dark Side of the Moon found at index: {index}")
else:
    print("\n Not Found")