import cv2
import time
import tkinter as tk
from threading import Thread

# Load the face cascade classifier
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

# Initialize the video capture object
video = cv2.VideoCapture(0)

# Flag to stop the video capture
stop_capture = True

# Default blur color
blur_color = (47, 85, 23)

# Default text
text = "Hello"

def capture_video():
    global stop_capture
    while not stop_capture:
        # Read a frame from the video
        check, frame = video.read()

        if not check:
            break
        # Convert the frame to grayscale
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # Detect faces in the grayscale frame
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)

        # Iterate over the detected faces
        for (x, y, w, h) in faces:
            # Draw a rectangle around the face
            cv2.rectangle(frame, (x, y), (x+w, y+h), blur_color, 2)

            # Blur the face region
            frame[y:y+h, x:x+w] = cv2.medianBlur(frame[y:y+h, x:x+w], 35)

            # Add the text above the face
            cv2.putText(frame, text, (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (36,255,12), 2)

        # Display the output
        cv2.imshow("AI winter project", frame)

        # Wait for a key press
        key = cv2.waitKey(1)

        # Exit on 'q' key press
        if key == ord('q'):
            stop_capture = True

def start_capture_video():
    global stop_capture
    if stop_capture == True:
       stop_capture = False
       cv2.destroyAllWindows()
       thread = Thread(target=capture_video)
       thread.start()

def change_blur_color():
    global blur_color
    blur_color = (int(blue_slider.get()), int(green_slider.get()), int(red_slider.get()))

def change_text():
    global text
    text = text_entry.get()

def main():
    global red_slider, green_slider, blue_slider, text_entry

    # Create a GUI window
    root = tk.Tk()
    root.title("Face Detection")

    # Create a frame for the blur color sliders
    blur_color_frame = tk.Frame(root)
    blur_color_frame.pack()

    # Create labels and sliders for the blur color
    tk.Label(blur_color_frame, text="Red").pack(side=tk.LEFT)
    red_slider = tk.Scale(blur_color_frame, from_=0, to=255, orient=tk.HORIZONTAL, command=lambda x: change_blur_color())
    red_slider.set(47)
    red_slider.pack(side=tk.LEFT)

    tk.Label(blur_color_frame, text="Green").pack(side=tk.LEFT)
    green_slider = tk.Scale(blur_color_frame, from_=0, to=255, orient=tk.HORIZONTAL, command=lambda x: change_blur_color())
    green_slider.set(85)
    green_slider.pack(side=tk.LEFT)

    tk.Label(blur_color_frame, text="Blue").pack(side=tk.LEFT)
    blue_slider = tk.Scale(blur_color_frame, from_=0, to=255, orient=tk.HORIZONTAL, command=lambda x: change_blur_color())
    blue_slider.set(23)
    blue_slider.pack(side=tk.LEFT)

    # Create a frame for the text entry
    text_frame = tk.Frame(root)
    text_frame.pack()

    # Create a label and entry for the text
    tk.Label(text_frame, text="Text").pack(side=tk.LEFT)
    text_entry = tk.Entry(text_frame)
    text_entry.insert(0, "Hello")
    text_entry.pack(side=tk.LEFT)

    # Create a button to update the text
    update_text_button = tk.Button(text_frame, text="Update", command=change_text)
    update_text_button.pack(side=tk.LEFT)

    # Create a button to start the video capture
    start_button = tk.Button(root, text="Start", command=start_capture_video)
    start_button.pack()

    # Create a label to display the exit message
    tk.Label(root, text="Press 'q' to exit").pack()

    # Start the GUI event loop
    root.mainloop()

    # Release the video capture object
    video.release()

    # Close all OpenCV windows
    cv2.destroyAllWindows()

main()