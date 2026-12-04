from jsonprocess import file_path_to_tuple
import subprocess

# [a21ack@a21ack ~]$ yt-dlp --write-auto-subs --skip-download --sub-format json3 --sub-langs en "https://www.youtube.com/watch?v=tVlKLpxyCBY"
"""[
        (1, "a"),
        (2000, "b"),
        (3000, "c"),
        (4000, "a"),
        (5000, "c")
    ]"""

# TODO time limit option by tracking frames
# TODO automatic yt-dlp downloader
# TODO allow adding already downloaded mp4/subtitles
# TODO quality settings


def wordsToLoopOne(words, endTime, maxlen=0):
    lastOcur = {}
    segments = []
    segStart = 0
    length = 0
    
    for time, word in words:
        if word in lastOcur:
            segments.append((segStart, time))
            length += time-segStart
            # print(length)
            segStart = lastOcur[word]
            
        lastOcur[word] = time
        if length > maxlen != 0:
            return segments

        
    segments.append((segStart, endTime))
    
    return segments


# timestamp, word
def wordsToLoopTwice(words, endTime, maxlen=0):

    prevOccurenceMap = {}
    lastOccur = {} # item: item tuple
    length = 0

    for item in words:
        # print(item)
        if item[1] in lastOccur:
            prevOccurenceMap[item] = lastOccur[item[1]]
        lastOccur[item[1]] = item

    used = {}
    splices = []
    segStart = 0
    i = 0
    while i < len(words):
        if words[i] in prevOccurenceMap:
            if words[i] not in used:
                used[words[i]] = False

            if used[words[i]] == False:
                used[words[i]] = True
                splices.append((segStart, words[i][0]))
                segStart = prevOccurenceMap[words[i]][0]
                i = words.index(prevOccurenceMap[words[i]])
                length += splices[-1][1] - splices[-1][0]
            else:
                used[words[i]] = False
            if length > maxlen != 0:
                return splices
        i += 1
    splices.append((splices[-1][1], endTime))
    print(splices)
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

words = [(x[0]+2000,x[1]) for x in file_path_to_tuple(r"C:\Users\corbi\Documents\MovieDownloader\thefox.lrc")]
segments = wordsToLoopOne(words, (3*60+43)*1000, 30*60*1000)
ffmpegSplicerCommandGenerator(segments)
print(f"video will be {sum([s[1]-s[0] for s in segments])/1000} seconds long")
print(segments)