class txtHandler:
    def __init__(self, file_path):
        self.file = file_path
        self.line = -1
        try:
            with open(self.file, 'r') as f:
                self.text = f.read().splitlines()
        except:
            print("Error reading text file")
            return
    
    def get_text(self):
        return self.text

    def get_line(self, line):
        return self.text[line]

    def get_next_line(self):
        if self.line < len(self.text):
            self.line += 1
            return self.text[self.line]
        else:
            return None

    def get_line_count(self):
        return len(self.text)
    
    def reset(self):
        self.line = -1