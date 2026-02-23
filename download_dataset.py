import requests
import os
from datetime import datetime

def download_chicago_crimes_csv(output_filename="chicago_crimes_2001_present.csv"):
    """
    Download the full Chicago Crimes dataset (2001 to Present) as CSV.
    
    Args:
        output_filename (str): Name of the output CSV file
    """
    # Direct CSV export endpoint
    url = "https://data.cityofchicago.org/api/v3/views/ijzp-q8t2/query.csv"
    
    print(f"Starting download of Chicago Crimes dataset...")
    print(f"Dataset contains approximately 8.4 million rows")
    print(f"This may take several minutes...\n")
    
    try:
        # Stream the download to handle large file size
        response = requests.get(url, stream=True, timeout=300)
        response.raise_for_status()
        
        # Get file size if available
        total_size = int(response.headers.get('content-length', 0))
        
        # Download with progress indicator
        downloaded_size = 0
        chunk_size = 8192  # 8KB chunks
        
        with open(output_filename, 'wb') as f:
            for chunk in response.iter_content(chunk_size=chunk_size):
                if chunk:
                    f.write(chunk)
                    downloaded_size += len(chunk)
                    
                    # Print progress
                    if total_size > 0:
                        percent = (downloaded_size / total_size) * 100
                        print(f"\rProgress: {percent:.1f}% ({downloaded_size / (1024*1024):.1f} MB)", end='')
                    else:
                        print(f"\rDownloaded: {downloaded_size / (1024*1024):.1f} MB", end='')
        
        print(f"\n\n✓ Download complete!")
        print(f"File saved as: {output_filename}")
        print(f"File size: {os.path.getsize(output_filename) / (1024*1024):.1f} MB")
        print(f"Download completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
    except requests.exceptions.RequestException as e:
        print(f"\n✗ Error downloading file: {e}")
        return False
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")
        return False
    
    return True

if __name__ == "__main__":
    # Download the dataset
    success = download_chicago_crimes_csv()
    
    if success:
        print("\nYou can now load this CSV file with pandas:")
        print("  import pandas as pd")
        print("  df = pd.read_csv('chicago_crimes_2001_present.csv')")
