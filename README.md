# MKV to MP3 Converter

This is a simple Python tool to convert all MKV video files in a folder to MP3 audio files.

## Setup

1.  Ensure you have Python installed.
2.  Install the required dependencies (if you haven't already):
    ```bash
    pip install -r requirements.txt
    ```

## Usage

1.  Place your `.mkv` files in this folder.
2.  Run the conversion script:
    ```bash
    python convert_mkv_to_mp3.py
    ```
    
    Or run it on a specific folder:
    ```bash
    python convert_mkv_to_mp3.py /path/to/your/videos
    ```

The script will look for `.mkv` files and create MP3 versions in the same location.
