from drafter import *
from dataclasses import dataclass
import random


# Information stored by the website

@dataclass
class PracticeSession:
    """Stores one practice session."""
    date: str
    time_spent: int
    worked_on: str
    difficulty: int
    notes: str


@dataclass
class Exercise:
    """Stores one exercise."""
    name: str
    category: str
    difficulty: int
    completed: bool


@dataclass
class State:
    """Stores all website information."""
    sessions: list[PracticeSession]
    exercises: list[Exercise]
    categories: list[str]
    last_message: str


quotes = [
    "You got this!",
    "Small progress is still progress.",
    "Practice makes progress.",
    "Keep going. You're doing great!",
    "Every minute of practice counts."
]


# Helper functions

def add_practice_session(state: State, date: str, time_spent: int,
                         worked_on: str, difficulty: int,
                         notes: str) -> State:
    """Saves a practice session."""
    session = PracticeSession(date, time_spent, worked_on, difficulty, notes)
    state.sessions.append(session)
    state.last_message = "Your practice session was saved!"
    return state


def add_exercise_to_list(state: State, name: str, category: str,
                         difficulty: int) -> State:
    """Saves a new exercise."""
    exercise = Exercise(name, category, difficulty, False)
    state.exercises.append(exercise)
    if category not in state.categories:
        state.categories.append(category)
    state.last_message = "Your exercise was added!"
    return state


def complete_exercise(state: State, exercise_number: int) -> State:
    """Marks an exercise complete."""
    if exercise_number >= 0 and exercise_number < len(state.exercises):
        state.exercises[exercise_number].completed = True
        state.last_message = "Exercise marked as complete!"
    else:
        state.last_message = "That exercise could not be found."
    return state


def calculate_total_minutes(sessions: list[PracticeSession]) -> int:
    """Calculates total practice minutes."""
    total = 0
    for session in sessions:
        total = total + session.time_spent
    return total


def calculate_average_difficulty(sessions: list[PracticeSession]) -> float:
    """Calculates average difficulty."""
    if len(sessions) == 0:
        return 0
    total = 0
    for session in sessions:
        total = total + session.difficulty
    return total / len(sessions)


# Unit tests

def test_add_practice():
    """Tests saving practice."""
    state = State([], [], [], "")
    add_practice_session(state, "12/03/2026", 30, "Snare", 3, "Rudiments")
    assert len(state.sessions) == 1
    assert state.sessions[0].time_spent == 30
    assert state.last_message == "Your practice session was saved!"


def test_add_exercise():
    """Tests adding exercises."""
    state = State([], [], [], "")
    add_exercise_to_list(state, "Paradiddle", "Rudiments", 2)
    assert len(state.exercises) == 1
    assert state.exercises[0].name == "Paradiddle"
    assert state.exercises[0].completed == False
    assert state.categories == ["Rudiments"]


def test_categories():
    """Tests that categories don't repeat."""
    state = State([], [], [], "")
    add_exercise_to_list(state, "Paradiddle", "Rudiments", 2)
    add_exercise_to_list(state, "Double Stroke", "Rudiments", 3)
    assert len(state.categories) == 1
    assert len(state.exercises) == 2


def test_complete_exercise():
    """Tests completing an exercise."""
    state = State([], [], [], "")
    add_exercise_to_list(state, "Paradiddle", "Rudiments", 2)
    complete_exercise(state, 0)
    assert state.exercises[0].completed == True


def test_statistics():
    """Tests the practice calculations."""
    sessions = [
        PracticeSession("12/01/2026", 30, "Snare", 2, ""),
        PracticeSession("12/02/2026", 45, "Bass", 4, "")
    ]
    assert calculate_total_minutes(sessions) == 75
    assert calculate_average_difficulty(sessions) == 3


def test_empty_statistics():
    """Tests calculations with no sessions."""
    assert calculate_total_minutes([]) == 0
    assert calculate_average_difficulty([]) == 0


def run_tests():
    """Runs the unit tests."""
    test_add_practice()
    test_add_exercise()
    test_categories()
    test_complete_exercise()
    test_statistics()
    test_empty_statistics()
    print("All unit tests passed!")


run_tests()


# Home page

@route
def index(state: State) -> Page:
    """Shows the home page."""
    quote = random.choice(quotes)  # Looked up random.choice()
    return Page(state, [
        Header("Music Practice Tracker"),
        Text("Welcome to your music practice tracker!"),
        Text("Keep track of your practice and watch yourself improve."),
        Header("Daily Inspiration"),
        Header(quote),
        Header("Menu"),
        Button("Add Practice", add_practice),
        Button("Practice History", practice_history),
        Button("My Exercises", exercises),
        Button("Add Exercise", add_exercise),
        Button("Practice Insights", statistics),
        Button("Get a Practice Challenge", practice_challenge),
        Text(state.last_message)
    ])


# Random practice challenge

