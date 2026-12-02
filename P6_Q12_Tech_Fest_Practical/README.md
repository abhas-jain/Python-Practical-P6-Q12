# P6-Q12: Tech Fest Timetable Parser & Clash Detector

**Student:** Kahate Abhas Jitendra  
**Registration ID:** GF202565966  
**Group:** P6  
**Question Set:** P6-Q12

## Problem statement
Develop a Python program that reads an HTML tech-fest timetable using BeautifulSoup, detects scheduling clashes between students and venue double-bookings, identifies events without registrations, creates a Pandas DataFrame, and displays a horizontal Gantt-style chart.

## Project files
- `GF202565966_P6-Q12.py` — complete Python program
- `schedule.html` — timetable data supplied in the question
- `requirements.txt` — required Python libraries
- `LLM_Prompt.txt` — prompt used to generate/assist with the solution
- `Follow_Up_Answers.txt` — answers to B1 and B2
- `gantt_chart.png` — chart generated after running the program

## How to run
Open a terminal in this project folder and run:

```bash
python -m pip install -r requirements.txt
python GF202565966_P6-Q12.py
```

The program prints the extracted events, student clashes, venue double-bookings, unregistered events, and DataFrame. It saves `gantt_chart.png` in the same folder and displays the chart.

## Expected key findings
- Meera: E1 and E2 clash.
- Ritu: E5 and E6 clash.
- Kunal: E2 and E4 do not clash because one ends exactly when the other starts.
- Hall A: E1 and E3 are double-booked.
- No event is without registrations.
