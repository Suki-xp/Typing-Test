import sys 
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QApplication, QMainWindow, QLabel, QPushButton, QHBoxLayout, QWidget, QStackedWidget, QVBoxLayout, QLineEdit
from PyQt6.QtGui import QPixmap #For image imports
from typer.framework.text import WordGenerator

#This is framework of the main GUI for the app, bring together the files of the data, and text to 
#create the thing
class AppScreens(QMainWindow):
    def __init__(self):
        super().__init__() #Basically makes the self the reference, for the main window so any notation or addition to it will reference that
        #meaning that only the methods should really be defined and stuff you want to keep permanent through, other changes made to other screens 
        #or other edits need to declared seperate as such
        self.setWindowTitle("Grass toucher test")
        self.setGeometry(500, 500, 500, 500)

        #The reference files of the all words that are randomly generated
        self.word_generator = WordGenerator("randomwords.txt")

        #the typing detection for the user
        self.words_labels = QLabel()
        self.keys_typed = QLineEdit()

        #creating new page reference when start button is clicked
        #which needs to add the values to them, by defining them
        self.next_screen = QStackedWidget()
        self.setCentralWidget(self.next_screen)

        #To store the defined screens and then reference them later from the other defined methods
        self.first_screen = self.start_screen() 
        self.second_screen = self.game_screen()
        #self.third_screen = self.results_screen()

        #Adding both to the stack to be called
        self.next_screen.addWidget(self.first_screen)
        self.next_screen.addWidget(self.second_screen)
        #The end results screen with data: self.next_screen.addWidget(self.third_screen)

        #Then we move to show the start_screen first which will then transition to the game_screen once next is pressed
        self.next_screen.setCurrentWidget(self.first_screen)

        self.show()

    def start_screen(self):
        total_widget = QWidget()
        total_layout = QHBoxLayout()

        start_text = QLabel("<h1> Lets test that speed vro 🥀 </h1>", self)
        start_text.setAlignment(Qt.AlignmentFlag.AlignCenter) #We need to use allign commands now not the move and set geometry

        #Image creation and setting
        image_label = QLabel(self)
        image_create = QPixmap("images\image_1.png") 
        image_label.setPixmap(image_create)

        #creating buttons, declare the seperation like this
        start_button = QPushButton("Start")
        start_label = QHBoxLayout()
        start_label.addWidget(start_button) #adds to thes screen

        end_button = QPushButton("Exit")
        end_label = QHBoxLayout()
        end_label.addWidget(end_button)

        button_label_start = QWidget(self)
        button_label_end = QWidget(self)
        button_label_start.setLayout(start_label)
        button_label_end.setLayout(end_label)

        #Moving to the game screen when start clicked
        #ending program when exit clicked
        start_button.clicked.connect(lambda: self.next_screen.setCurrentWidget(self.second_screen))
        end_button.clicked.connect(self.close)

        #Total screen layout(the frame of the screen with everything basically)
        total_layout.addWidget(start_text)
        total_layout.addWidget(image_label)
        total_layout.addWidget(start_button)
        total_layout.addWidget(end_button)

        total_widget.setLayout(total_layout)
        return total_widget

    #For adding the other game/data-end screen when game finishes
    def game_screen(self):
        game_screen = QWidget()
        game_screen_label = QLabel()
        game_screen_layout = QVBoxLayout()

        #Call reference for the typing, parsing the file of the randomwords.txt onto the screen at the same tiem
        self.words_labels.setWordWrap(True)
        self.keys_typed.clear()

        reference_text = self.word_generator.display_words(10)
        self.words_labels.setText(reference_text)

        game_screen_image = QPixmap("images\image_6.png")
        game_screen_label.setPixmap(game_screen_image)
        game_screen_layout.addWidget(QLabel("<h2> Type away •⩊• </h2>"))
        game_screen_layout.addWidget(game_screen_label)
        #Defines the order of the stuff we add to the screens
        game_screen_layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        #The call to reference the text on the screen to be typed
        game_screen_layout.addWidget(self.words_labels)
        game_screen_layout.addWidget(self.keys_typed)

        #Linking the text box and label to the words generated 
        self.word_generator.linking(self.words_labels, self.keys_typed)

        game_screen.setLayout(game_screen_layout) #Adds it all to screen
        return game_screen

if __name__ == "__main__":
    app = QApplication(sys.argv)
    start_window = AppScreens()
    sys.exit(app.exec())