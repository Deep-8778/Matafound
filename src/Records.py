class Records:
    def __init__(self):

        # General attributes
        self.category = None
        self.location = None
        self.color = None
        self.date = 0
        self.description = None
        self.UF = None

        # Scores for comparison
        self.locationScore = 0.0
        self.colorScore = 0.0
        self.dateScore = 0.0
        self.descriptionScore = 0.0
        self.ufScore = 0.0
        self.totalScore = 0.0
