import json
import sys
import re


# (timestamp, word)

def jsonReader(content):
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

def lrcReader(content):
    lines = content.lower().split("\n")
    processedLines = [] #[key, value, sublines]
    
    cdepth = 0
    linedepth = 0
    inPlain = False
    key = linedepth = 0
    for l in lines:
        offset = len(l) - len(l.lstrip("- "))
        if linedepth == 0 and offset != 0:
            linedepth = offset
        thislinedepth = 0 if offset == 0 else offset / linedepth
        if thislinedepth>cdepth+1:
            raise Exception("Error on line \n"+l)
        
        if inPlain and thislinedepth == cdepth + 1:
            continue
        else:
            inPlain = False
        
        tmpref = processedLines
        for i in range(int(thislinedepth)):
            tmpref = tmpref[-1][2]
            
        
        s = l.strip("- ")
        key = "" if len(s.split())<=0 else s.split()[0].strip(': ')
        value = ''.join(s.split()[1:])
        tmpref.append([key,value,[]])
        cdepth = thislinedepth
        if value == "|-":
            inPlain = True
    #print(processedLines)
        #input()


    final_words = []
    
    currline = 0
    
    for tl in processedLines:
        if tl[0] != "lines": continue
        j = 0
        l=tl[2]
        while j+3 < len(l):
            thisl = l[j:j+4]
            start = 0#thisl[1][1]
            i=0
            #print(thisl)
            inner = thisl[3][2]
            #print(inner)
            while i+1<len( inner):
                final_words.append((int(start)+int(inner[i+1][1]), inner[i][1].strip('\'')))
                i += 2
            j += 4
    
        return(final_words)

def file_path_to_tuple(filepath):
    file = open(filepath, 'r')
    c = file.read()
    if filepath.lower().endswith(".json3"):
        return jsonReader(c)
    elif filepath.lower().endswith(".lrc"):
        return lrcReader(c)
    

def clean_word(word):
    # word = word.lower()
    return re.sub(r'[^A-Za-z0-9\[\]]', '', word.lower()).strip()

