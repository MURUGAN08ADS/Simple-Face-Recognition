Face Recognition using OpenCV & Face Recognition Library

This project demonstrates a simple real-time face recognition system using OpenCV and the face_recognition library in Python. The program detects faces from a live webcam feed and matches them with pre-encoded faces stored in an images/ folder.

🚀 Features

Detects faces in real-time using webcam.

Matches detected faces with pre-encoded known faces.

Draws bounding boxes and labels with the person’s name.

Easy to add new faces (just drop them in the images/ folder).

📂 Project Structure
📦 FaceRecognitionProject
 ┣ 📂 images/             # Folder containing known face images
 ┣ 📜 simple_facerec.py   # Helper class for encoding & detecting faces
 ┣ 📜 main.py             # Main file (uploaded code)
 ┣ 📜 README.md           # Project documentation

⚙️ Installation

Clone this repository:

git clone https://github.com/yourusername/FaceRecognitionProject.git
cd FaceRecognitionProject


Install required dependencies:

pip install opencv-python face-recognition

▶️ Usage

Place images of known persons inside the images/ folder.

Example: images/person1.jpg, images/person2.png

The filename will be used as the person’s label.

Run the program:

python main.py


The webcam will open, and if a known face is detected, it will display a green rectangle and the name.

📝 Code Explanation (main.py)

SimpleFacerec loads and encodes images from the images/ folder.

Captures frames using cv2.VideoCapture(0).

Calls detect_known_faces(frame) to find and recognize faces.

Draws a rectangle and label (name) around the face.

Press ESC to exit.

📸 Example Output

✅ Webcam preview with detected face and name label.

[ Webcam frame showing a person’s face with green rectangle & label ]

🛠️ Requirements

Python 3.7+

OpenCV

face_recognition

dlib (automatically installed with face_recognition)

📌 Notes

Works best with clear, front-facing images.

The more images you add per person, the better recognition accuracy.

Performance depends on your system’s camera and CPU.

📄 License

This project is open-source and available under the MIT License.