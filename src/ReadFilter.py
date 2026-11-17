from datetime import date
from src.Records import Records


class ReadFilter:

    # Read records from a CSV file
    def fileReader(self, path):

        foundItems = []

        try:
            with open(path, "r", encoding="utf-8") as file:

                for line in file:

                    line = line.strip()

                    # Skip empty lines
                    if not line:
                        continue

                    # Skip CSV header
                    if line.lower().startswith("category,"):
                        continue

                    # Split CSV columns
                    fields = line.split(",")

                    if len(fields) != 6:
                        print("Skipping invalid record:", line)
                        continue

                    try:
                        item = Records()

                        item.category = fields[0].strip()
                        item.location = fields[1].strip()
                        item.color = fields[2].strip()
                        item.date = int(fields[3].strip())

                        # Validate date
                        self.parseDate(item.date)

                        # Description words
                        description = fields[4].strip()
                        item.description = (
                            description.split() if description else [""]
                        )

                        item.UF = fields[5].strip()

                        foundItems.append(item)

                    except ValueError:
                        print("Skipping record with invalid data:", line)

        except OSError as e:
            print("Error reading file:", e)

        return foundItems

    # Filter records by category and date
    def filter(self, lost, foundItems):

        matches = []

        try:
            lostDate = self.parseDate(lost.date)

        except ValueError:
            print("Invalid lost-item date.")
            return []

        for found in foundItems:

            if found is None:
                continue

            if found.category is None or lost.category is None:
                continue

            # Compare categories
            sameCategory = (
                found.category.strip().lower()
                == lost.category.strip().lower()
            )

            # Compare dates
            try:
                foundDate = self.parseDate(found.date)

                validDate = foundDate >= lostDate

            except ValueError:
                continue

            if sameCategory and validDate:
                matches.append(found)

        return matches

    # Convert YYYYMMDD integer into a date
    def parseDate(self, value):

        year = value // 10000
        month = (value // 100) % 100
        day = value % 100

        return date(year, month, day)
