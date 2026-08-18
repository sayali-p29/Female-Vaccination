from tkinter import *
import database
from female_vaccination_page import FemaleVaccinationSystem

# Initialize database
database.connect()

# Create main window
window = Tk()

# Launch the comprehensive female vaccination system
app = FemaleVaccinationSystem(window)

# Run the application
window.mainloop()