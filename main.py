# import JSONProcess
import subprocess

# todo call Jasmine's code
words = [
        (1, "a"),
        (2000, "b"),
        (3000, "c"),
        (4000, "a"),
        (5000, "c")
    ]
    
def wordsToLoopOne(words, endTime):
    lastOcur = {}
    segments = []
    segStart = 0
    
    for time, word in words:
        if word in lastOcur:
            segments.append((segStart, time))
            segStart = lastOcur[word]
            
        lastOcur[word] = time
        
    segments.append((segStart, endTime))
    
    return segments
    
# FFMPEG command to use: ffmpeg -i <input> -/filter_complex filters.txt output.mp4
def ffmpegSplicerCommandGenerator(segments, filename = "filters.txt", VIDEO = True, AUDIO = True):
    text = ""
    
    for seg, num in zip(segments, range(len(segments))):
        if VIDEO:
            text += f"[0:v]trim={seg[0]/1000}:{seg[1]/1000},setpts=PTS-STARTPTS[v{num}];\n"
        if AUDIO:
            text += f"[0:a]atrim={seg[0]/1000}:{seg[1]/1000},asetpts=PTS-STARTPTS[a{num}];\n";
            
    text += "".join([f"[v{n}][a{n}]" for n in range(len(segments))])+f"concat=n={len(segments)}:v=1:a=1"

    with open(filename, "w", encoding="utf-8") as file:
        file.write(text)


segments = wordsToLoopOne(words, 10000)
ffmpegSplicerCommandGenerator(segments)
print(segments)