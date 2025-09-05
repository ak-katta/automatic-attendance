"""
Demo Data Generator for Automatic Attendance System
This script creates sample attendance data for testing purposes.
"""

import pandas as pd
from datetime import datetime, timedelta
import random
import os

def create_demo_attendance_data():
    """Create sample attendance data for the last 30 days"""
    
    # Sample names
    names = [
        "John Doe",
        "Jane Smith", 
        "Mike Johnson",
        "Sarah Wilson",
        "David Brown",
        "Emily Davis",
        "Robert Miller",
        "Lisa Garcia",
        "James Rodriguez",
        "Maria Martinez"
    ]
    
    # Generate dates for the last 30 days
    end_date = datetime.now()
    start_date = end_date - timedelta(days=30)
    
    attendance_data = []
    
    # Generate random attendance for each person
    for name in names:
        # Each person attends 70-90% of the days
        attendance_rate = random.uniform(0.7, 0.9)
        days_to_attend = int(30 * attendance_rate)
        
        # Randomly select days to attend
        all_days = [start_date + timedelta(days=i) for i in range(30)]
        attendance_days = random.sample(all_days, days_to_attend)
        
        for day in attendance_days:
            # Random arrival time between 8:00 AM and 10:00 AM
            hour = random.randint(8, 10)
            minute = random.randint(0, 59)
            second = random.randint(0, 59)
            
            arrival_time = day.replace(hour=hour, minute=minute, second=second)
            
            attendance_data.append({
                'Name': name,
                'Date': arrival_time.strftime('%Y-%m-%d'),
                'Time': arrival_time.strftime('%H:%M:%S')
            })
    
    # Sort by date and time
    df = pd.DataFrame(attendance_data)
    df = df.sort_values(['Date', 'Time'])
    
    # Save to CSV
    df.to_csv('attendance.csv', index=False)
    
    print(f"✅ Created demo attendance data with {len(df)} records")
    print(f"📊 Date range: {df['Date'].min()} to {df['Date'].max()}")
    print(f"👥 Number of people: {df['Name'].nunique()}")
    
    return df

def create_sample_face_instructions():
    """Create instructions for adding sample face images"""
    
    instructions = """
📸 Sample Face Images Instructions

To test the face recognition system, you can add sample face images to the 'known_faces' directory:

1. Create a 'known_faces' directory in your project folder
2. Add clear, front-facing photos of people you want to recognize
3. Name the files as the person's name (e.g., 'john_doe.jpg')
4. Supported formats: JPG, JPEG, PNG

Example structure:
known_faces/
├── john_doe.jpg
├── jane_smith.png
└── mike_johnson.jpeg

Tips for good face images:
- Use clear, well-lit photos
- Face should be clearly visible and front-facing
- Avoid sunglasses, hats, or other obstructions
- Use high-resolution images when possible
- Ensure good contrast between face and background

You can use stock photos or photos of friends/family (with permission) for testing.
"""
    
    print(instructions)
    
    # Create known_faces directory if it doesn't exist
    if not os.path.exists('known_faces'):
        os.makedirs('known_faces')
        print("✅ Created 'known_faces' directory")

def main():
    """Main function to set up demo data"""
    
    print("🎯 Setting up demo data for Automatic Attendance System")
    print("=" * 60)
    
    # Create demo attendance data
    print("\n📊 Creating demo attendance data...")
    df = create_demo_attendance_data()
    
    # Show sample data
    print("\n📋 Sample attendance records:")
    print(df.head(10).to_string(index=False))
    
    # Create face instructions
    print("\n" + "=" * 60)
    create_sample_face_instructions()
    
    print("\n🎉 Demo data setup complete!")
    print("\nNext steps:")
    print("1. Add face images to the 'known_faces' directory")
    print("2. Run: streamlit run app.py")
    print("3. Test the face recognition system")

if __name__ == "__main__":
    main()