@route
def practice_challenge(state: State) -> Page:
    """Shows a random practice challenge."""
    challenges = [
        "Practice for 15 minutes without stopping.",
        "Work on your weakest exercise.",
        "Practice slowly with a metronome.",
        "Play one exercise five times perfectly.",
        "Try learning something new today.",
        "Practice your transitions between exercises.",
        "Practice for 10 minutes with your eyes closed.",
        "Focus on keeping a steady tempo.",
        "Practice something that you usually find difficult.",
        "Spend 5 minutes warming up before playing.",
        "Play your favorite song from beginning to end.",
        "Practice a difficult section until it feels comfortable."
    ]
    challenge = random.choice(challenges)  # Looked up random.choice()
    return Page(state, [
        Header("Your Practice Challenge"),
        Text("Today's challenge is:"),
        Header(challenge),
        Text("Give it your best shot! Every bit of practice helps."),
        Button("Get Another Challenge", practice_challenge),
        Button("Add Practice", add_practice),
        Button("Home", index)
    ])


# Add practice page

@route
def add_practice(state: State) -> Page:
    """Shows the practice form."""
    if len(state.exercises) == 0:
        return Page(state, [
            Header("Add Practice"),
            Text("You need to add an exercise before recording practice."),
            Button("Add Exercise", add_exercise),
            Button("Home", index)
        ])

    exercise_names = []
    for exercise in state.exercises:
        exercise_names.append(exercise.name)

    return Page(state, [
        Header("Add a Practice Session"),
        Text("Enter the date (Example: 12/03/2026):"),
        TextBox("date"),
        Text("How many minutes did you practice?"),
        TextBox("time_spent"),
        Text("Which exercise did you work on?"),
        SelectBox("worked_on", exercise_names),
        Text("Difficulty (1 = Easy, 5 = Very Difficult):"),
        SelectBox("difficulty", ["1", "2", "3", "4", "5"]),
        Text("Add any notes about your practice:"),
        TextBox("notes"),
        Button("Save Practice", save_practice),
        Button("Home", index)
    ])


# Save practice

@route
def save_practice(state: State, date: str, time_spent: str,
                  worked_on: str, difficulty: str, notes: str) -> Page:
    """Saves the practice form."""
    try:
        minutes = int(time_spent)
        difficulty_number = int(difficulty.split("-")[0])
    except ValueError:
        return Page(state, [
            Header("Invalid Information"),
            Text("Enter your practice minutes and select a difficulty from 1 to 5."),
            Button("Try Again", add_practice),
            Button("Home", index)
        ])

    if minutes < 1 or difficulty_number < 1 or difficulty_number > 5:
        return Page(state, [
            Header("Invalid Information"),
            Text("Minutes must be at least 1 and difficulty must be from 1 to 5."),
            Button("Try Again", add_practice),
            Button("Home", index)
        ])

    add_practice_session(state, date, minutes, worked_on,
                         difficulty_number, notes)
    return Page(state, [
        Header("Practice Saved!"),
        Text("Your practice session has been added."),
        Button("Add Another Practice Session", add_practice),
        Button("Practice History", practice_history),
        Button("Home", index)
    ])


# Practice history

@route
def practice_history(state: State) -> Page:
    """Shows saved practice sessions."""
    if len(state.sessions) == 0:
        return Page(state, [
            Header("Practice History"),
            Text("You haven't added any practice sessions yet."),
            Button("Add Practice", add_practice),
            Button("Home", index)
        ])

    contents = [Header("Practice History")]
    for session in state.sessions:
        contents.append(Header(session.date))
        contents.append(Text("Minutes practiced: " + str(session.time_spent)))
        contents.append(Text("Worked on: " + session.worked_on))
        contents.append(Text("Difficulty: " + str(session.difficulty)))
        contents.append(Text("Notes: " + session.notes))
        contents.append(Text("--------------------"))

    contents.append(Button("Add Practice", add_practice))
    contents.append(Button("Home", index))
    return Page(state, contents)


# View exercises

@route
def exercises(state: State) -> Page:
    """Shows saved exercises."""
    if len(state.exercises) == 0:
        return Page(state, [
            Header("My Exercises"),
            Text("You haven't added any exercises yet."),
            Button("Add Exercise", add_exercise),
            Button("Home", index)
        ])

    contents = [Header("My Exercises")]
    exercise_choices = []

    for i in range(len(state.exercises)):
        exercise = state.exercises[i]
        contents.append(Header(exercise.name))
        contents.append(Text("Category: " + exercise.category))
        contents.append(Text("Difficulty: " + str(exercise.difficulty)))

        if exercise.completed:
            contents.append(Text("Status: Completed!"))
        else:
            contents.append(Text("Status: Not completed yet"))

        contents.append(Text("--------------------"))
        exercise_choices.append(str(i) + ": " + exercise.name)

    contents.append(Header("Mark Exercise Complete"))
    contents.append(Text("Choose an exercise to mark as complete:"))
    contents.append(SelectBox("exercise_choice", exercise_choices))
    contents.append(Button("Mark Complete", mark_exercise))
    contents.append(Button("Add Exercise", add_exercise))
    contents.append(Button("Home", index))
    return Page(state, contents)


