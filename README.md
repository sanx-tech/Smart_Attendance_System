🚀 Features

🔍 Real-time face detection & recognition

🧠 128-bit facial encoding for high accuracy

📄 Automatic attendance marking in Excel

🔁 Prevents duplicate attendance

📹 Live webcam feed with name overlay

💾 Auto-save attendance

🏷 Creates new Excel sheet for each lecture

⚡ Fast detection with frame optimization

🛠️ Technologies Used
Technology	Purpose
Python	Core programming language
OpenCV (cv2)	Webcam streaming & drawing boxes
face_recognition	Face encoding, matching & detection
NumPy	Array operations
xlrd, xlwt, xlutils	Excel file reading & writing
Datetime	To insert attendance date
OS	File handling
📂 Project Structure
Face-Recognition-Attendance/
│── dhanush.png
│── siva.png
│── attendance_excel.xls
│── attendance.py
│── README.md

🔧 Installation & Setup
1️⃣ Install required libraries
pip install opencv-python face_recognition numpy xlrd xlwt xlutils

2️⃣ Place known face images

Add images of people you want to recognize (e.g., dhanush.png, siva.png).

3️⃣ Ensure Excel file exists

Create a file named:

attendance_excel.xls

4️⃣ Run the Python script
python attendance.py

▶️ How It Works
🖼️ 1. Load face images

The system loads known images and converts them into face encodings.

📷 2. Start webcam

Live video frames are captured using OpenCV.

🧠 3. Detect & recognize faces

Every frame is analyzed:

Detect faces

Extract encodings

Compare with known encodings

📝 4. Mark attendance

If a known face is recognized:

Mark Present

Save to Excel

Avoid duplicate entries

🔲 5. Display results

It draws rectangles and name labels on the video feed.

❌ 6. Exit system

Press 'q' to save and close the program.

📊 Sample Excel Output
Name/Date	2025-11-27
Dhanush	Present
Siva	Present
🌟 Use Cases

College classrooms

School attendance

Office entry system

Lab/Library entry

Face-based verification

📌 Future Enhancements

Add GUI using Tkinter/PyQt

Store attendance in database/CSV

Use multiple training images per person

Add unknown face logging

Add voice alerts for attendance

🤝 Contributing

Contributions are welcome!
Feel free to open issues or submit pull requests.

📜 License

This project is released under the MIT License.