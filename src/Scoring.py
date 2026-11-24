from datetime import date
from rapidfuzz.distance import Levenshtein
try:
    from .text_similarity import similarity
except ImportError:
    from text_similarity import similarity
    

class Scoring:

    # Calculate similarity scores
    def Scorer(self, matches, to_be_compared):

        for item in matches:

            if item is None:
                continue

            item.locationScore = (
                30 * self.loc_compare(to_be_compared, item)
            )

            item.colorScore = (
                10 * self.color_compare(to_be_compared, item)
            )

            item.dateScore = (
                25 * self.date_compare(to_be_compared, item)
            )

            item.descriptionScore = (
                15 * self.description_compare(
                    to_be_compared, item
                )
            )

            item.ufScore = (
                20 * self.UF_compare(to_be_compared, item)
            )

            item.totalScore = (
                item.locationScore
                + item.colorScore
                + item.dateScore
                + item.descriptionScore
                + item.ufScore
            )

        return matches

    
    # Compare exact and nearby CSUN locations
    def loc_compare(self, first, second):
        if first.location is None or second.location is None:
            return 0.0

        lost_location = first.location.strip().lower()
        found_location = second.location.strip().lower()

        if not lost_location or not found_location:
            return 0.0

        # Manually defined nearby CSUN buildings
        nearby_pairs = [
            ("University Library", "Sequoia Hall"),
            ("University Library", "Bayramian Hall"),
            ("Sierra Hall", "Jerome Richfield Hall"),
            ("Sierra Hall", "Manzanita Hall"),
            ("Jacaranda Hall", "Sagebrush Hall"),
            ("University Student Union", "Student Recreation Center"),
            ("Student Recreation Center", "Redwood Hall")
        ]

        nearby = set()
        for building1, building2 in nearby_pairs:
            a = building1.lower()
            b = building2.lower()
            nearby.add((a, b))
            nearby.add((b, a))

        locations = [
            location.strip()
            for location in lost_location.split("|")
            if location.strip()
        ]

        
        # One known location
        if len(locations) == 1:
            if locations[0] == found_location:
                return 1.0  # 30 points

            if (locations[0], found_location) in nearby:
                return 2.0 / 3.0  # 20 points

            return 0.0


        # Two possible locations
        if len(locations) == 2:
            if found_location in locations:
                return 0.5

            for location in locations:
                if (location, found_location) in nearby:
                    return 0.25

            return 0.0

        return 0.0

    
    # Compare exact colors and light/dark shades
    def color_compare(self, first, second):
        if first.color is None or second.color is None:
            return 0.0

        color1 = " ".join(first.color.strip().lower().split())
        color2 = " ".join(second.color.strip().lower().split())

        if not color1 or not color2:
            return 0.0

        # Exact match for any color (10 points)
        if color1 == color2:
            return 1.0

        base_colors = {"red", "green", "blue", "yellow", "pink"}

        # Same family, different shades (7 points)
        for color in base_colors:
            family = {color, "light " + color, "dark " + color}
            if color1 in family and color2 in family:
                return 0.7

        # Black matches all approved dark shades (7 points)
        dark_colors = {"dark " + color for color in base_colors}

        if ((color1 == "black" and color2 in dark_colors)
                or (color2 == "black" and color1 in dark_colors)):
            return 0.7

        # White matches all approved light shades (7 points)
        light_colors = {"light " + color for color in base_colors}

        if ((color1 == "white" and color2 in light_colors)
                or (color2 == "white" and color1 in light_colors)):
            return 0.7

        # Unrelated colors
        return 0.0


    # Compare dates
    def date_compare(self, first, second):

        try:
            lostDate = self.parseDate(first.date)
            foundDate = self.parseDate(second.date)

            daysLater = (foundDate - lostDate).days

            if daysLater < 0:
                return 0.0

            return max(0.0, 1.0 - 0.05 * daysLater)

        except (ValueError, OverflowError):
            return 0.0

    # Convert YYYYMMDD into a date
    def parseDate(self, value):

        year = value // 10000
        month = (value // 100) % 100
        day = value % 100

        return date(year, month, day)

    # Compare matching description words
    def description_compare(self, first, second):

        if first.description is None or second.description is None:
            return 0.0

        firstWords = {
            word.strip().lower()
            for word in first.description
            if word is not None and word.strip()
        }

        secondWords = {
            word.strip().lower()
            for word in second.description
            if word is not None and word.strip()
        }

        if not firstWords:
            return 0.0

        matchingWords = similarity(first.description, second.description)

        return matchingWords 

    # Exact unique features comparison
    def UF_compare(self, first, second):

        if first.UF is None or second.UF is None:
            return 0.0

        firstUF = first.UF.strip()
        secondUF = second.UF.strip()

        if not firstUF or not secondUF:
            return 0.0

        #Calculating Levensthein distance and text_embedding model score
        dist = Levenshtein.distance(firstUF, secondUF)
        UFscore = similarity(firstUF, secondUF)

        if dist <= 2:
            return 1.0
        
        return UFscore