# Add exercise page

@route
def add_exercise(state: State) -> Page:
    """Shows the exercise form."""
    return Page(state, [
        Header("Add an Exercise"),
        Text("Enter the name of the exercise:"),
        TextBox("name"),
        Text("Enter the category (Example: Rudiments, Songs, Scales):"),
        TextBox("category"),
        Text("Select difficulty (1 = Easy, 5 = Very Difficult):"),
        SelectBox("difficulty", ["1", "2", "3", "4", "5"]),
        Button("Save Exercise", save_exercise),
        Button("Home", index)
    ])


# Save exercise

@route
def save_exercise(state: State, name: str, category: str,
                  difficulty: str) -> Page:
    """Saves the exercise form."""
    try:
        difficulty_number = int(difficulty.split("-")[0])
    except ValueError:
        return Page(state, [
            Header("Invalid Difficulty"),
            Text("Please select a difficulty from 1 to 5."),
            Button("Try Again", add_exercise),
            Button("Home", index)
        ])

    if name.strip() == "" or category.strip() == "":
        return Page(state, [
            Header("Missing Information"),
            Text("Please enter an exercise name and category."),
            Button("Try Again", add_exercise),
            Button("Home", index)
        ])

    add_exercise_to_list(state, name, category, difficulty_number)
    return Page(state, [
        Header("Exercise Saved!"),
        Text("Your new exercise has been added."),
        Button("Add Another Exercise", add_exercise),
        Button("My Exercises", exercises),
        Button("Home", index)
    ])


# Mark exercise complete

@route
def mark_exercise(state: State, exercise_choice: str) -> Page:
    """Marks an exercise as complete."""
    exercise_number = int(exercise_choice.split(":")[0])  # Looked up split()
    complete_exercise(state, exercise_number)
    return Page(state, [
        Header("Exercise Updated!"),
        Text(state.last_message),
        Button("My Exercises", exercises),
        Button("Home", index)
    ])


# Practice statistics

@route
def statistics(state: State) -> Page:
    """Shows practice statistics."""
    total_minutes = calculate_total_minutes(state.sessions)
    average_difficulty = calculate_average_difficulty(state.sessions)

    contents = [
        Header("Practice Insights"),
        Header("Overall Statistics"),
        Text("Total practice time: " + str(total_minutes) + " minutes"),
        Text("Number of practice sessions: " + str(len(state.sessions))),
        Text("Number of exercises: " + str(len(state.exercises))),
        Text("Average practice difficulty: " + str(round(average_difficulty, 2)))
    ]

    if len(state.sessions) > 0:
        average_length = total_minutes / len(state.sessions)
        contents.append(Text("Average session length: "
                             + str(round(average_length, 2)) + " minutes"))
    else:
        contents.append(Text("Add practice sessions to see more statistics."))

    contents.append(Header("Practice by Exercise"))

    for exercise in state.exercises:
        exercise_minutes = 0
        exercise_sessions = 0
        exercise_difficulty = 0

        for session in state.sessions:
            if session.worked_on == exercise.name:
                exercise_minutes = exercise_minutes + session.time_spent
                exercise_sessions = exercise_sessions + 1
                exercise_difficulty = exercise_difficulty + session.difficulty

        contents.append(Header(exercise.name))
        contents.append(Text("Total minutes: " + str(exercise_minutes)))
        contents.append(Text("Sessions: " + str(exercise_sessions)))

        if exercise_sessions > 0:
            average = exercise_difficulty / exercise_sessions
            contents.append(Text("Average difficulty: " + str(round(average, 2))))
        else:
            contents.append(Text("No practice sessions recorded yet."))

    contents.append(Header("Practice by Category"))

    for category in state.categories:
        category_count = 0
        for exercise in state.exercises:
            if exercise.category == category:
                category_count = category_count + 1
        contents.append(Text(category + ": " + str(category_count) + " exercises"))

    contents.append(Header("Recent Practice"))

    # Looked up negative indexes to get the last 10 sessions.
    start = len(state.sessions) - 10
    if start < 0:
        start = 0

    if len(state.sessions) == 0:
        contents.append(Text("No practice sessions to show yet."))
    else:
        for i in range(start, len(state.sessions)):
            session = state.sessions[i]
            contents.append(Text(session.date + " - " + str(session.time_spent)
                                 + " minutes - " + session.worked_on))

    contents.append(Button("Home", index))
    contents.append(Button("Add Practice", add_practice))
    return Page(state, contents)


# Website setup

set_website_title("Music Practice Tracker")

set_site_information(
    "A website to track music practice sessions, exercises, and progress.",
    "Samuel Schmeidler",
    "This project was created to help musicians understand their practice habits.",
    "The website was planned around practice tracking, exercise management, and statistics.",
    "No external links."
)

hide_debug_information()
set_website_framed(False)

start_server(State(
    sessions=[],
    exercises=[],
    categories=[],
    last_message=""
))
