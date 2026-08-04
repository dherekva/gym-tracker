import sqlite3

conn = sqlite3.connect('exercise.db')
c = conn.cursor()


try:
    c.execute("SELECT * FROM exercise")
except:
    c.execute("""CREATE TABLE exercise(
    exercise_name text,
    muscle_group text
    )""")


_exercises = []
_muscle = ["Chest","Shoulders","Triceps","Back","Biceps","Legs","Abs"]


def main_menu():
    for muscle in _muscle:
        print("\n",muscle)
        with conn:
            c.execute("""SELECT exercise_name FROM exercise
            WHERE muscle_group = :muscle;
            """,{'muscle':muscle})
            exercises_rows = c.fetchall()
            for row in exercises_rows:
                print(row[0])
            
           
            
    
    print("Your options are listed below: ")
    print("1. Add new exercise")
    print("2. Delete existent exercise")

    _mainMenuSelection = int(input("Choose an option from above: "))
    if _mainMenuSelection == 1:
        _exerciseCreator()
    elif _mainMenuSelection == 2:
        _deleteExercise()

    

def _exerciseCreator():
    _exerciseName = input("What's the exercise's name? | ")
    print("Muscle group list: ")
    print("1. Chest")
    print("2. Shoulders")
    print("3. Triceps")
    print("4. Back")
    print("5. Biceps")
    print("6. Legs")
    print("7. Abs")
    _muscle = int(input("Select this exercise's muscle group: \n"))
    if _muscle == 1:
        _muscle = "Chest"
    elif _muscle == 2:
        _muscle = "Shoulders"
    elif _muscle == 3:
        _muscle = "Triceps"
    elif _muscle == 4:
        _muscle = "Back"
    elif _muscle == 5:
        _muscle = "Biceps"
    elif _muscle == 6:
        _muscle = "Legs"
    elif _muscle == 7:
        _muscle = "Abs"
    with conn:
        c.execute("INSERT INTO exercise VALUES(:name,:muscle)", {'name':_exerciseName, 'muscle':_muscle})

def _deleteExercise():
    _exerciseToDelete = input("What's the exercise's name? | ")
    c.execute("""DELETE FROM exercise
    WHERE :exercise = exercise_name
    """,{'exercise':_exerciseToDelete})
    
while True:   
    main_menu()