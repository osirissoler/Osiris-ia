import json
import re
import unicodedata
from pathlib import Path


class OsirisAI:

    def __init__(self):
        self.name = "Osiris AI"
        self.version = "0.0.1"
        self.responses = self.load_knowledge()
        
    def load_knowledge(self):
        file_path = Path(__file__).resolve().parent.parent / "data" / "knowledge.json"

        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)

    def introduce(self):
        return f"Hola, soy {self.name}. Mi versión es {self.version}."

    def normalize_message(self, message):
        message = unicodedata.normalize("NFKD", message)
        message = message.lower()
        message = message.replace("\u0301", "")
        message = unicodedata.normalize("NFC", message)
        message = re.sub(r"[\u200b-\u200d\ufeff]", "", message)
        message = re.sub(r"[^\w\s]|_", " ", message)

        return " ".join(message.split())

    def respond(self, message):
        normalized_message = self.normalize_message(message)

        if not normalized_message:
            return "Por favor, escribe un mensaje."

        if normalized_message == "quien eres":
            return self.introduce()

        return self.responses.get(
            normalized_message,
            "Todavía no sé cómo responder a ese mensaje."
        )