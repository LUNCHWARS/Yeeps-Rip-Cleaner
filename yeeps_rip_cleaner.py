import json
import os
import shutil
from tkinter import filedialog, messagebox,simpledialog
import sys

settings = {}
folder_path = None
new_path = None

def import_key_words():
    global settings
    with open(f"settings.json", "r") as f:
        settings = json.load(f)

def save_key_words():
    with open("settings.json","w") as f:
        json.dump(settings, f,indent=3)

def delete_files():
    if "Mesh" in settings["folders_to_keep"] and settings["data"]["delete_lods?"]:
        files = os.listdir(f"{new_path}/Mesh")
        for file in files:
            for phrase in settings["phrases_to_delete"]:
                if phrase.lower() in file.lower():
                    os.remove(f"{new_path}/Mesh/{file}")
                    print(f"deleted {file}")

def copy_folders():
    global new_path

    if "copy_location" not in settings["data"]:
        copy_location = filedialog.askdirectory(title="Please select where you want the cleaned folder")

        userinput = messagebox.askyesno("Save location?","Would you like to save this location as your default export location?",icon='question')
        if userinput:
            settings["data"]["copy_location"] = copy_location
            save_key_words()
    else:
        copy_location = settings["data"]["copy_location"]

    copy_name = simpledialog.askstring("Folder Name?","What do you want the folder to be named?")
    if not copy_name:
        sys.exit()

    for folder in settings["folders_to_keep"]:
        shutil.copytree(f"{folder_path}/Assets/{folder}", f"{copy_location}/{copy_name}/{folder}", dirs_exist_ok=True)

    new_path = f"{copy_location}/{copy_name}"

def create_folder(folder_path,take_from,dict):
    os.mkdir(folder_path)
    dont_move = False
    files = os.listdir(take_from)
    if "key_words" in dict:
        for file in files:
            for word in dict["key_words"]:
                if word.lower() in file.lower():
                    if "ignore_words" in dict:
                        for word in dict["ignore_words"]:
                            if word.lower() not in file.lower():
                                try:
                                    shutil.move(f"{take_from}/{file}",folder_path)
                                except:
                                    pass
                    else:
                        try:
                            shutil.move(f"{take_from}/{file}",folder_path)
                        except:
                            pass
    elif "ignore_words" in dict:
        for file in files:
            for word in dict["ignore_words"]:
                if word.lower() not in file.lower():
                    try:
                        shutil.move(f"{take_from}/{file}",folder_path)
                    except:
                        pass
    
    else:
        for file in files:
            try:
                shutil.move(f"{take_from}/{file}",folder_path)
            except:
                pass


def sort_folders():
    sorting = True
    top_folder = os.listdir(new_path)
    for folder in top_folder:
        if folder in settings["sorting"]:

            #bro why did I have to make so many variables lol
            top_level = settings["sorting"][folder]
            current_level = top_level
            level_counts = [0]
            stored_levels = {}
            level = 0
            go_down = False
            new_folder = None
            level_paths = [f"{new_path}"]
            new_folder_path = None
            while sorting:
                if go_down:
                    stored_levels[level] = current_level
                    current_level = current_level[new_folder]["sub_folders"]
                    level += 1
                    if len(level_counts) < level + 1:
                        level_counts.append(0)
                    else:
                        level_counts[level] = 0

                    if len(level_paths) < level + 1:
                        level_paths.append(new_folder_path,)
                    else:
                        level_paths[level] = new_folder_path

                    go_down = False


                if level_counts[level] + 1 > len(current_level):
                    if not current_level == top_level:
                        current_level = stored_levels[level - 1]
                        level_counts[level] = 0
                        level -= 1
                        continue
                    else:
                        sorting = False
                        continue


                new_folder = list(current_level.keys())[level_counts[level]]

                new_folder_path = f"{level_paths[level]}/{new_folder}"

                if current_level == top_level:
                    take_from = f"{new_path}/{folder}"
                else:
                    take_from = level_paths[level]

                create_folder(new_folder_path,take_from,current_level[new_folder])

                if "sub_folders" in current_level[new_folder]:
                    go_down = True
                    level_counts[level] += 1
                    continue

                level_counts[level] += 1


def main():
    global folder_path

    import_key_words()

    folder_path = filedialog.askdirectory(title="Please select your rip folder")
    if not folder_path:
        sys.exit()

    copy_folders()

    delete_files()

    sort_folders()
    

main()