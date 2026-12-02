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
    
# FFMPEG command to use: ffmpeg -i <input> -/filter_complex filters.txt output.mp4
# ffmpeg -f concat -safe 0 -i segments.txt -c:v libx264 -preset fast -crf 20 -c:a aac outputV2.mp4
def ffmpegSplicerCommandGenerator(segments, filename = "segments.txt", vfile = r"C:\Users\corbi\Documents\MovieDownloader\verity.webm", VIDEO = True, AUDIO = True):
    text = ""
    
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