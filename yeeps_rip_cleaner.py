import json
import os
import shutil
import tkinter
from tkinter import filedialog, messagebox,simpledialog
import sys

settings = {}
folder_path = None
new_path = None
loading_window = None
copy_name = None
loading_text = None

def import_settings():
    global settings
    with open(f"settings.json", "r") as f:
        settings = json.load(f)

def delete_files():
    if "Mesh" in settings["folders_to_keep"] and settings["data"]["delete_lods?"]:
        files = os.listdir(f"{new_path}/Mesh")
        for file in files:
            for phrase in settings["phrases_to_delete"]:
                if phrase.lower() in file.lower():
                    os.remove(f"{new_path}/Mesh/{file}")
                    print(f"deleted {file}")

def get_name():
    global copy_name
    copy_name = simpledialog.askstring("Folder Name?","What do you want the folder to be named?")
    if not copy_name:
        sys.exit()

def copy_folders():
    global new_path,copy_name

    if "copy_location" not in settings["data"]:
        copy_location = filedialog.askdirectory(title="Please select where you want the cleaned folder")
    else:
        copy_location = settings["data"]["copy_location"]
    if not copy_location:
        sys.exit()

    for folder in settings["folders_to_keep"]:
        shutil.copytree(f"{folder_path}/Assets/{folder}", f"{copy_location}/{copy_name}/{folder}", dirs_exist_ok=True)
        print(f"copied {folder}")

    new_path = f"{copy_location}/{copy_name}"

def create_folder(folder_path,take_from,dict):
    try:
        os.mkdir(folder_path)
    except:
        pass
    dont_move = False
    files = os.listdir(take_from)
    if "key_words" in dict:
        for file in files:
            dont_move = False
            for word in dict["key_words"]:
                if word.lower() in file.lower():
                    if "ignore_words" in dict:
                        for ignore_word in dict["ignore_words"]:
                            if ignore_word.lower() in file.lower():
                                dont_move = True

                        if not dont_move:
                            try:
                                shutil.move(f"{take_from}/{file}",folder_path)
                                print(f"moved {file}")
                            except:
                                pass

                    else:
                        try:
                            shutil.move(f"{take_from}/{file}",folder_path)
                            print(f"moved {file}")
                        except:
                            pass
                        break
    elif "ignore_words" in dict:
        for file in files:
            for word in dict["ignore_words"]:
                if word.lower() in file.lower():
                    dont_move = True

                if not dont_move:
                    try:
                        shutil.move(f"{take_from}/{file}",folder_path)
                        print(f"moved {file}")
                    except:
                        pass
                        
    else:
        for file in files:
            try:
                shutil.move(f"{take_from}/{file}",folder_path)
            except:
                pass

#this is a hard coded function. I made it because of how strange the resources folder is
#it pretty much just goes through and extracts anything I deemed useful from the resources folder and then deleted everything else
#you can turn this off in the settings if you wish, but you most likely won't be able to sort anything if you do that
def extract_resources(folder_path):
    files = os.listdir(folder_path)
    for folder in files:
        if ("mapobjects" in folder or "textures" in folder) and "lol" not in folder:
            continue
        else:
            try:
                shutil.rmtree(f"{folder_path}/{folder}")
            except:
                os.remove(f"{folder_path}/{folder}")

    files = os.listdir(folder_path)
    for folder in files:
        if "mapobjects" in folder:
            mapobjects = os.listdir(f"{folder_path}/mapobjects")
            for obj_folder in mapobjects:
                obj_files = os.listdir(f"{folder_path}/mapobjects/{obj_folder}")
                for file in obj_files:
                    if ".json" not in file:
                        if "textures" in file:
                            os.rename(f"{folder_path}/mapobjects/{obj_folder}/{file}",f"{folder_path}/mapobjects/{obj_folder}/g3_textures")
                            file = "g3_textures"
                        try:
                            shutil.move(f"{folder_path}/mapobjects/{obj_folder}/{file}", folder_path)
                        except:
                            pass
            try:
                shutil.rmtree(f"{folder_path}/mapobjects")
            except:
                pass
        if "textures" in folder and "g3" not in folder:
            textures = os.listdir(f"{folder_path}/textures")
            for file in textures:
                if ".json" not in file:
                    try:
                        shutil.move(f"{folder_path}/textures/{file}", folder_path)
                    except:
                        pass
            try:
                shutil.rmtree(f"{folder_path}/textures")
            except:
                pass


def sort_folders():
    top_folder = os.listdir(new_path)
    for folder in top_folder:
        if folder == "Resources" and settings["data"]["extract_resources?"]:
            extract_resources(f"{new_path}/{folder}")
        if folder in settings["sorting"]:

            #bro why did I have to make so many variables lol
            sorting = True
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
            if settings["data"]["delete_copied_folders?"]:
                shutil.rmtree(f"{new_path}/{folder}")
    with open(f"{new_path}/PlsReadMe.txt", "w", encoding="utf-8") as file:
        file.write("These files were sorted with Yeeps Rip Cleaner by LUNCHWARS\nYou can find it here: https://github.com/LUNCHWARS/Yeeps-Rip-Cleaner\n\n")
        file.write("Please include this with your ripped files if you intend on sending them to someone ::)\n\n")
        file.write(f"The author of this sorting preset is {settings["preset_author"]}")

def create_loading_window():
    global loading_window,loading_text
    loading_window = tkinter.Tk()
    loading_window.title("Loading")
    loading_window.geometry("300x100")

    loading_text = tkinter.StringVar(value="Preparing to copy folder\n\nThis may take a bit")

    label = tkinter.Label(loading_window, textvariable=loading_text)
    label.pack()

    loading_window.after(200,do_all_stuff)
    loading_window.mainloop()

def update_loading_text(new_text):
    global loading_text,loading_window
    loading_text.set(f"{new_text}\n\nThis may take a bit")
    loading_window.update_idletasks()

def main():
    global folder_path

    import_settings()

    folder_path = filedialog.askdirectory(title="Please select your rip folder")
    if not folder_path:
        sys.exit()

    if not settings["data"]["i_understand"]:
        messagebox.askokcancel("Do you understand","Warning: This program will copy and sometimes overwrite files on your computer. While I tried to make it not delete anything that it doesn't make itself, it may not be foolproof.\n\nIf you wish to proceed, please update the i_understand setting to be true in settings.json ::)")
        sys.exit()

    get_name()

    create_loading_window()

def do_all_stuff():
    update_loading_text("Copying folders")
    try:
        copy_folders()
    except Exception as error:
        loading_text.set("Couldn't copy files.\nPlease make sure you select the right folder.\nCheck the terminal for more info\n\nYou can close this window")
        print(error)
        while True:
            loading_window.update_idletasks()
            loading_window.mainloop()

    try:
        update_loading_text("Deleting files")
        delete_files()
    except Exception as error:
        loading_text.set("Couldn't delete files.\nCheck the terminal for more info\n\nYou can close this window")
        print(error)
        while True:
            loading_window.update_idletasks()
            loading_window.mainloop()

    try:
        update_loading_text("Sorting folders")
        sort_folders()
    except Exception as error:
        loading_text.set("Couldn't sort files.\nCheck the terminal for more info\n\nYou can close this window")
        print(error)
        while True:
            loading_window.update_idletasks()
            loading_window.mainloop()

    loading_window.destroy()


main()
