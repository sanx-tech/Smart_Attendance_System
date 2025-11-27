import cv2

cam_port = 1
cam = cv2.VideoCapture(cam_port)

inp = input("Enter person name: ")

while True:
    ret, image = cam.read()

    if not ret:
        print("No image detected. Please try again.")
        break

    cv2.imshow(inp, image)

    # Wait for key press (1ms)
    if cv2.waitKey(1) & 0xFF == ord('s'):  
        cv2.imwrite(inp + ".png", image)
        print("Image saved as " + inp + ".png")
        break

cam.release()
cv2.destroyAllWindows()
