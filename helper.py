calculation_to_units = 24
name_of_unit = "hours"


def days_to_units(num_of_days, conversion_unit):
    condition_check = num_of_days > 0
    print(type(condition_check))

    if num_of_days > 0:
        return f"{num_of_days} days are {num_of_days * calculation_to_units} {name_of_unit}"
    elif num_of_days == 0:
        return "you enter a 0, please enter a valid positive number"
    else:
        return "you entered a negative value, so no conversion for you!"

def days_to_units(num_of_days, conversion_unit):
    if conversion_unit == "hours":
       return f"num_of_days days are {num_of_days * 24} hours"
    elif conversion_unit == "minutes":
        return f"num_of_days days are {num_of_days * 24 * 60} minutes"
    else:
         return "unsupported unit"
def validate_and_execute(days_unit_dictionay):
    try:
        user_input_number = int(days_and_unit_dictionary["days"])
        if user_input_number > 0:
            calculated_value = days_to_units(user_input_number, days_and_unit_dictionary["unit"])
            print(calculated_value)
        elif user_input_number == 0:
            print("you entered a 0, please enter a valid positive number")
        else:
            print("you enter a negative value, so no conversion for you!")
    except ValueError:
        print("your input is not a number. Dont ruin my programming!")
user_input_message = "Hey user, enter a number of days and conversion unit!\n"
