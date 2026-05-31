from dataclasses import dataclass
from zoneinfo import ZoneInfo
from entities.enums import AirportCode, Language


@dataclass(frozen=True)
class Airport:
    code: AirportCode
    timezone: ZoneInfo
    local_language: Language
