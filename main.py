# import JSONProcess
import subprocess

# todo call Jasmine's code
words = [
        (0.5, "a"),
        (1, "b"),
        (2, "c"),
        (3, "a"),
        (4, "c")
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
    
print(wordsToLoopOne(words, 20))