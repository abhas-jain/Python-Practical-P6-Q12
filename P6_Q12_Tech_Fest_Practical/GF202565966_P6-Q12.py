"""
Student: Kahate Abhas Jitendra
Registration ID: GF202565966
Question Set: P6-Q12
Practical: Tech Fest Timetable Parser & Clash Detector
"""

from pathlib import Path
from datetime import datetime
from bs4 import BeautifulSoup
import pandas as pd
import matplotlib.pyplot as plt

# Student registrations exactly as provided in the question.
registrations = {
    "Meera": {"E1", "E2", "E5"},
    "Kunal": {"E2", "E4", "E6"},
    "Ritu": {"E3", "E5", "E6"},
    "Sahil": {"E1", "E4"}
}

def time_to_minutes(time_text):
    """Convert HH:MM into minutes after midnight."""
    parsed_time = datetime.strptime(time_text, "%H:%M")
    return parsed_time.hour * 60 + parsed_time.minute

def minutes_to_time(minutes):
    """Convert minutes after midnight into HH:MM."""
    return f"{minutes // 60:02d}:{minutes % 60:02d}"

def events_overlap(event_a, event_b):
    """Return True only when two event time intervals overlap."""
    return (event_a["start_min"] < event_b["end_min"] and
            event_b["start_min"] < event_a["end_min"])

def main():
    html_path = Path(__file__).with_name("schedule.html")
    if not html_path.exists():
        raise FileNotFoundError("schedule.html was not found beside this Python file.")

    # Read the HTML file and parse every li element with class 'event'.
    soup = BeautifulSoup(html_path.read_text(encoding="utf-8"), "html.parser")
    events = []

    for item in soup.select("li.event"):
        start_text = item.get("data-start")
        end_text = item.get("data-end")
        event = {
            "id": item.get("data-id"),
            "name": item.get_text(strip=True),
            "venue": item.get("data-venue"),
            "start": start_text,
            "end": end_text,
            "start_min": time_to_minutes(start_text),
            "end_min": time_to_minutes(end_text)
        }
        event["duration"] = event["end_min"] - event["start_min"]
        events.append(event)

    print("=" * 68)
    print("TECH FEST TIMETABLE PARSER & CLASH DETECTOR")
    print("=" * 68)

    print("\n1. EXTRACTED EVENT DETAILS")
    for event in events:
        print(f'{event["id"]}: {event["name"]} | {event["venue"]} | '
              f'{event["start"]}-{event["end"]} | Duration: {event["duration"]} min')

    # Check each student's registered events for overlapping time intervals.
    print("\n2. STUDENT-WISE SCHEDULING CLASHES")
    event_by_id = {event["id"]: event for event in events}
    for student, event_ids in registrations.items():
        registered_events = [event_by_id[event_id] for event_id in sorted(event_ids)]
        clashes = []
        for i in range(len(registered_events)):
            for j in range(i + 1, len(registered_events)):
                first = registered_events[i]
                second = registered_events[j]
                if events_overlap(first, second):
                    clashes.append((first, second))

        if clashes:
            for first, second in clashes:
                print(f'{student}: {first["id"]} ({first["name"]}) clashes with '
                      f'{second["id"]} ({second["name"]})')
        else:
            print(f"{student}: No clashes")

    # Check for overlapping events scheduled in the same venue.
    print("\n3. VENUE DOUBLE-BOOKINGS")
    venue_clashes = []
    for i in range(len(events)):
        for j in range(i + 1, len(events)):
            first, second = events[i], events[j]
            if first["venue"] == second["venue"] and events_overlap(first, second):
                venue_clashes.append((first, second))
                print(f'{first["venue"]}: {first["id"]} ({first["name"]}) and '
                      f'{second["id"]} ({second["name"]})')
    if not venue_clashes:
        print("No venue double-bookings found.")

    # Find event IDs that do not appear in any student's registration set.
    all_registered_ids = set().union(*registrations.values())
    all_event_ids = {event["id"] for event in events}
    unregistered_ids = all_event_ids - all_registered_ids
    print("\n4. EVENTS WITH NO REGISTRATIONS")
    if unregistered_ids:
        for event_id in sorted(unregistered_ids):
            print(f'{event_id}: {event_by_id[event_id]["name"]}')
    else:
        print("No events without registrations.")

    # Create a DataFrame with duration and registration count.
    registration_counts = {
        event_id: sum(event_id in student_events
                      for student_events in registrations.values())
        for event_id in all_event_ids
    }
    dataframe = pd.DataFrame([
        {
            "Event ID": event["id"],
            "Event Name": event["name"],
            "Venue": event["venue"],
            "Start": event["start"],
            "End": event["end"],
            "Duration (minutes)": event["duration"],
            "Registrations": registration_counts[event["id"]]
        }
        for event in events
    ])

    print("\n5. PANDAS DATAFRAME")
    print(dataframe.to_string(index=False))

    # Draw a horizontal Gantt-style chart. 'left' is the event start time.
    plt.figure(figsize=(10, 5))
    start_values = [event["start_min"] for event in events]
    durations = [event["duration"] for event in events]
    labels = [f'{event["id"]} - {event["name"]}' for event in events]

    plt.barh(labels, durations, left=start_values)
    tick_values = list(range(9 * 60, 16 * 60, 30))
    plt.xticks(tick_values, [minutes_to_time(value) for value in tick_values],
               rotation=45)
    plt.xlabel("Time")
    plt.ylabel("Events")
    plt.title("Tech Fest Event Timetable (Gantt-style Chart)")
    plt.grid(axis="x", linestyle="--", alpha=0.5)
    plt.tight_layout()

    chart_path = Path(__file__).with_name("gantt_chart.png")
    plt.savefig(chart_path, dpi=150)
    print(f"\n6. GANTT CHART SAVED AS: {chart_path.name}")
    plt.show()

if __name__ == "__main__":
    main()
