"""
Music Player, Telegram Voice Chat Bot
Copyright (c) 2021-present Asm Safone <https://github.com/AsmSafone>

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU Affero General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU Affero General Public License for more details.

You should have received a copy of the GNU Affero General Public License
along with this program.  If not, see <https://www.gnu.org/licenses/>
"""

import os
from dotenv import load_dotenv


load_dotenv()


class Config:
    def __init__(self) -> None:
        self.API_ID: str = os.environ.get("22778893", None)
        self.API_HASH: str = os.environ.get("04284c11d0fffa4668cf020a8bce447b", None)
        self.SESSION: str = os.environ.get("BAFblA0AOXLqRhOcvnq0OquYPLKbEHGSnJzHoTBnexQrysMm5QryEjYu-0xblX-8kgd3rcHUuz-OZHcd3vCvGpeFGofB89KEVu8lMoNM9JBJgPZfMekLwPHm3k1VJriT8X6oViO5gp5kHVZfl9q9mn7Rojfd1SQeUFsZpryrw1jlt0N1WAGxGvvHaFohFne_OGpoqFs9Fm4IWb2SbLYT0SOQ1zM57gfmg1uNAKDN0IpFKosjtcWVEifzLHYIsX0Si2ou5nn4p2iglw-DxRgHDh92F0-nndI2XEA2Kf3AIydQDex5zUS1xuA1fIw50cvf1HN-iwAX58xXivY-7EAr1fx-ZtkB3gAAAAFTJB7bAA", None)
        self.BOT_TOKEN: str = os.environ.get("8087830116:AAFU9_Xfd71tF0PodWhS2v3q_1i1xJPRPio", None)
        self.SUDOERS: list = [
            int(id) for id in os.environ.get("SUDOERS", " ").split() if id.isnumeric()
        ]
        if not self.SESSION or not self.API_ID or not self.API_HASH:
            print("ERROR: SESSION, API_ID and API_HASH is required!")
            quit(0)
        self.SPOTIFY: bool = False
        self.QUALITY: str = os.environ.get("QUALITY", "high").lower()
        self.PREFIXES: list = os.environ.get("PREFIX", "!").split()
        self.LANGUAGE: str = os.environ.get("LANGUAGE", "en").lower()
        self.STREAM_MODE: str = (
            "audio"
            if (os.environ.get("STREAM_MODE", "audio").lower() == "audio")
            else "video"
        )
        self.ADMINS_ONLY: bool = os.environ.get("ADMINS_ONLY", False)
        self.SPOTIFY_CLIENT_ID: str = os.environ.get("SPOTIFY_CLIENT_ID", None)
        self.SPOTIFY_CLIENT_SECRET: str = os.environ.get("SPOTIFY_CLIENT_SECRET", None)


config = Config()
