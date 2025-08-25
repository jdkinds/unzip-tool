import os
import sys
import zipfile
import shutil

def unzip_all_files(zip_folder, output_folder):
    os.makedirs(output_folder, exist_ok=True)

    for file in os.listdir(zip_folder):
        if file.endswith(".zip"):
            zip_path = os.path.join(zip_folder, file)

            with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                temp_extract_path = os.path.join(zip_folder, "temp_extract")
                os.makedirs(temp_extract_path, exist_ok=True)
                zip_ref.extractall(temp_extract_path)

                for root, _, files in os.walk(temp_extract_path):
                    for f in files:
                        src = os.path.join(root, f)
                        dst = os.path.join(output_folder, f)

                        # Rename duplicates
                        if os.path.exists(dst):
                            base, ext = os.path.splitext(f)
                            counter = 1
                            new_name = f"{base}_{counter}{ext}"
                            while os.path.exists(os.path.join(output_folder, new_name)):
                                counter += 1
                                new_name = f"{base}_{counter}{ext}"
                            dst = os.path.join(output_folder, new_name)

                        shutil.move(src, dst)

                shutil.rmtree(temp_extract_path)

    print(f"✅ All files extracted into: {output_folder}")
    input("\nPress Enter to exit...")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("⚠️ Drag and drop a folder onto this tool.")
        input("\nPress Enter to exit...")
        sys.exit(1)

    # First argument is the dragged folder
    zip_folder = sys.argv[1]

    # Output folder is created beside the input folder
    output_folder = os.path.join(os.path.dirname(zip_folder), "unzipped_all")

    unzip_all_files(zip_folder, output_folder)

