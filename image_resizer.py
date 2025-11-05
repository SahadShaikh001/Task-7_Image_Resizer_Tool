import os
from PIL import Image

# Input and output folders
input_folder = "input_images"
output_folder = "output_images"

# Create output folder if it doesn’t exist
os.makedirs(output_folder, exist_ok=True)

# Desired output size (width, height)
new_size = (800, 800)

print("🔄 Starting image resizing process...")

for filename in os.listdir(input_folder):
    if filename.lower().endswith(('.jpg', '.jpeg', '.png', '.webp')):
        try:
            img_path = os.path.join(input_folder, filename)
            img = Image.open(img_path)

            # Resize the image
            img_resized = img.resize(new_size)

            # Convert image format (optional)
            base_name = os.path.splitext(filename)[0]
            output_path = os.path.join(output_folder, f"{base_name}.png")

            # Save image
            img_resized.save(output_path)
            print(f"✅ Resized and saved: {output_path}")

        except Exception as e:
            print(f"❌ Error processing {filename}: {e}")

print("\n🎉 All images processed successfully!")
