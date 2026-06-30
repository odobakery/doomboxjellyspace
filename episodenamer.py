import os.path
import re

def mintwonum(number:int): # formats numbers for jellyfin filename style S01E02 and casts to str
    if number < 10:
        return "0" + str(number)
    return str(number)


# get folder path
folder = input("Video series folder path - press enter for current directory: ")
if folder == '':
    folder = os.getcwd()

# list all files
filenames = os.listdir(folder)
for name in filenames:
    print(name)

# get substring to replace and input the new name
substringreplace = input("Input a common substring contained by all filenames to be cleaned - press enter for all substrings: ")
newname = input("\nInput series name: \nSeason and episode will be appended as \" S01E01\"\n\n")
# input ep number position from right
epnumberposition = input("\nWhich set of digits to extract from filenames for episode numbers? \nDefault is last number in each filename. Input a number, positive to count from the beginning of the filename and negative to count left from the . preceding extension\nEX: for a file 'Show 2006 Season 2 Episode 01 [1080p].mp4' input 3 or -2\n\n")

# clean the input and default to the last number god fucking dammit anime
if epnumberposition.isnumeric():
    epnumberposition = int(epnumberposition)
    if epnumberposition > 1:
        epnumberposition -= 1 # make it the index in the array not the count
else:
    epnumberposition = -1

seasonguess = 1 # default guess that its season 1

thisshow = folder.rsplit("/", 1)[-1] # the name of the episode folder
foldernumlist = re.findall(r'\d+', thisshow) # find a list of digit groups in the folder name

if foldernumlist: # if no numbers found continue otherwise make an informed guess
    if int(foldernumlist[-1]) > 100: # if you got one take the first one that's probably a season number. lower than 100 to avoid encode formats/resolutions
        seasonguess = int(foldernumlist[-1])
    else:
        if int(foldernumlist[-2]) > 100: # only take the next one if its also probably a season number. otherwise fuck it done playing psychic guess season 1
            seasonguess = int(foldernumlist[-2])

season = input("Is this season " + str(seasonguess) + "? Press enter to use " + str(seasonguess) + " or input a number")
if not season.isnumeric():
    season = seasonguess # if enter or text use seasonguess
else:
    season = int(season)

season = abs(season) #negatives wont work

# put it into a string of proper format
seasonstr = mintwonum(season)

verdict = "first" # first run through lists the first five renames that would be made
while (verdict == "rename") or (verdict == "list") or (verdict == "first"):
    index = 1     # counts files
    for filename in filenames: # iterate through the files checking for names including the substring
        if filename.find(substringreplace) != -1:  # if filename includes the string we do stuff
            # extract the original title extension and episode number
            [title, extension] = filename.rsplit('.', 1)
            epnumber = re.findall(r'\d+', title)[epnumberposition]
            epnumber = mintwonum(int(epnumber)) # format as string

            newnamecat = newname + ' S' + seasonstr + "E" + epnumber + '.' + extension # seriesname S01E01.ext

            if verdict == "first":
                if index < 6:
                    print("File " + str(index) + ": " + filename + "\nRenamed: " + newnamecat)
                index += 1
            if verdict == "rename":
                oldnamepath = os.path.join(folder, filename)
                newnamepath = os.path.join(folder, newnamecat)  # prepare the new filename incl path:
                os.rename(oldnamepath, newnamepath)
            if verdict == "list":
                print("File " + str(index) + ": " + filename + "\nRenamed: " + newnamecat)
                index += 1

    if verdict == "rename":
        print("Done")
        break

    print("\nRenaming " + str(index-1) + ' files in ' + folder)
    verdict = (input("\nIf this is correct, type \"rename\". To see full set of changes type \"list\". Input anything else to quit  "))




