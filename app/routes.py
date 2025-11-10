from flask import Blueprint, render_template, request
from .ascii_utils import image_to_ascii_filelike


bp = Blueprint("main", __name__)

@bp.route("/", methods=["GET"])
def index():
    return render_template("index.html", ascii_image=None)


@bp.route("/image-ascii", methods=["POST"])
def img_to_ascii():
    file = request.files.get("file")
    if not file:
        return "No file uploaded", 400
    
    width = request.form.get("width", default="100")
    try:
        width = int(width)
    except ValueError:
        width = 100


    try:
        ascii_art = image_to_ascii_filelike(file, new_width=width)
        
    except Exception as e:
        return str(e), 500
    
    return render_template("index.html", ascii_image=ascii_art)
    
   

