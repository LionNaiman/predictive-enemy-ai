import csv


class DataRecorder:
    
    def __init__(self, filename):
        self.file = open(filename, 'w', newline='')
        self.writer = csv.writer(self.file)
        self.writer.writerow(['timestamp', 'player_x', 'player_y'])  # Write header row

    def record(self, timestamp, player_x, player_y):
        self.writer.writerow([timestamp, player_x, player_y])  # Write data row
    

    def close(self):
        self.file.close()  # Close the file when done