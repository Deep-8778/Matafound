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

    # Exact location comparison
    def loc_compare(self, first, second):

        if first.location is None or second.location is None:
            return 0.0

        location1 = first.location.strip()
        location2 = second.location.strip()

        if not location1 or not location2:
            return 0.0

        return 1.0 if location1.lower() == location2.lower() else 0.0

    # Exact color comparison
    def color_compare(self, first, second):

        if first.color is None or second.color is None:
            return 0.0

        color1 = first.color.strip()
        color2 = second.color.strip()

        if not color1 or not color2:
            return 0.0

        return 1.0 if color1.lower() == color2.lower() else 0.0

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