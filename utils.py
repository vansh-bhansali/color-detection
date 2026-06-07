import cv2

def view_img(img):
    if isinstance(img, str):        # if a path is passed, load it
        img = cv2.imread(img)
        if img is None:
            print(f"Could not load image")
            return
    cv2.imshow("image", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


def view_video(video_path, fps=25):
    video = cv2.VideoCapture(video_path)
    if not video.isOpened():
        print(f"Could not open video: {video_path}")
        return
    delay = int(1000 / fps)
    while True:
        ret, frame = video.read()
        if not ret:
            break
        cv2.imshow("video", frame)
        if cv2.waitKey(delay) & 0xFF == ord("q"):
            break
    video.release()
    cv2.destroyAllWindows()


def open_webcam(cam_num=0, fps=25, flip=True):
    webcam = cv2.VideoCapture(cam_num)
    if not webcam.isOpened():
        print(f"Could not open webcam: {cam_num}")
        return
    delay = int(1000 / fps)
    while True:
        ret, frame = webcam.read()
        if not ret:
            break
        if flip:
            frame = cv2.flip(frame, 1)
        cv2.imshow("webcam", frame)
        if cv2.waitKey(delay) & 0xFF == ord("q"):
            break
    webcam.release()
    cv2.destroyAllWindows()