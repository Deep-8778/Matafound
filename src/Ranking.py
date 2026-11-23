class Ranking:

    @staticmethod
    def rankMatches(matches):

        qualified = []

        # Keep only matches with score 65 or higher
        for item in matches:

            if item is not None and item.totalScore >= 65:
                qualified.append(item)

        # Sort highest score first and resolve ties
        qualified.sort(
            key=lambda r: (
                r.totalScore,
                r.ufScore,
                r.locationScore,
                r.dateScore,
                r.descriptionScore,
                r.colorScore
            ),
            reverse=True
        )

        # Return up to three matches
        return qualified[:3]