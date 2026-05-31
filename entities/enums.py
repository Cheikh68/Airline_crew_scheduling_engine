from enum import Enum


class Language(Enum):
    ENGLISH = "English"
    FRENCH = "French"
    JAPANESE = "Japanese"
    GERMAN = "German"


class AirportCode(Enum):
    YUL = "YUL"
    YYZ = "YYZ"
    YVR = "YVR"
    YYC = "YYC"
    YEG = "YEG"
    YOW = "YOW"
    YWG = "YWG"


class PilotRating(Enum):
    A320 = "A320"
    B738 = "B738"
    B77W = "B77W"
    A359 = "A359"
