
from tools.image_analyzer import analyze_image

class ImageAgent:
    def __init__(self):
        self.name = "Image Analysis Agent"

    def run(self, image_path):
        try:
            result = analyze_image(image_path)

            return {
                "type": "image",
                "analysis": result,
                "status": "success"
            }

        except Exception as e:
            return {
                "type": "image",
                "analysis": str(e),
                "status": "error"
            }