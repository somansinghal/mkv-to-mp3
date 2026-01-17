import os
import sys
from moviepy import VideoFileClip

def convert_mkv_to_mp3(folder_path):
    # Check if folder exists
    if not os.path.isdir(folder_path):
        print(f"Error: The directory '{folder_path}' does not exist.")
        return

    # List all files in the directory
    files = os.listdir(folder_path)
    mkv_files = [f for f in files if f.lower().endswith('.mkv')]

    if not mkv_files:
        print("No MKV files found in the specified directory.")
        return

    print(f"Found {len(mkv_files)} MKV file(s). Starting conversion...")

    for filename in mkv_files:
        mkv_path = os.path.join(folder_path, filename)
        mp3_filename = os.path.splitext(filename)[0] + '.mp3'
        mp3_path = os.path.join(folder_path, mp3_filename)

        print(f"\nConverting '{filename}' to '{mp3_filename}'...")

        try:
            # Load the video clip
            video_clip = VideoFileClip(mkv_path)
            
            # Extract audio
            audio_clip = video_clip.audio
            
            # Write audio to MP3 file
            audio_clip.write_audiofile(mp3_path)
            
            # Close the clips to release resources
            audio_clip.close()
            video_clip.close()
            
            print(f"Successfully converted: {mp3_filename}")
        
        except Exception as e:
            print(f"Failed to convert '{filename}': {str(e)}")

    print("\nAll conversions completed.")

if __name__ == "__main__":
    # Use current directory if no argument is provided
    target_folder = "." 
    if len(sys.argv) > 1:
        target_folder = sys.argv[1]
    
    convert_mkv_to_mp3(target_folder)
