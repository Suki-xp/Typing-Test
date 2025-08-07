import sys 
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QApplication, QWidget, QHBoxLayout, QLineEdit, QLabel
from PyQt6.QtGui import QPixmap
import random

#This is the class that will display the collection of text on the screen 
#it highlights the correctly typed respectively as green or red, and speeds up the time the more user gets correct
#when timer ends program should transition to the data file(it can be blank for now that is fine)

total_words = []

class WordGenerator():
    def __init__(self, filepath):
        self.words = total_words
        self.index = 0
        with open(filepath, 'r') as file:
            for row in file:
                self.words.append(row.strip()) #Adds those random words into an collection that is randomly shuffled afterwards
        random.shuffle(self.words)

        self.text = ""
        self.text_label = None
        self.text_input = None
    
    #Limits how many words will be on the screen at a given time
    def display_words(self, n=10):
        # give 10 words at a time
        text_group = self.words[self.index:self.index + n]
        self.index += n
        self.current_text = " ". join(text_group)
        return self.current_text
    
    #This is the method that links the call of the text together with the live error handling
    #(of the green and red marked measures)
    def linking(self, label: QLabel, input: QLineEdit):
        self.text_label = label
        self.text_input = input
        self.text_input.textChanged.connect(self.typed_words) #The method call for user input
    
    def typed_words(self):
        get_text = self.text_input.text() #gets the text
        spacing = ""
        #Iterate over and will check once a space is detected after the user has written the word and will mark either green or red
        for i, char in enumerate(get_text):
            if i >= len(self.current_text):
                break
            if char == self.current_text[i]:
                spacing += f'<span style="color: green;">{char}</span>'
            else:
                spacing += f'<span style="color: red;">{char}</span>'
        #otherwise the other untypec words will be gray
        if len(get_text) < len(self.current_text):
            in_progress = self.current_text[len(get_text):]
            spacing += f'<span style="color: gray;">{in_progress}</span>'
                
        self.text_label.setText(spacing) #updates the text, where call in game_screen displays the changes
        
if __name__ == "__main__":
    WordGenerator("randomwords.txt")