import sqlite3
from time import sleep

conn = sqlite3.connect('exercise.db')
c = conn.cursor()


# Create muscle table if it does not already exists
c.execute("""CREATE TABLE IF NOT EXISTS muscle(
muscle_id INTEGER PRIMARY KEY AUTOINCREMENT,
muscle_name TEXT
)""")

# Create exercise table if it does not already exists
c.execute("""CREATE TABLE IF NOT EXISTS exercise(
exercise_id INTEGER PRIMARY KEY AUTOINCREMENT,
exercise_name TEXT,
muscle_id INTEGER,
FOREIGN KEY (muscle_id) REFERENCES muscle(muscle_id)
)""")

#Insert each muscle group into table muscle
# with conn:
#     c.execute("""INSERT INTO muscle (muscle_name)
#     Values("Chest"),
#     ("Shoulders"),
#     ("Triceps"),
#     ("Back"),
#     ("Biceps"),
#     ("Legs"),
#     ("Abs")
#     """)

displaying_menu = True #Decides if the menu should be repeating

#Display main menu
def main_menu():

    #Display every muscle group and every exercise in it
    c.execute("SELECT * FROM muscle")
    muscle_names = c.fetchall()
    for muscle in muscle_names:
        print("\n",muscle[1])
        with conn:
            c.execute("""SELECT * FROM exercise
            WHERE muscle_id = :muscle
            """,{'muscle':muscle[0]})
            exercise_names = c.fetchall()
            for exercise in exercise_names:
                print(exercise[1])


           
            
    #Gives user the option to add or delete an exercise
    print("Your options are listed below: ")
    print("1. Add new exercise")
    print("2. Delete existent exercise")

    _mainMenuSelection = int(input("Choose an option from above: "))
    if _mainMenuSelection == 1:
        _exerciseCreator()
    elif _mainMenuSelection == 2:
        _deleteExercise()

    
#Inserts the exercise into table exercise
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
    with conn:
        c.execute("""INSERT INTO exercise (exercise_name,muscle_id)
        VALUES(:name,:muscle)"""
        , {'name':_exerciseName, 'muscle':_muscle})

#Deletes exercise
def _deleteExercise():
    print("\nExercises list:")
    c.execute("SELECT * FROM exercise")
    exercises = c.fetchall()
    for exercise in exercises:
        print(f"{exercise[1]}, Id: {exercise[0]}")

    print("\n 1. Delete exercise using its ID")
    print("\n 2. Go back to main menu")
    selection = int(input("Choose one option from the above: "))

    if selection == 1:
        exercise_selected = int(input("\nWhat's the exercise's ID? "))
        c.execute("""SELECT * from exercise
        WHERE exercise_id = :selected_exercise""",{'selected_exercise':exercise_selected})
        exercise = c.fetchone()
        print(f"\nYou are about to delete {exercise[1]}, are you sure?")
        print("1. Yes")
        print("2. No")
        confirmation_selection = int(input("\nChoose one of the above options: "))
        if confirmation_selection == 1:
            with conn:
                c.execute("""DELETE FROM exercise
                WHERE exercise_id = :selected_exercise
                """,{'selected_exercise':exercise[0]})
                print(f"{exercise[1]} was deleted successfully.")
                sleep(2)
        elif confirmation_selection == 2:
            print("\nGoing back to main menu.")
            sleep(2)


    if selection == 2:
        print("\nGoing back to main menu.")
        sleep(2)

            

    # _exerciseToDelete = input("What's the exercise's name? | ")
    # c.execute("""DELETE FROM exercise
    # WHERE :exercise = exercise_name
    # """,{'exercise':_exerciseToDelete})
    
while displaying_menu == True:   
    main_menu()