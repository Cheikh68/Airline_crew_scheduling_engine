from dataclasses import dataclass
from zoneinfo import ZoneInfo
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


@dataclass(frozen=True)
class Airport:
    code: AirportCode
    timezone: ZoneInfo
    local_language: Language
