from PIL import Image, ImageStat
import os
import cv2

image_path = r'C:\Users\sudar\OneDrive\Pictures\Camera Roll'

class ImageAnalyser:
    def __init__(self, image_path: str) -> None:
        self.image_path = image_path
        self.image = Image.open(image_path)

    def show_basic_info(self) -> None:
        print("Image Path:", self.image_path)
        print("Format:", self.image.format)
        print("Size:", self.image.size)
        print("Mode:", self.image.mode)

    def analyse_brightness(self) -> None:
        grayscale_image = self.image.convert("L")
        stat = ImageStat.Stat(grayscale_image)
        brightness = stat.mean[0]

        print("Average Brightness:", round(brightness, 2))

        if brightness < 85:
            print("Image is dark")
        elif brightness < 170:
            print("Image has normal brightness")
        else:
            print("Image is bright")

    def analyse_colours(self) -> None:
        rgb_image = self.image.convert("RGB")
        stat = ImageStat.Stat(rgb_image)

        red, green, blue = stat.mean

        print("Average Red:", round(red, 2))
        print("Average Green:", round(green, 2))
        print("Average Blue:", round(blue, 2))

        if red > green and red > blue:
            print("Image is mostly reddish")
        elif green > red and green > blue:
            print("Image is mostly greenish")
        elif blue > red and blue > green:
            print("Image is mostly bluish")
        else:
            print("Image has balanced colours")

    def blurry(self)-> None:
        grayscale = self.image.convert("L")
        stat = ImageStat.Stat(grayscale)
        variance = stat.var[0]
        print (f'Variance is {round(variance,2)}')

        if variance < 500:
            print("Blurry")
        else:
             print("Not Blurry")
    
    def detect_faces(self) -> None:

        image_cv = cv2.imread(self.image_path)
        gray = cv2.cvtColor(image_cv, cv2.COLOR_BGR2GRAY)

        face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
        )

        eye_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_eye.xml"
        )

        faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.2,
        minNeighbors=10,
        minSize=(120, 120)
        )

        real_faces = 0

        for (x, y, w, h) in faces:
            face_area = gray[y:y+h, x:x+w]

            eyes = eye_cascade.detectMultiScale(
                face_area,
                scaleFactor=1.1,
                minNeighbors=8,
                minSize=(20, 20)
            )

            if len(eyes) >= 1:
                real_faces += 1

        print(f"Possible faces detected: {len(faces)}")
        print(f"Verified faces with eyes: {real_faces}")

        if real_faces > 0:
            print("This image contains real face(s)")
        else:
            print("No real face detected")

        # image_cv = cv2.imread(self.image_path)

        # gray = cv2.cvtColor(image_cv, cv2.COLOR_BGR2GRAY)

        # face_cascade = cv2.CascadeClassifier(
        # cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
        # )

        # faces = face_cascade.detectMultiScale(
        #     gray,
        #     scaleFactor=1.1,
        #     minNeighbors=8,
        #     minSize=(100,100)
        # )

        # print(f"Faces detected: {len(faces)}")

        # if len(faces) > 0:
        #     print("This image contains face(s)")
        # else:
        #     print("No faces detected")
    def visualise_face_detection(self) -> None:   

        image_cv = cv2.imread(self.image_path)

        gray = cv2.cvtColor(image_cv, cv2.COLOR_BGR2GRAY)

        face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
        )

        eye_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + "haarcascade_eye.xml"
        )

        faces = face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.2,
            minNeighbors=10,
            minSize=(120, 120)
        )

        for (x, y, w, h) in faces:

        # Draw GREEN rectangle around detected face
            cv2.rectangle(
                image_cv,
                (x, y),
                (x + w, y + h),
                (0, 255, 0),
                3
             )

            face_area_gray = gray[y:y+h, x:x+w]
            face_area_color = image_cv[y:y+h, x:x+w]

            eyes = eye_cascade.detectMultiScale(
                face_area_gray,
                scaleFactor=1.1,
                minNeighbors=8
            )

            for (ex, ey, ew, eh) in eyes:

            # Draw BLUE rectangles around eyes
                cv2.rectangle(
                    face_area_color,
                    (ex, ey),
                    (ex + ew, ey + eh),
                    (255, 0, 0),
                    2
                )

        cv2.imshow("Face Detection Debug", image_cv)

        cv2.waitKey(0)

        cv2.destroyAllWindows()

def main():
    folder_path = r"C:\Users\sudar\OneDrive\Pictures\Camera Roll"
    supported_extensions = (".jpg",".jpeg",".png")
    

    for file_name in os.listdir(folder_path):
        if file_name.lower().endswith(supported_extensions):

            full_path = os.path.join(folder_path,file_name)
            analyser = ImageAnalyser(full_path)
            # analyser.show_basic_info()
            # analyser.analyse_brightness()
            # analyser.analyse_colours()
            # analyser.blurry()
            analyser.detect_faces()
            analyser.visualise_face_detection()


if __name__ == "__main__":
    main()