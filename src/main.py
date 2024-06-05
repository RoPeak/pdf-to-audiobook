# Imports
from tts import tts_engine
from log import logger
from txtHandler import txtHandler

# Global Variables
engine = None
logFile = None
dataHandler = None

def program_init():
    global engine, logFile
    try:
        logFile = logger()
    except:
        print("Error initialising log file")
        return
    try:
        engine = tts_engine()
        logFile.log("TTS engine initialised")
    except:
        logFile.log("Error initialising TTS engine")
        return

def program_close():
    global engine, logFile
    try:
        engine.close()
        logFile.log("TTS engine closed")
    except:
        logFile.log("Error closing TTS engine")
    
    try:
        logFile.close()
    except:
        print("Error closing log file")
        return

def handler_init(mode, file_path):
    global dataHandler

    try:
        if mode == 0:
            dataHandler = txtHandler(file_path)
            logFile.log("Text handler initialised")
    except:
        logFile.log("Error initialising data handler")
        return

def main():
    program_init()

    handler_init(0, "../rsc/Frankenstein.txt")

    program_close()

if __name__ == "__main__":
    main()