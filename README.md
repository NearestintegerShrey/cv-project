# Real-Time Face Detection & Blurring GUI

Real-Time Face Blurring with **OpenCV**, a **Tkinter** control panel, and customisable bounding box colours and text labels while the programme is running.

A computer vision script built in Class 10 (January 2025) that detects faces in real time and applies a blur filter to anonymize them.

It also gives the user an option to display their choice of **"Message they wish to convey towards the world"**, strictly displayed over their detected face using OpenCV (`cv2`), while letting them personalize the edges of the blurred rectangle by adjusting three parameters corresponding to *Red*, *Green*, and *Blue* values.

## Inspiration for building this
- The inspiration basically came after reading about OpenCV in our class 10^th CBSE AI 417, I thought why create those boring programmes, and why not have some fun messing around with `OpenCv(cv2)`.
## Future Improvements
- **Regular $n$-gon Blur Masks:** Add support for circular blur masks and customizable regular $n$-sided polygons (allowing users to adjust $n$ via the GUI to switch between triangles, hexagons, circles, and other shapes).
- **Freehand-to-$n$-gon Shape Approximation:** Let users draw any closed freehand figure on screen, approximate it into the closest $N$-sided polygon based on the user's chosen $N$, and map that custom polygon mask onto the detected face blur. I would like to try it through *coordinate geometry* or have a fun maths weekend instead with Calculus.
- **P.S.** Finally applying calculus somewhere other than physics.
## Features
- **Real-Time Face Detection & Blurring:** Uses OpenCV's Haar Cascade classifier to detect faces from a live webcam feed and applies a median blur over each detected face.
- **Customizable Rectangular Border Edges:** Personalize the edges of the blurred rectangular frame according to your preference by adjusting three live sliders corresponding to *Red*, *Green*, and *Blue* values.
- **Interactive Tkinter GUI:** Includes a control window to start the video stream without freezing the interface (powered by Python's `threading` module).
- **Custom Overlay Text:** Type custom text into the GUI and click **Update** to change the label displayed above detected faces.

## How It Works
- Uses OpenCV's Haar Cascade classifier (`haarcascade_frontalface_default.xml`) to detect human faces from a video feed.
- Applies a median blur over the detected facial regions while keeping the rest of the frame untouched.

## Tech Stack
- **Python**
- **OpenCV (`cv2`)**
- **Tkinter** — Desktop GUI controls, RGB sliders, and text input
- **Threading** — Keeps the GUI responsive while the webcam feed runs

## Setup & Usage
1. Install OpenCV:
   ```bash
   pip install opencv-python
   ```
2. Run the script:
   ```bash
   python "face blur.py"
   ```
3. Click **Start** in the control window to launch the webcam feed, adjust the sliders or label text as needed, and press **`q`** on the video window to exit.
