import tkinter as tk
from tkinter import filedialog
from log import Logger


def setup_GUI():
    try:
        global root
        root = tk.Tk()
        root.title("Audiobook Generator")
        root.geometry("500x500")
        root.resizable(False, False)
        open_button = tk.Button(root, text="Open a File", command=select_file)
        open_button.pack(expand=True)
        logger.log("GUI initialised")
    except Exception as e:
        logger.log("ERROR opening GUI: " + str(e))


def select_file():
    file_path = filedialog.askopenfilename()
    print(file_path)
    file_type = file_path.split('.')[-1]
    match file_type:
        case 'pdf':
            logger.log("PDF file selected")
        case 'txt':
            logger.log(".txt file selected")
        case _:
            logger.log("Unrecognised file type")


def main():
    # Initialise logger
    global logger
    logger = Logger()

    # Initialise GUI
    setup_GUI()

    # Start application
    root.mainloop()


if __name__ == "__main__":
    main()
