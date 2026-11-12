# MataFound

## Project Overview
MataFound is a lost-and-found matching system designed
for CSUN students.

The application compares lost and found reports and
identifies potential matches using a weighted algorithm.

## CORE 1 Features
- Read lost and found reports from CSV files
- Filter records by category and date
- Calculate similarity scores
- Rank matching items
- Display up to three matches with scores of 65% or higher

## Matching Algorithm

| Criteria | Weight |
|---|---|
| Location | 30% |
| Date | 25% |
| Unique Features | 20% |
| Description | 15% |
| Color | 10% |

## Project Structure
- src/ - Java application code
- tests/ - Test files
- data/ - CSV records
- docs/ - Project documentation

## How to Run

Requirements: Java JDK

From the Matafound project folder:

    mkdir -p target/classes
    javac -d target/classes src/*.java tests/*.java
    java -cp target/classes Main

## Running Tests

    java -cp target/classes TestMataFound

## Team Responsibilities


## CORE 2 Plans
- Improve matching with incomplete information
- Handle approximate dates and locations
- Improve description matching
- Test larger datasets
- Measure top-three matching accuracy
- Improve ownership verification
