from flask import Blueprint, request, jsonify
from pydantic import ValidationError

from app.rectangle.schemas import RectangleSchema
from app.rectangle.services import calculate_rectangle_area

rectangle_bp = Blueprint("rectangle", __name__)

@rectangle_bp.route("/rectangle/area", methods=["POST"])
def rectangle_area():
    try:
        payload = RectangleSchema(**request.json)

        area = calculate_rectangle_area(
            payload.width,
            payload.height
        )

        return jsonify({
            "success": True,
            "data": {
                "width": payload.width,
                "height": payload.height,
                "area": area
            }
        }), 200

    except ValidationError as err:
        return jsonify({
            "success": False,
            "errors": err.errors()
        }), 400