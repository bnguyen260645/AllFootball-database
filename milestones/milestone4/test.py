# This file is to perform tests to models such as getting a record, inserting, updating ...

from models.models import Artist, Album, Match, Season, League

# create a new album in the database
album = Album.create(title="new album", year_released=2000)
print(album)

# get an existing album from the database with id=1
#album1 = Album.get(id=1)

# update the title of an existing album in the database
#album1.title = "New title"
#album.save()

# get all albums from the database
#albums = Album.all()

print(Album.where(title="new album", year_released=2000))
print(Album.group_by("year_released"))

# join test: Match -> Season -> League
try:
    joined_rows = Match.join([Season, League])
    print(f"Join rows returned: {len(joined_rows)}")
    if joined_rows:
        print("First row:", joined_rows[0])
except Exception as e:
    print("Join test failed:", e)









