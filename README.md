# Yeeps-Rip-Cleaner

if you want to watch a video instead of reading, then go here: https://www.youtube.com/watch?v=7CtfuB-Thkc

I created the original version of this because I really didn't like looking through all of the LODs in the Yeeps game files, and then got carried away making it so that it would sort it. However, when I made that version I wasn't really that great at coding, so some of it was made with AI, and it hardly worked. 

Now that I've taken a python class, I decided to come back to it and recreate it from scratch, this time with no AI.(I think anyone with some proper coding experience will be able to tell that this isn't AI just by how bad it's laid out lol)

To use it, you just need to download the yeeps_rip_cleaner.py and the settings.json files. If you don't know how to run python files then you will have to go research that, but if you are new I would recommend either pycharm, or if you want a slightly more lightweight IDE then go for VSCode.

# Running for the first time:
The first thing that's gonna happen is that the script will ask you for your asset rip location. You want to direct it to the folder that contains two other folders named "Assets" and "Assemblies". Do not direct it to the assets folder, as it won't have any idea what is going on. 

The next window you get, is just to make sure you are paying attention and know what you are doing. Please follow the instructions it gives you and then relaunch the script.

Then next window you get, is going to ask you for a name to give the folder of sorted files. You can do anything that is a valid folder name for that.

The next window is going to ask you where you want to put the sorted folder. I would recommend making a special folder for this named something along the lines of Prepared Rips or something. You can have this window skipped altogther by adding "copy_location" to the settings.json file. (See below)

After that, a loading window will appear, and stuff should start getting printed to the terminal. If there is an error, then you can close the loading winow, or use Ctrl + C in the terminal to stop the script.

# How to change the settings:
unless you want to go really in depth in your organization, then you will most like never need to actually modify the code in yeeps_rip_cleaner.py. instead, you edit the settings.json. 

I'm gonna go over all the settings from top to bottom:

"preset_author": This is where you put your name so other people can see who made the incredibley cool and complex sorting preset you made. This is the name that gets put in the credits file.

"data": this is a section that just holds some really specific settings.

"copy_location": This will not be in the preset by default. If you add it to the data section, and then give it a path, then it will skip the popup asking you for a copy location.

"delete_lods?": This determines whether or not the script will delete all the files that contain words from "phrases_to_delete". See below for that. The only reason you would really turn this off would be if you want the lods for some reason.

"extract_resources": Because of how strange the resources folder is laid out, I made a custom function to extract all the useful stuff from it. However, it might delete some of the stuff that you want to look at, so you can disable it if you want. 

"delete_copied_folders": This setting will make it so that once once a copied folder (e.g. "Mesh" or "Texture2D") is done having it's files sorted, it will delete it. if you turn this on, and you don't want a bunch of files to be delete, make sure that you have a catch all subfolder for the copied folder.

"i_understand": This is to make sure that people don't screw up their files and stuff. I also had it there just to make sure people knew how to change settings.

"folders_to_keep": This determines what folder you want to keep from your ripped files. The main four that you will most likely be using are "Mesh", "Resources", "Texture2D", and "AudioClip". 

"phrases_to_delete": These are the words that the script looks for when deleting LODS. You can add any other words if you want to.

"sorting": This is the most important section. This is where you create the file structure for your sorted folders. There is a section below explaining how to set this up. If at any point you are confused, I would recommend looking at the default settings.json sorting pattern as it's a great example of what you can do

# Sorting

First, you make a key with the name of the copied folder that you want to sort (e.g. "Mesh"). You can have as many of these as you want, but they won't do anything unless you are actually copying in a folder with this name.

Then, in inside that key, you can make a folder that you want to sort things into. For example, under "Mesh", I put a "Cosmetics" folder. You can do as many of these as you want.

Next, you can specify some key words. Add a "key_words" key to the folder, and then you attach a list of the words. For the "Cosmetics" folder, I did "cosmetic" and "cosmetc". The second one is because there is one cosmetic that has it's name misspelled. Now, when sorting, the script with put all files from "Mesh" that contain those words, into the "Cosmetics" folder.

Sometimes, you can get some unwanted files in your folder. For example, with the folder we just made, this such as the cosmetics store and changing stations get sorted into our cosmetics. What we can do to fix this is add a "ignore_words" key. It works the same way as the "key_words", but instead it will ignore files with those words. 

One thing to mention about "key_words". If you make a folder that does not have a "key_words" key, then the sorting script will just place every file from the current folder and place it in the new one. This works great for making a catch all type of folder, so that you don't losie any files while you have the "delete_copied_folders" setting on.

Now that you have a Cosmetics folder, you might want to sort some of the cosmetics by their type. We can do this with subfolders. Add a "sub_folders" key to the folder, and then you put in as many folder names as you want (e.g. "Body" or "Hats"). Now, all of these folder names act as their own folders! You could theoretically have an infinite amount of subfolders, but that would take a long time to sort, and even longer to type. 

Another thing to mention: if you make a folder under one category, let's just say "Texture2D", and then you make another with the same name under another, let's say "Resources", then it will make a sort of shared folder. You can see an example of this in the default settings with a folder called "Other Textures".