#
if __name__ == '__main__':
    print(lrcReader("""version: '1.0'
metadata:
  title: The Fox
  artist: What the Fox Say
  album: What Does a Fox Say - EP
  duration_ms: 213000
  instrumental: false
  language: en
lines:
- text: Dog goes "woof"
  start_ms: 10360
  end_ms: 12210
  words:
  - text: 'Dog '
    start_ms: 10360
  - text: 'goes '
    start_ms: 11303
  - text: '"woof"'
    start_ms: 11992
- text: Cat goes "meow"
  start_ms: 12210
  end_ms: 13323
  words:
  - text: 'Cat '
    start_ms: 12210
  - text: 'goes '
    start_ms: 12928
  - text: '"meow"'
    start_ms: 13152
- text: Bird goes "tweet"
  start_ms: 14060
  end_ms: 15616
  words:
  - text: 'Bird '
    start_ms: 14060
  - text: 'goes '
    start_ms: 15135
  - text: '"tweet"'
    start_ms: 15425
- text: And mouse goes "squeek"
  start_ms: 15780
  end_ms: 16932
  words:
  - text: 'And '
    start_ms: 15780
  - text: 'mouse '
    start_ms: 16054
  - text: 'goes '
    start_ms: 16210
  - text: '"squeek"'
    start_ms: 16366
- text: Cow goes "moo"
  start_ms: 17860
  end_ms: 18952
  words:
  - text: 'Cow '
    start_ms: 17860
  - text: 'goes '
    start_ms: 18403
  - text: '"moo"'
    start_ms: 18660
- text: Frog goes "croak"
  start_ms: 19750
  end_ms: 21713
  words:
  - text: 'Frog '
    start_ms: 19750
  - text: 'goes '
    start_ms: 20941
  - text: '"croak"'
    start_ms: 21285
- text: And the elephant goes "toot"
  start_ms: 21730
  end_ms: 24230
  words:
  - text: 'And '
    start_ms: 21730
  - text: 'the '
    start_ms: 21910
  - text: 'elephant '
    start_ms: 21999
  - text: 'goes '
    start_ms: 22443
  - text: '"toot"'
    start_ms: 22959
- text: Ducks say "quack"
  start_ms: 25240
  end_ms: 26869
  words:
  - text: 'Ducks '
    start_ms: 25240
  - text: 'say '
    start_ms: 26203
  - text: '"quack"'
    start_ms: 26530
- text: And fish go "blub"
  start_ms: 27000
  end_ms: 28176
  words:
  - text: 'And '
    start_ms: 27000
  - text: 'fish '
    start_ms: 27522
  - text: 'go '
    start_ms: 27763
  - text: '"blub"'
    start_ms: 27883
- text: And the seal goes "ow ow ow"
  start_ms: 29680
  end_ms: 32680
  words:
  - text: 'And '
    start_ms: 29680
  - text: 'the '
    start_ms: 30521
  - text: 'seal '
    start_ms: 30608
  - text: 'goes '
    start_ms: 30762
  - text: '"ow '
    start_ms: 31328
  - text: 'ow '
    start_ms: 31722
  - text: ow"
    start_ms: 32221
- text: But there's one sound
  start_ms: 32740
  end_ms: 34045
  words:
  - text: 'But '
    start_ms: 32740
  - text: 'there''s '
    start_ms: 32982
  - text: 'one '
    start_ms: 33545
  - text: sound
    start_ms: 33752
- text: That no one knows
  start_ms: 34490
  end_ms: 36647
  words:
  - text: 'That '
    start_ms: 34490
  - text: 'no '
    start_ms: 35585
  - text: 'one '
    start_ms: 35738
  - text: knows
    start_ms: 36082
- text: What does the fox say?
  start_ms: 37830
  end_ms: 39292
  words:
  - text: 'What '
    start_ms: 37830
  - text: 'does '
    start_ms: 38726
  - text: 'the '
    start_ms: 38845
  - text: 'fox '
    start_ms: 38984
  - text: say?
    start_ms: 39155
- text: '"Ring-ding-ding-ding-dingeringeding!'
  start_ms: 39490
  end_ms: 41510
  words:
  - text: '"Ring-'
    start_ms: 39620
  - text: ding-
    start_ms: 39750
  - text: ding-
    start_ms: 39841
  - text: ding-
    start_ms: 39898
  - text: dingeringeding!
    start_ms: 39971
- text: Gering-ding-ding-ding-dingeringeding!
  start_ms: 41510
  end_ms: 43369
  words:
  - text: Gering-
    start_ms: 41510
  - text: ding-
    start_ms: 42492
  - text: ding-
    start_ms: 42664
  - text: ding-
    start_ms: 42818
  - text: dingeringeding!
    start_ms: 42973
- text: Gering-ding-ding-ding-dingeringeding!"
  start_ms: 43460
  end_ms: 45276
  words:
  - text: Gering-
    start_ms: 43460
  - text: ding-
    start_ms: 44086
  - text: ding-
    start_ms: 44207
  - text: ding-
    start_ms: 44482
  - text: dingeringeding!"
    start_ms: 44774
- text: What the fox say?
  start_ms: 45350
  end_ms: 45872
  words:
  - text: 'What '
    start_ms: 45350
  - text: 'the '
    start_ms: 45632
  - text: 'fox '
    start_ms: 45701
  - text: say?
    start_ms: 45770
- text: '"Wa-pa-pa-pa-pa-pa-pow!'
  start_ms: 47160
  end_ms: 48024
  words:
  - text: '"Wa-'
    start_ms: 47472
  - text: pa-
    start_ms: 47784
  - text: pa-
    start_ms: 47820
  - text: pa-
    start_ms: 47854
  - text: pa-
    start_ms: 47887
  - text: pa-
    start_ms: 47920
  - text: pow!
    start_ms: 47954
- text: Wa-pa-pa-pa-pa-pa-pow!
  start_ms: 48920
  end_ms: 49764
  words:
  - text: Wa-
    start_ms: 48920
  - text: pa-
    start_ms: 49523
  - text: pa-
    start_ms: 49557
  - text: pa-
    start_ms: 49591
  - text: pa-
    start_ms: 49626
  - text: pa-
    start_ms: 49660
  - text: pow!
    start_ms: 49694
- text: Wa-pa-pa-pa-pa-pa-pow!"
  start_ms: 50850
  end_ms: 51636
  words:
  - text: Wa-
    start_ms: 50850
  - text: pa-
    start_ms: 51395
  - text: pa-
    start_ms: 51430
  - text: pa-
    start_ms: 51464
  - text: pa-
    start_ms: 51499
  - text: pa-
    start_ms: 51534
  - text: pow!"
    start_ms: 51567
- text: What the fox say?
  start_ms: 52830
  end_ms: 53802
  words:
  - text: 'What '
    start_ms: 52830
  - text: 'the '
    start_ms: 53528
  - text: 'fox '
    start_ms: 53630
  - text: say?
    start_ms: 53733
- text: '"Hatee-hatee-hatee-ho!'
  start_ms: 54720
  end_ms: 56440
  words:
  - text: '"Hatee-'
    start_ms: 55173
  - text: hatee-
    start_ms: 55626
  - text: hatee-
    start_ms: 55856
  - text: ho!
    start_ms: 56385
- text: Hatee-hatee-hatee-ho!
  start_ms: 56440
  end_ms: 58200
  words:
  - text: Hatee-
    start_ms: 56440
  - text: hatee-
    start_ms: 57199
  - text: hatee-
    start_ms: 57511
  - text: ho!
    start_ms: 58080
- text: Hatee-hatee-hatee-ho!"
  start_ms: 58200
  end_ms: 60079
  words:
  - text: Hatee-
    start_ms: 58200
  - text: hatee-
    start_ms: 58928
  - text: hatee-
    start_ms: 59271
  - text: ho!"
    start_ms: 59993
- text: What the fox say
  start_ms: 60300
  end_ms: 61553
  words:
  - text: 'What '
    start_ms: 60300
  - text: 'the '
    start_ms: 60971
  - text: 'fox '
    start_ms: 61143
  - text: say
    start_ms: 61331
- text: '"Joff-tchoff-tchoffo-tchoffo-tchoff!'
  start_ms: 62010
  end_ms: 63757
  words:
  - text: '"Joff-'
    start_ms: 62262
  - text: tchoff-
    start_ms: 62514
  - text: tchoffo-
    start_ms: 62708
  - text: tchoffo-
    start_ms: 62982
  - text: tchoff!
    start_ms: 63376
- text: Tchoff-tchoff-tchoffo-tchoffo-tchoff!
  start_ms: 64120
  end_ms: 65958
  words:
  - text: Tchoff-
    start_ms: 64120
  - text: tchoff-
    start_ms: 64687
  - text: tchoffo-
    start_ms: 64893
  - text: tchoffo-
    start_ms: 65202
  - text: tchoff!
    start_ms: 65650
- text: Joff-tchoff-tchoffo-tchoffo-tchoff!"
  start_ms: 66040
  end_ms: 67633
  words:
  - text: Joff-
    start_ms: 66040
  - text: tchoff-
    start_ms: 66513
  - text: tchoffo-
    start_ms: 66653
  - text: tchoffo-
    start_ms: 66982
  - text: tchoff!"
    start_ms: 67273
- text: What the fox say
  start_ms: 67890
  end_ms: 69334
  words:
  - text: 'What '
    start_ms: 67890
  - text: 'the '
    start_ms: 68718
  - text: 'fox '
    start_ms: 69182
  - text: say
    start_ms: 69299
- text: Big blue eyes
  start_ms: 70180
  end_ms: 72180
  words:
  - text: 'Big '
    start_ms: 70180
  - text: 'blue '
    start_ms: 71357
  - text: eyes
    start_ms: 71820
- text: Pointy nose
  start_ms: 72370
  end_ms: 73899
  words:
  - text: 'Pointy '
    start_ms: 72370
  - text: nose
    start_ms: 73623
- text: Chasing mice
  start_ms: 74150
  end_ms: 75191
  words:
  - text: 'Chasing '
    start_ms: 74150
  - text: mice
    start_ms: 75053
- text: And digging holes
  start_ms: 75600
  end_ms: 77872
  words:
  - text: 'And '
    start_ms: 75600
  - text: 'digging '
    start_ms: 76584
  - text: holes
    start_ms: 77150
- text: Tiny paws
  start_ms: 77930
  end_ms: 79840
  words:
  - text: 'Tiny '
    start_ms: 77930
  - text: paws
    start_ms: 79455
- text: Up the hill
  start_ms: 79840
  end_ms: 81960
  words:
  - text: 'Up '
    start_ms: 79840
  - text: 'the '
    start_ms: 80871
  - text: hill
    start_ms: 81522
- text: Suddenly you're standing still
  start_ms: 81960
  end_ms: 83960
  words:
  - text: 'Suddenly '
    start_ms: 81960
  - text: 'you''re '
    start_ms: 82125
  - text: 'standing '
    start_ms: 82417
  - text: still
    start_ms: 83068
- text: Your fur is red
  start_ms: 84790
  end_ms: 86435
  words:
  - text: 'Your '
    start_ms: 84790
  - text: 'fur '
    start_ms: 85869
  - text: 'is '
    start_ms: 86057
  - text: red
    start_ms: 86281
- text: So beautiful
  start_ms: 87180
  end_ms: 88437
  words:
  - text: 'So '
    start_ms: 87180
  - text: beautiful
    start_ms: 87752
- text: Like an angel in disguise
  start_ms: 89800
  end_ms: 91997
  words:
  - text: 'Like '
    start_ms: 89800
  - text: 'an '
    start_ms: 90574
  - text: 'angel '
    start_ms: 90779
  - text: 'in '
    start_ms: 91072
  - text: disguise
    start_ms: 91242
- text: But if you meet
  start_ms: 92790
  end_ms: 94577
  words:
  - text: 'But '
    start_ms: 92790
  - text: 'if '
    start_ms: 93843
  - text: 'you '
    start_ms: 93994
  - text: meet
    start_ms: 94318
- text: A friendly horse
  start_ms: 94760
  end_ms: 96760
  words:
  - text: 'A '
    start_ms: 94760
  - text: 'friendly '
    start_ms: 95512
  - text: horse
    start_ms: 95890
- text: Will you communicate by
  start_ms: 97240
  end_ms: 99490
  words:
  - text: 'Will '
    start_ms: 97240
  - text: 'you '
    start_ms: 98143
  - text: 'communicate '
    start_ms: 98499
  - text: by
    start_ms: 99194
- text: mo-o-o-o-orse?
  start_ms: 99490
  end_ms: 100763
  words:
  - text: mo-
    start_ms: 99490
  - text: o-
    start_ms: 100145
  - text: o-
    start_ms: 100301
  - text: o-
    start_ms: 100472
  - text: orse?
    start_ms: 100627
- text: mo-o-o-o-orse?
  start_ms: 101590
  end_ms: 103430
  words:
  - text: mo-
    start_ms: 101590
  - text: o-
    start_ms: 102560
  - text: o-
    start_ms: 102724
  - text: o-
    start_ms: 102964
  - text: orse?
    start_ms: 103142
- text: mo-o-o-o-orse?
  start_ms: 103430
  end_ms: 104900
  words:
  - text: mo-
    start_ms: 103430
  - text: o-
    start_ms: 104026
  - text: o-
    start_ms: 104106
  - text: o-
    start_ms: 104241
  - text: orse?
    start_ms: 104415
- text: How will you speak to that
  start_ms: 104900
  end_ms: 106118
  words:
  - text: 'How '
    start_ms: 104900
  - text: 'will '
    start_ms: 105465
  - text: 'you '
    start_ms: 105551
  - text: 'speak '
    start_ms: 105656
  - text: 'to '
    start_ms: 105843
  - text: that
    start_ms: 105962
- text: ho-o-o-o-orse?
  start_ms: 106960
  end_ms: 108357
  words:
  - text: ho-
    start_ms: 106960
  - text: o-
    start_ms: 107448
  - text: o-
    start_ms: 107551
  - text: o-
    start_ms: 107707
  - text: orse?
    start_ms: 107877
- text: ho-o-o-o-orse?
  start_ms: 108990
  end_ms: 110243
  words:
  - text: ho-
    start_ms: 108990
  - text: o-
    start_ms: 109247
  - text: o-
    start_ms: 109316
  - text: o-
    start_ms: 109437
  - text: orse?
    start_ms: 109608
- text: ho-o-o-o-orse?
  start_ms: 110870
  end_ms: 112062
  words:
  - text: ho-
    start_ms: 110870
  - text: o-
    start_ms: 110998
  - text: o-
    start_ms: 111049
  - text: o-
    start_ms: 111170
  - text: orse?
    start_ms: 111342
- text: What does the fox say?
  start_ms: 112590
  end_ms: 113590
  words:
  - text: 'What '
    start_ms: 112590
  - text: 'does '
    start_ms: 112814
  - text: 'the '
    start_ms: 112899
  - text: 'fox '
    start_ms: 113055
  - text: say?
    start_ms: 113210
- text: '"Tchacha-chacha-chacha-chow!'
  start_ms: 114440
  end_ms: 115194
  words:
  - text: '"Tchacha-'
    start_ms: 114619
  - text: chacha-
    start_ms: 114799
  - text: chacha-
    start_ms: 114978
  - text: chow!
    start_ms: 115158
- text: Tchacha-chacha-chacha-chow!
  start_ms: 116300
  end_ms: 117563
  words:
  - text: Tchacha-
    start_ms: 116300
  - text: chacha-
    start_ms: 116928
  - text: chacha-
    start_ms: 117219
  - text: chow!
    start_ms: 117460
- text: Tchacha-chacha-chacha-chow! "
  start_ms: 118210
  end_ms: 119984
  words:
  - text: Tchacha-
    start_ms: 118210
  - text: chacha-
    start_ms: 119332
  - text: chacha-
    start_ms: 119505
  - text: chow! "
    start_ms: 119692
- text: What does the fox say?
  start_ms: 120390
  end_ms: 122010
  words:
  - text: 'What '
    start_ms: 120390
  - text: 'does '
    start_ms: 121667
  - text: 'the '
    start_ms: 121711
  - text: 'fox '
    start_ms: 121773
  - text: say?
    start_ms: 121870
- text: '" Fra-kaka-kaka-kaka-kow!'
  start_ms: 122010
  end_ms: 123570
  words:
  - text: '" Fra-'
    start_ms: 122453
  - text: kaka-
    start_ms: 122557
  - text: kaka-
    start_ms: 122731
  - text: kaka-
    start_ms: 122920
  - text: kow!
    start_ms: 123230
- text: Fra-kaka-kaka-kaka-kow!
  start_ms: 123820
  end_ms: 125406
  words:
  - text: Fra-
    start_ms: 123820
  - text: kaka-
    start_ms: 124273
  - text: kaka-
    start_ms: 124428
  - text: kaka-
    start_ms: 124685
  - text: kow!
    start_ms: 125062
- text: Fra-kaka-kaka-kaka-kow! "
  start_ms: 125800
  end_ms: 127258
  words:
  - text: Fra-
    start_ms: 125800
  - text: kaka-
    start_ms: 126176
  - text: kaka-
    start_ms: 126296
  - text: kaka-
    start_ms: 126571
  - text: kow! "
    start_ms: 126846
- text: What the does the fox say?
  start_ms: 127730
  end_ms: 129009
  words:
  - text: 'What '
    start_ms: 127730
  - text: 'the '
    start_ms: 128011
  - text: 'does '
    start_ms: 128098
  - text: 'the '
    start_ms: 128339
  - text: 'fox '
    start_ms: 128511
  - text: say?
    start_ms: 128683
- text: '" A-hee-aee-ha-hee!'
  start_ms: 129550
  end_ms: 131307
  words:
  - text: '" A-'
    start_ms: 130295
  - text: hee-
    start_ms: 130668
  - text: aee-
    start_ms: 130788
  - text: ha-
    start_ms: 130994
  - text: hee!
    start_ms: 131149
- text: A-hee-aee-ha-hee!
  start_ms: 131310
  end_ms: 132659
  words:
  - text: A-
    start_ms: 131310
  - text: hee-
    start_ms: 131770
  - text: aee-
    start_ms: 131873
  - text: ha-
    start_ms: 132075
  - text: hee!
    start_ms: 132316
- text: A-hee-aee-ha-hee! "
  start_ms: 133220
  end_ms: 134682
  words:
  - text: A-
    start_ms: 133220
  - text: hee-
    start_ms: 133515
  - text: aee-
    start_ms: 133669
  - text: ha-
    start_ms: 133910
  - text: hee! "
    start_ms: 134132
- text: What the fox say?
  start_ms: 135020
  end_ms: 136459
  words:
  - text: 'What '
    start_ms: 135020
  - text: 'the '
    start_ms: 135512
  - text: 'fox '
    start_ms: 135700
  - text: say?
    start_ms: 135962
- text: '" A-oo-oo-oo-ooo!'
  start_ms: 137250
  end_ms: 139250
  words:
  - text: '" A-'
    start_ms: 137665
  - text: oo-
    start_ms: 137716
  - text: oo-
    start_ms: 137923
  - text: oo-
    start_ms: 138215
  - text: ooo!
    start_ms: 138559
- text: Woo-oo-oo-ooo! "
  start_ms: 140620
  end_ms: 143360
  words:
  - text: Woo-
    start_ms: 140620
  - text: oo-
    start_ms: 141721
  - text: oo-
    start_ms: 142295
  - text: ooo! "
    start_ms: 142701
- text: What does the fox say?
  start_ms: 143360
  end_ms: 144093
  words:
  - text: 'What '
    start_ms: 143360
  - text: 'does '
    start_ms: 143902
  - text: 'the '
    start_ms: 143955
  - text: 'fox '
    start_ms: 144005
  - text: say?
    start_ms: 144040
- text: The secret of the fox
  start_ms: 146000
  end_ms: 149051
  words:
  - text: 'The '
    start_ms: 146000
  - text: 'secret '
    start_ms: 148104
  - text: 'of '
    start_ms: 148395
  - text: 'the '
    start_ms: 148584
  - text: fox
    start_ms: 148858
- text: Ancient mystery
  start_ms: 150190
  end_ms: 151502
  words:
  - text: 'Ancient '
    start_ms: 150190
  - text: mystery
    start_ms: 151003
- text: Somewhere deep in the woods
  start_ms: 153950
  end_ms: 157313
  words:
  - text: 'Somewhere '
    start_ms: 153950
  - text: 'deep '
    start_ms: 156591
  - text: 'in '
    start_ms: 156779
  - text: 'the '
    start_ms: 156900
  - text: woods
    start_ms: 157089
- text: I know you're hiding
  start_ms: 157780
  end_ms: 160560
  words:
  - text: 'I '
    start_ms: 157780
  - text: 'know '
    start_ms: 159923
  - text: 'you''re '
    start_ms: 160043
  - text: hiding
    start_ms: 160336
- text: What is your sound?
  start_ms: 161490
  end_ms: 163490
  words:
  - text: 'What '
    start_ms: 161490
  - text: 'is '
    start_ms: 162436
  - text: 'your '
    start_ms: 162573
  - text: sound?
    start_ms: 162917
- text: Will we ever know?
  start_ms: 165250
  end_ms: 166250
  words:
  - text: 'Will '
    start_ms: 165250
  - text: 'we '
    start_ms: 165566
  - text: 'ever '
    start_ms: 165768
  - text: know?
    start_ms: 166076
- text: It'ill always be a mystery
  start_ms: 169040
  end_ms: 170255
  words:
  - text: 'It''ill '
    start_ms: 169040
  - text: 'always '
    start_ms: 169740
  - text: 'be '
    start_ms: 169895
  - text: 'a '
    start_ms: 169998
  - text: mystery
    start_ms: 170087
- text: What do you say?
  start_ms: 172940
  end_ms: 174028
  words:
  - text: 'What '
    start_ms: 172940
  - text: 'do '
    start_ms: 173326
  - text: 'you '
    start_ms: 173513
  - text: say?
    start_ms: 173719
- text: You're my guardian angel
  start_ms: 180840
  end_ms: 182929
  words:
  - text: 'You''re '
    start_ms: 180840
  - text: 'my '
    start_ms: 181952
  - text: 'guardian '
    start_ms: 182192
  - text: angel
    start_ms: 182842
- text: Hiding in the woods
  start_ms: 184140
  end_ms: 185569
  words:
  - text: 'Hiding '
    start_ms: 184140
  - text: 'in '
    start_ms: 185071
  - text: 'the '
    start_ms: 185157
  - text: woods
    start_ms: 185294
- text: What is your sound?
  start_ms: 187880
  end_ms: 188507
  words:
  - text: 'What '
    start_ms: 187880
  - text: 'is '
    start_ms: 188078
  - text: 'your '
    start_ms: 188146
  - text: sound?
    start_ms: 188301
- text: Wa-wa-way-do
  start_ms: 190340
  end_ms: 190751
  words:
  - text: Wa-
    start_ms: 190340
  - text: wa-
    start_ms: 190511
  - text: way-
    start_ms: 190597
  - text: do
    start_ms: 190700
- text: wub-wid-bid-dum-way-do
  start_ms: 192210
  end_ms: 193057
  words:
  - text: wub-
    start_ms: 192210
  - text: wid-
    start_ms: 192868
  - text: bid-
    start_ms: 192902
  - text: dum-
    start_ms: 192954
  - text: way-
    start_ms: 192988
  - text: do
    start_ms: 193057
- text: Wa-wa-way-do
  start_ms: 194070
  end_ms: 194755
  words:
  - text: Wa-
    start_ms: 194070
  - text: wa-
    start_ms: 194604
  - text: way-
    start_ms: 194656
  - text: do
    start_ms: 194721
- text: Will we ever know?
  start_ms: 195620
  end_ms: 196204
  words:
  - text: 'Will '
    start_ms: 195620
  - text: 'we '
    start_ms: 195966
  - text: 'ever '
    start_ms: 195993
  - text: know?
    start_ms: 196061
- text: I want to know...(Mama-dum-day-do)
  start_ms: 198020
  end_ms: 200706
  words:
  - text: 'I '
    start_ms: 198020
  - text: 'want '
    start_ms: 198596
  - text: 'to '
    start_ms: 199617
  - text: know...
    start_ms: 200586
  - text: (Mama-
    start_ms: 200621
  - text: dum-
    start_ms: 200657
  - text: day-
    start_ms: 200673
  - text: do)
    start_ms: 200690
- text: I want to know...
  start_ms: 201140
  end_ms: 201669
  words:
  - text: 'I '
    start_ms: 201140
  - text: 'want '
    start_ms: 201514
  - text: 'to '
    start_ms: 201566
  - text: know...
    start_ms: 201626
- text: I want to know!
  start_ms: 202760
  end_ms: 203094
  words:
  - text: 'I '
    start_ms: 202760
  - text: 'want '
    start_ms: 202922
  - text: 'to '
    start_ms: 202990
  - text: know!
    start_ms: 203051
- text: '"Abay-ba-da bum-bum bay-do! "'
  start_ms: 204670
  end_ms: 205828
  words:
  - text: '"Abay-'
    start_ms: 204999
  - text: ba-
    start_ms: 205328
  - text: 'da '
    start_ms: 205657
  - text: bum-
    start_ms: 205690
  - text: 'bum '
    start_ms: 205709
  - text: bay-
    start_ms: 205742
  - text: do! "
    start_ms: 205760
plain: |-
  Dog goes "woof"
  Cat goes "meow"
  Bird goes "tweet"

  And mouse goes "squeek"
  Cow goes "moo"
  Frog goes "croak"
  And the elephant goes "toot"
  Ducks say "quack"
  And fish go "blub"
  And the seal goes "ow ow ow"
  But there's one sound
  That no one knows
  What does the fox say?
  "Ring-ding-ding-ding-dingeringeding!
  Gering-ding-ding-ding-dingeringeding!
  Gering-ding-ding-ding-dingeringeding!"
  What the fox say?
  "Wa-pa-pa-pa-pa-pa-pow!
  Wa-pa-pa-pa-pa-pa-pow!
  Wa-pa-pa-pa-pa-pa-pow!"

  What the fox say?

  "Hatee-hatee-hatee-ho!
  Hatee-hatee-hatee-ho!
  Hatee-hatee-hatee-ho!"
  What the fox say
  "Joff-tchoff-tchoffo-tchoffo-tchoff!
  Tchoff-tchoff-tchoffo-tchoffo-tchoff!
  Joff-tchoff-tchoffo-tchoffo-tchoff!"
  What the fox say
  Big blue eyes
  Pointy nose
  Chasing mice
  And digging holes
  Tiny paws
  Up the hill
  Suddenly you're standing still
  Your fur is red
  So beautiful
  Like an angel in disguise
  But if you meet
  A friendly horse
  Will you communicate by
  Mo-o-o-o-orse?
  Mo-o-o-o-orse?
  Mo-o-o-o-orse?
  How will you speak to that
  Ho-o-o-o-orse?

  Ho-o-o-o-orse?
  Ho-o-o-o-orse?

  What does the fox say?
  "Tchacha-chacha-chacha-chow!
  Tchacha-chacha-chacha-chow!
  Tchacha-chacha-chacha-chow! "
  What does the fox say?
  " Fra-kaka-kaka-kaka-kow!
  Fra-kaka-kaka-kaka-kow!
  Fra-kaka-kaka-kaka-kow! "
  What the does the fox say?
  " A-hee-aee-ha-hee!
  A-hee-aee-ha-hee!
  A-hee-aee-ha-hee! "
  What the fox say?
  " A-oo-oo-oo-ooo!
  Woo-oo-oo-ooo! "
  What does the fox say?
  The secret of the fox
  Ancient mystery
  Somewhere deep in the woods
  I know you're hiding
  What is your sound?
  Will we ever know?
  It'ill always be a mystery
  What do you say?
  You're my guardian angel
  Hiding in the woods
  What is your sound?

  Wa-wa-way-do

  Wub-wid-bid-dum-way-do
  Wa-wa-way-do
  Will we ever know?
  I want to know...(Mama-dum-day-do)
  I want to know...
  I want to know!
  "Abay-ba-da bum-bum bay-do! "
"""))