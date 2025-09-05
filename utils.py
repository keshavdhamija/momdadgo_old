from tinydb import TinyDB

# Shared DBs
trips_db = TinyDB("trips.json")
guides_db = TinyDB("guides.json")

class Preferences:
    def __init__(self, vegan=False, smoking=False, alcohol=False, medication=False):
        self.vegan = vegan
        self.smoking = smoking
        self.alcohol = alcohol
        self.medication = medication

    def to_dict(self):
        return {
            "vegan": self.vegan,
            "smoking": self.smoking,
            "alcohol": self.alcohol,
            "medication": self.medication
        }

class Traveller:
    def __init__(self, name, age, contact, preferences):
        self.name = name
        self.age = age
        self.contact = contact
        self.preferences = preferences

    def to_dict(self):
        return {
            "name": self.name,
            "age": self.age,
            "contact": self.contact,
            "preferences": self.preferences.to_dict()
        }
