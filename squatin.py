import mediapipe as mp
import tkinter as tk
from tkinter import filedialog
import cv2 as c 
import webbrowser



def analyze_video():
    file_path = filedialog.askopenfilename()

    if not file_path:
        return

analyze_video()