import streamlit as st
import cv2
import face_recognition
import numpy as np
import pandas as pd
from datetime import datetime
import os
import csv
from PIL import Image
import time

# Page configuration
st.set_page_config(
    page_title="Automatic Attendance System",
    page_icon="📸",
    layout="wide"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .sub-header {
        font-size: 1.5rem;
        color: #2c3e50;
        margin-bottom: 1rem;
    }
    .success-box {
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        border-radius: 5px;
        padding: 1rem;
        margin: 1rem 0;
    }
    .info-box {
        background-color: #d1ecf1;
        border: 1px solid #bee5eb;
        border-radius: 5px;
        padding: 1rem;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

class AttendanceSystem:
    def __init__(self):
        self.known_face_encodings = []
        self.known_face_names = []
        self.attendance_file = "attendance.csv"
        self.known_faces_dir = "known_faces"
        self.load_known_faces()
        
    def load_known_faces(self):
        """Load known faces from the known_faces directory"""
        if not os.path.exists(self.known_faces_dir):
            os.makedirs(self.known_faces_dir)
            st.info(f"Created {self.known_faces_dir} directory. Please add face images there.")
            return
            
        for filename in os.listdir(self.known_faces_dir):
            if filename.endswith((".jpg", ".jpeg", ".png")):
                name = os.path.splitext(filename)[0]
                image_path = os.path.join(self.known_faces_dir, filename)
                image = face_recognition.load_image_file(image_path)
                face_encodings = face_recognition.face_encodings(image)
                
                if face_encodings:
                    self.known_face_encodings.append(face_encodings[0])
                    self.known_face_names.append(name)
                    st.success(f"Loaded face for: {name}")
                else:
                    st.warning(f"No face found in {filename}")
    
    def mark_attendance(self, name):
        """Mark attendance for a person"""
        now = datetime.now()
        date_string = now.strftime('%Y-%m-%d')
        time_string = now.strftime('%H:%M:%S')
        
        # Check if attendance already marked today
        if os.path.exists(self.attendance_file):
            df = pd.read_csv(self.attendance_file)
            today_attendance = df[(df['Name'] == name) & (df['Date'] == date_string)]
            if not today_attendance.empty:
                return False, "Attendance already marked today"
        
        # Mark attendance
        attendance_data = {
            'Name': [name],
            'Date': [date_string],
            'Time': [time_string]
        }
        
        df_new = pd.DataFrame(attendance_data)
        
        if os.path.exists(self.attendance_file):
            df_existing = pd.read_csv(self.attendance_file)
            df_combined = pd.concat([df_existing, df_new], ignore_index=True)
        else:
            df_combined = df_new
            
        df_combined.to_csv(self.attendance_file, index=False)
        return True, f"Attendance marked for {name} at {time_string}"
    
    def process_frame(self, frame):
        """Process a frame to detect and recognize faces"""
        # Resize frame for faster processing
        small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
        rgb_small_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)
        
        # Find faces in the frame
        face_locations = face_recognition.face_locations(rgb_small_frame)
        face_encodings = face_recognition.face_encodings(rgb_small_frame, face_locations)
        
        face_names = []
        for face_encoding in face_encodings:
            matches = face_recognition.compare_faces(self.known_face_encodings, face_encoding, tolerance=0.6)
            name = "Unknown"
            
            if True in matches:
                first_match_index = matches.index(True)
                name = self.known_face_names[first_match_index]
            
            face_names.append(name)
        
        return face_locations, face_names
    
    def draw_faces(self, frame, face_locations, face_names):
        """Draw rectangles and names around detected faces"""
        for (top, right, bottom, left), name in zip(face_locations, face_names):
            # Scale back up face locations since the frame we detected in was scaled
            top *= 4
            right *= 4
            bottom *= 4
            left *= 4
            
            # Draw rectangle around face
            color = (0, 255, 0) if name != "Unknown" else (0, 0, 255)
            cv2.rectangle(frame, (left, top), (right, bottom), color, 2)
            
            # Draw name label
            cv2.rectangle(frame, (left, bottom - 35), (right, bottom), color, cv2.FILLED)
            font = cv2.FONT_HERSHEY_DUPLEX
            cv2.putText(frame, name, (left + 6, bottom - 6), font, 0.6, (255, 255, 255), 1)
        
        return frame

def main():
    st.markdown('<h1 class="main-header">📸 Automatic Attendance System</h1>', unsafe_allow_html=True)
    
    # Initialize attendance system
    attendance_system = AttendanceSystem()
    
    # Sidebar for navigation
    st.sidebar.title("Navigation")
    page = st.sidebar.selectbox(
        "Choose a page",
        ["Live Attendance", "Upload Faces", "View Attendance", "Settings"]
    )
    
    if page == "Live Attendance":
        st.markdown('<h2 class="sub-header">🎥 Live Attendance Detection</h2>', unsafe_allow_html=True)
        
        if not attendance_system.known_face_names:
            st.error("No known faces found! Please upload faces in the 'Upload Faces' section.")
            return
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.subheader("Camera Feed")
            
            # Camera input
            camera_input = st.camera_input("Take a photo for attendance")
            
            if camera_input is not None:
                # Convert to OpenCV format
                image = Image.open(camera_input)
                frame = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
                
                # Process frame
                face_locations, face_names = attendance_system.process_frame(frame)
                
                # Draw faces on frame
                frame_with_faces = attendance_system.draw_faces(frame, face_locations, face_names)
                
                # Convert back to RGB for display
                frame_rgb = cv2.cvtColor(frame_with_faces, cv2.COLOR_BGR2RGB)
                st.image(frame_rgb, channels="RGB", use_column_width=True)
                
                # Process attendance
                if face_names and face_names[0] != "Unknown":
                    name = face_names[0]
                    success, message = attendance_system.mark_attendance(name)
                    
                    if success:
                        st.markdown(f'<div class="success-box">✅ {message}</div>', unsafe_allow_html=True)
                    else:
                        st.markdown(f'<div class="info-box">ℹ️ {message}</div>', unsafe_allow_html=True)
                elif face_names:
                    st.warning("Unknown face detected. Please register this person first.")
                else:
                    st.warning("No face detected. Please ensure your face is clearly visible.")
        
        with col2:
            st.subheader("Known People")
            for name in attendance_system.known_face_names:
                st.write(f"👤 {name}")
            
            st.subheader("Quick Stats")
            if os.path.exists(attendance_system.attendance_file):
                df = pd.read_csv(attendance_system.attendance_file)
                today = datetime.now().strftime('%Y-%m-%d')
                today_attendance = df[df['Date'] == today]
                
                st.metric("Today's Attendance", len(today_attendance))
                st.metric("Total Records", len(df))
    
    elif page == "Upload Faces":
        st.markdown('<h2 class="sub-header">📁 Upload Known Faces</h2>', unsafe_allow_html=True)
        
        st.info("Upload images of people you want to recognize. Use clear, front-facing photos.")
        
        uploaded_file = st.file_uploader(
            "Choose an image file",
            type=['jpg', 'jpeg', 'png'],
            help="Upload a clear photo of the person's face"
        )
        
        if uploaded_file is not None:
            # Display uploaded image
            image = Image.open(uploaded_file)
            st.image(image, caption="Uploaded Image", use_column_width=True)
            
            # Get person's name
            person_name = st.text_input("Enter the person's name:")
            
            if st.button("Save Face") and person_name:
                # Save the image
                if not os.path.exists(attendance_system.known_faces_dir):
                    os.makedirs(attendance_system.known_faces_dir)
                
                # Check if face is detected
                image_array = np.array(image)
                face_encodings = face_recognition.face_encodings(image_array)
                
                if face_encodings:
                    # Save image
                    filename = f"{person_name}.jpg"
                    filepath = os.path.join(attendance_system.known_faces_dir, filename)
                    image.save(filepath)
                    
                    # Reload known faces
                    attendance_system.load_known_faces()
                    
                    st.success(f"✅ Face saved for {person_name}!")
                else:
                    st.error("❌ No face detected in the image. Please upload a clearer photo.")
        
        # Show existing faces
        st.subheader("Currently Registered Faces")
        if os.path.exists(attendance_system.known_faces_dir):
            files = os.listdir(attendance_system.known_faces_dir)
            if files:
                for file in files:
                    if file.endswith(('.jpg', '.jpeg', '.png')):
                        name = os.path.splitext(file)[0]
                        col1, col2 = st.columns([1, 3])
                        with col1:
                            image_path = os.path.join(attendance_system.known_faces_dir, file)
                            img = Image.open(image_path)
                            st.image(img, width=100)
                        with col2:
                            st.write(f"**Name:** {name}")
                            if st.button(f"Delete {name}", key=f"delete_{name}"):
                                os.remove(image_path)
                                st.success(f"Deleted {name}")
                                st.rerun()
            else:
                st.info("No faces registered yet.")
    
    elif page == "View Attendance":
        st.markdown('<h2 class="sub-header">📊 Attendance Records</h2>', unsafe_allow_html=True)
        
        if os.path.exists(attendance_system.attendance_file):
            df = pd.read_csv(attendance_system.attendance_file)
            
            # Date filter
            unique_dates = df['Date'].unique()
            selected_date = st.selectbox("Select Date", unique_dates)
            
            # Filter by date
            filtered_df = df[df['Date'] == selected_date]
            
            # Display attendance
            st.subheader(f"Attendance for {selected_date}")
            st.dataframe(filtered_df, use_container_width=True)
            
            # Download button
            csv = filtered_df.to_csv(index=False)
            st.download_button(
                label="Download CSV",
                data=csv,
                file_name=f"attendance_{selected_date}.csv",
                mime="text/csv"
            )
            
            # Statistics
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Total Records", len(df))
            with col2:
                st.metric("Today's Records", len(filtered_df))
            with col3:
                unique_people = len(df['Name'].unique())
                st.metric("Unique People", unique_people)
            
            # Attendance chart
            st.subheader("Attendance Overview")
            attendance_by_date = df.groupby('Date').size().reset_index(name='Count')
            st.line_chart(attendance_by_date.set_index('Date'))
            
        else:
            st.info("No attendance records found yet.")
    
    elif page == "Settings":
        st.markdown('<h2 class="sub-header">⚙️ Settings</h2>', unsafe_allow_html=True)
        
        st.subheader("System Information")
        st.write(f"**Known Faces Directory:** {attendance_system.known_faces_dir}")
        st.write(f"**Attendance File:** {attendance_system.attendance_file}")
        st.write(f"**Registered People:** {len(attendance_system.known_face_names)}")
        
        st.subheader("Actions")
        
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("Clear All Attendance Records"):
                if os.path.exists(attendance_system.attendance_file):
                    os.remove(attendance_system.attendance_file)
                    st.success("Attendance records cleared!")
                else:
                    st.info("No attendance file to clear.")
        
        with col2:
            if st.button("Reload Known Faces"):
                attendance_system.load_known_faces()
                st.success("Known faces reloaded!")

if __name__ == "__main__":
    main()
