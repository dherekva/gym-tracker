_exercises = []
_muscle = ["Chest","Shoulders","Triceps","Back","Biceps","Legs","Abs"]

class Exercise:
    def __init__(self,_name,_muscleGroup):
        self._name = _name
        self._muscleGroup = _muscleGroup


def main_menu():
    for muscle in _muscle:
        print(f"\n{muscle}")
        for exercise in _exercises:
            if muscle == exercise._muscleGroup:
                print(exercise._name)
            
    
    print("Your options are listed below: ")
    print("1. Add new exercise")

    _mainMenuSelection = int(input("Choose an option from above: "))
    if _mainMenuSelection == 1:
        _exerciseCreator()

    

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
    _newExercise = Exercise(_exerciseName,_muscle)
    _exercises.append(_newExercise)

    
while True:   
    main_menu()