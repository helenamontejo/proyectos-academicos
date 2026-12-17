import os
import uuid
from flask import request, flash
from PIL import Image

# Folders inside app
UPLOAD_FOLDER = "app/assets/images"
THUMBNAIL_FOLDER = "app/assets/thumbnails"
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "webp"}
MAX_FILE_SIZE = 5 * 1024 * 1024  # 5MB

# Create folders if they do not exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(THUMBNAIL_FOLDER, exist_ok=True)

def allowed_file(filename):
    """Check that the extension is allowed"""
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS

def save_file():
    """Save the uploaded image and create a thumbnail"""
    file = request.files.get("image")

    if not file or file.filename == "":
        return None

    # Validate extension
    if not allowed_file(file.filename):
        flash("Format not allowed.", "error")
        return None

    # Validate size
    file.seek(0, os.SEEK_END)
    size = file.tell()
    file.seek(0)

    if size > MAX_FILE_SIZE:
        flash("The image is larger than 5MB.", "error")
        return None

    # Generate UUID name
    extension = file.filename.rsplit(".", 1)[1].lower()
    filename = f"{uuid.uuid4()}.{extension}"

    # Save original image
    filepath = os.path.join(UPLOAD_FOLDER, filename)
    file.save(filepath)

    # Create thumbnail (200x200)
    thumbnail_path = os.path.join(THUMBNAIL_FOLDER, filename)
    with Image.open(filepath) as img:
        img.thumbnail((200, 200))
        img.save(thumbnail_path)

    return filename

def delete_file(filename):
    """Delete image and thumbnail"""
    if not filename:
        return

    # Original image
    image_path = os.path.join(UPLOAD_FOLDER, filename)
    if os.path.exists(image_path):
        os.remove(image_path)

    # Thumbnail
    thumbnail_path = os.path.join(THUMBNAIL_FOLDER, filename)
    if os.path.exists(thumbnail_path):
        os.remove(thumbnail_path)
 