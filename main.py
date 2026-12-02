from jsonprocess import file_path_to_tuple
import subprocess

# todo call Jasmine's code
words = file_path_to_tuple(r"C:\Users\corbi\Documents\MovieDownloader\It's me, It's Verity - Horror Skunx (song) [tVlKLpxyCBY].en.json3")

"""[
        (1, "a"),
        (2000, "b"),
        (3000, "c"),
        (4000, "a"),
        (5000, "c")
    ]
    """

def wordsToLoopOne(words, endTime):
    lastOcur = {}
    segments = []
    segStart = 0
    
    for time, word in words:
        if word in lastOcur:
            segments.append((segStart, time))
            segStart = lastOcur[word]
            
        lastOcur[word] = time
        
    #segments.append((segStart, endTime))
    
    return segments


# timestamp, word
# this is n squared but could easily be made O(n) if i wasnt an idiot
def wordsToLoopTwice(words, endTime):
    prevOccuranceMapFirst = [] # tuple, previous tuple
    prevOccurenceMapPrevious = []
    lastOccur = {} # item: item tuple

    for item in words:
        # print(item)
        if item[1] in lastOccur:
            prevOccuranceMapFirst.append(item)
            prevOccurenceMapPrevious.append(lastOccur[item[1]])
        lastOccur[item[1]] = item

    used = []
    splices = []
    i = 0
    while i < len(prevOccuranceMapFirst):
        # print(i)
        # print(used)
        if len(used) == i:
            # print("APPEND\n")
            used.append(False)
        if used[i] == False:
            # print(prevOccurenceMapPrevious[i], prevOccuranceMapFirst[i])
            splices.append((prevOccurenceMapPrevious[i][0], prevOccuranceMapFirst[i][0]))
            used[i] = True
            try:
                i = prevOccuranceMapFirst.index(prevOccuranceMapFirst[i][0],0,i)
            except ValueError:
                i = -1
        else:
            used[i] = False
        i += 1
            # splices.append((prevOccuranceMap[i][0], prevOccuranceMap.keys()[i][1]))
    return splices

# print(wordsToLoopTwice(words, 20))

# FFMPEG command to use: ffmpeg -i <input> -/filter_complex filters.txt output.mp4
# ffmpeg -f concat -safe 0 -i segments.txt -c:v libx264 -preset fast -crf 20 -c:a aac outputV2.mp4

# FAST - USE THIS: ffmpeg -hwaccel auto -i <input> -/filter_complex filters.txt --c:v libx264 -preset ultrafast -crf 26 -c:a aac -b:a 96k output.mp4

def ffmpegSplicerCommandGenerator(segments, filename = "filters.txt", vfile = r"C:\Users\corbi\Documents\MovieDownloader\verity.webm", VIDEO = True, AUDIO = True):
    text = ""#[0:v]scale=-2:360[scaled];\n" #edit this to change the output scale

    for seg, num in zip(segments, range(len(segments))):
        # text += f"file '{vfile}'\ninpoint {seg[0]/1000}\noutpoint {seg[1]/1000}\n"

        if VIDEO:
            text += f"[0:v]trim={seg[0]/1000}:{seg[1]/1000},setpts=PTS-STARTPTS[v{num}];\n"
        if AUDIO:
            text += f"[0:a]atrim={seg[0]/1000}:{seg[1]/1000},asetpts=PTS-STARTPTS[a{num}];\n";

    text += "".join([f"[v{n}][a{n}]" for n in range(len(segments))])+f"concat=n={len(segments)}:v=1:a=1"

    with open(filename, "w", encoding="utf-8") as file:
        file.write(text)


segments = wordsToLoopOne(words, 10000)
ffmpegSplicerCommandGenerator(segments)
print(f"video will be {sum([s[1]-s[0] for s in segments])/1000} seconds long")
print(segments)