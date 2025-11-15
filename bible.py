import KJV as k
import verse-of-the-day as votd

index = 0
user = input('Book: ')

print("📖 Verse of the Day:")
print(votd.get_verse_of_the_day())


for index, value in enumerate(k.bible['books']):
    if value['name'] == user:
        for i in range(len(k.bible['books'][index]['chapters'])):
            book = k.bible['books'][index]['name']
            chapter = k.bible['books'][index]['chapters'][i]['chapter']
            for verses in k.bible['books'][index]['chapters'][i]['verses']:
                verse = verses['verse']
                print(f"{book} {chapter}:{verse}")
                print(verses['text'])
    index+=1

