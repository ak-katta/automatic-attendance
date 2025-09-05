# 📸 Automatic Attendance System

A modern, web-based automatic attendance system built with Streamlit and computer vision. This application uses face recognition technology to automatically mark attendance for registered individuals.

## ✨ Features

- **Face Recognition**: Automatic detection and recognition of registered faces
- **Real-time Attendance**: Mark attendance using camera input
- **User Management**: Upload and manage known faces
- **Attendance Tracking**: View and export attendance records
- **Beautiful UI**: Modern, responsive interface with Streamlit
- **Data Export**: Download attendance records as CSV files
- **Statistics**: View attendance analytics and charts

## 🚀 Quick Start

### Prerequisites

- Python 3.7 or higher
- Webcam (for live attendance marking)
- Clear photos of people to register

### Installation

1. **Clone or download this project**

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   streamlit run app.py
   ```

4. **Open your browser**
   Navigate to `http://localhost:8501`

## 📖 How to Use

### 1. Register People
- Go to the "Upload Faces" page
- Upload clear, front-facing photos of people
- Enter their names
- The system will automatically detect faces and save them

### 2. Mark Attendance
- Go to the "Live Attendance" page
- Use your camera to take a photo
- The system will recognize registered faces and mark attendance
- Each person can only mark attendance once per day

### 3. View Records
- Go to the "View Attendance" page
- Select a date to view attendance records
- Download attendance data as CSV files
- View attendance statistics and charts

### 4. Manage System
- Use the "Settings" page to manage the system
- Clear attendance records if needed
- Reload known faces after adding new people

## 🏗️ Project Structure

```
projectB/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
├── known_faces/          # Directory for registered face images
├── attendance.csv        # Attendance records (created automatically)
└── .gitignore           # Git ignore file
```

## 🔧 Technical Details

### Technologies Used
- **Streamlit**: Web application framework
- **OpenCV**: Computer vision and image processing
- **face_recognition**: Face detection and recognition library
- **Pandas**: Data manipulation and analysis
- **PIL**: Image processing
- **NumPy**: Numerical computing

### Key Components

1. **AttendanceSystem Class**: Core logic for face recognition and attendance tracking
2. **Face Recognition**: Uses dlib-based face recognition for accurate identification
3. **Data Management**: CSV-based storage for attendance records
4. **User Interface**: Multi-page Streamlit application with navigation

### Face Recognition Process
1. Load known face encodings from registered images
2. Capture image from camera
3. Detect faces in the captured image
4. Compare detected faces with known encodings
5. Mark attendance for recognized individuals

## 📊 Data Format

### Attendance Records (attendance.csv)
```csv
Name,Date,Time
John Doe,2024-01-15,09:30:15
Jane Smith,2024-01-15,09:35:22
```

### Known Faces Directory
- Store face images in `known_faces/` directory
- Use clear, front-facing photos
- Supported formats: JPG, JPEG, PNG
- Filename should be the person's name (e.g., `john_doe.jpg`)

## 🛠️ Customization

### Adjusting Recognition Sensitivity
In `app.py`, modify the tolerance parameter in the `process_frame` method:
```python
matches = face_recognition.compare_faces(self.known_face_encodings, face_encoding, tolerance=0.6)
```
- Lower values (0.4-0.5): More strict matching
- Higher values (0.6-0.7): More lenient matching

### Changing File Paths
Modify these variables in the `AttendanceSystem` class:
```python
self.attendance_file = "attendance.csv"
self.known_faces_dir = "known_faces"
```

## 🔒 Privacy and Security

- All face data is stored locally on your machine
- No data is sent to external servers
- Attendance records are stored in plain CSV format
- You can delete face images and attendance records at any time

## 🐛 Troubleshooting

### Common Issues

1. **"No face detected" error**
   - Ensure the photo is clear and well-lit
   - Make sure the face is clearly visible and front-facing
   - Try uploading a different photo

2. **Face recognition not working**
   - Check that face_recognition library is properly installed
   - Ensure you have sufficient lighting
   - Try adjusting the tolerance parameter

3. **Camera not working**
   - Check camera permissions in your browser
   - Ensure no other application is using the camera
   - Try refreshing the page

4. **Installation issues**
   - Make sure you have Python 3.7+
   - Install Visual Studio Build Tools (Windows)
   - Use conda instead of pip if having issues with face_recognition

### Installation on Windows
If you encounter issues installing `face_recognition` on Windows:

1. Install Visual Studio Build Tools
2. Use conda:
   ```bash
   conda install -c conda-forge dlib
   pip install face_recognition
   ```

## 📈 Future Enhancements

- [ ] Real-time video streaming
- [ ] Multiple camera support
- [ ] Database integration (SQLite/PostgreSQL)
- [ ] Email notifications
- [ ] Attendance reports and analytics
- [ ] Mobile app integration
- [ ] Cloud storage for face data
- [ ] Advanced security features

## 🤝 Contributing

Feel free to contribute to this project by:
- Reporting bugs
- Suggesting new features
- Submitting pull requests
- Improving documentation

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- [face_recognition](https://github.com/ageitgey/face_recognition) library
- [Streamlit](https://streamlit.io/) for the web framework
- [OpenCV](https://opencv.org/) for computer vision capabilities

---

**Note**: This system is designed for educational and small-scale use. For production environments, consider additional security measures and data protection compliance.
