import face_recognition
import cv2
import os
import numpy as np

class SimpleFacerec:
    def __init__(self):
        self.known_face_encodings = []
        self.known_face_names = []
        # Resize frame for faster processing
        self.frame_resizing = 0.25  

    def load_encoding_images(self, images_path):
        """
        Load all images from a folder and encode them
        """
        images_path = [os.path.join(images_path, f) for f in os.listdir(images_path)]

        print(f"{len(images_path)} images found.")
        for img_path in images_path:
            img = cv2.imread(img_path)
            rgb_img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

            # Encode
            encodings = face_recognition.face_encodings(rgb_img)
            if len(encodings) > 0:
                encoding = encodings[0]
                self.known_face_encodings.append(encoding)

                # Extract name from filename
                basename = os.path.basename(img_path)
                (name, ext) = os.path.splitext(basename)
                self.known_face_names.append(name)
                print(f"Encoded {name}")
            else:
                print(f"❌ No face found in {img_path}")

    def detect_known_faces(self, frame):
        """
        Detect faces in a frame and compare with known encodings
        """
        small_frame = cv2.resize(frame, (0, 0), fx=self.frame_resizing, fy=self.frame_resizing)
        rgb_small_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)

        # Detect faces
        face_locations = face_recognition.face_locations(rgb_small_frame)
        face_encodings = face_recognition.face_encodings(rgb_small_frame, face_locations)

        face_names = []
        for face_encoding in face_encodings:
            matches = face_recognition.compare_faces(self.known_face_encodings, face_encoding)
            name = "Unknown"

            # Use the closest match
            face_distances = face_recognition.face_distance(self.known_face_encodings, face_encoding)
            if len(face_distances) > 0:
                best_match_index = np.argmin(face_distances)
                if matches[best_match_index]:
                    name = self.known_face_names[best_match_index]

            face_names.append(name)

        # Scale back face locations since we resized
        face_locations = np.array(face_locations)
        face_locations = (face_locations / self.frame_resizing).astype(int)

        return face_locations, face_names
