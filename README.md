# Pico y Placa Predictor

This is a simple Python console application that predicts whether a car can be on the road based on historical Pico y Placa rules.

## Requirements

- Python 3.10 or higher
- pytest for automated testing

## Rules used

This project uses the historical rules requested in the exercise.

### Restricted hours

- Morning: 07:00 to 09:30
- Afternoon: 16:00 to 19:30

### Restricted digits

- Monday: plates ending in 1 and 2
- Tuesday: plates ending in 3 and 4
- Wednesday: plates ending in 5 and 6
- Thursday: plates ending in 7 and 8
- Friday: plates ending in 9 and 0
- Saturday and Sunday: no restriction

## Input format

The license plate must use this format:

```txt
ABC-1234