# IDEA
#
# to generate a clipboard that detect if I copied an measure in meters and convert it to feet 
# replacing the copied measure automatically with the ft equivalent
# Example : I copy "14 mts" (or m or meters)
#           the clipboard is replaced with 45.93 ft
#
#also, this should also work for kg to lbs

import pyperclip
import re
import time

def convert_meter_to_feet(value):
    return value * 3.28084

def convert_kg_to_lbs(value):
    return value * 2.20462

def process_clipboard(text):
    """Process clipboard text and convert units if found"""
    
    # Pattern for meters: number followed by m, mts, or meters
    meter_pattern = r'(\d+(?:\.\d+)?)\s*(m|mts|meters?)\b'
    # Pattern for kilograms: number followed by kg, kgs, or kilograms
    kg_pattern = r'(\d+(?:\.\d+)?)\s*(kg|kgs|kilograms?)\b'
    
    # Check for meters
    meter_match = re.search(meter_pattern, text, re.IGNORECASE)
    if meter_match:
        value = float(meter_match.group(1))
        feet = convert_meter_to_feet(value)
        return f"{feet:.2f} ft"
    
    # Check for kilograms
    kg_match = re.search(kg_pattern, text, re.IGNORECASE)
    if kg_match:
        value = float(kg_match.group(1))
        lbs = convert_kg_to_lbs(value)
        return f"{lbs:.2f} lbs"
    
    return None

def main():
    print("Starting Clipboard unit converter...")
    print("Monitoring clipboard...")
    print("Press Ctrl+C to stop the process\n")

    last_clipboard = ""

    try:
        while True:
            try:
                current_clipboard = pyperclip.paste()
            except Exception as e:
                time.sleep(0.5)
                continue

            if current_clipboard and current_clipboard != last_clipboard:
                last_clipboard = current_clipboard
                converted = process_clipboard(current_clipboard)

                if converted:
                    print(f"Detected: {current_clipboard} | Converted to: {converted}")
                    pyperclip.copy(converted)
                    last_clipboard = converted

            time.sleep(0.5)
    except KeyboardInterrupt:
        print("\nClipboard Monitoring stopped.")

if __name__ == "__main__":
    main()
