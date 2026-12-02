import json
import sys
import re


# (timestamp, word)

def file_path_to_tuple(filepath):
    file = open(filepath, 'r')
    c = file.read()
    j = json.loads(c)

    final_words = []

    # print(j)
    # print("\n")
    # print(type(j))
    # print(j["events"])

    for event in j["events"]:
        start = event["tStartMs"]
        if "segs" in event:
            for s in event["segs"]:
                # print(s)
                plus = 0
                if "tOffsetMs" in s:
                    plus = s["tOffsetMs"]
                if "utf8" in s:
                    word = clean_word(s["utf8"])
                    time = start+plus
                    if len(word)>0 and (word[0] != "["):
                        # print(word, " at ", time)
                        final_words.append((time, word))

    return(final_words)

def clean_word(word):
    # word = word.lower()
    return re.sub(r'[^A-Za-z0-9\[\]]', '', word.lower()).strip()

#
# if __name__ == '__main__':
#     a = file_path_to_tuple("It's me, It's Verity - Horror Skunx (song) [tVlKLpxyCBY].en.json3")
#     print(a)