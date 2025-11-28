import random

def get_answers(get_numbers):
    if get_numbers == 1:
        return 'I am good'
    elif get_numbers == 2:
        return 'I am fine'
    elif get_numbers == 3:
        return 'I am great'    
    elif get_numbers == 4:
        return 'I am not feeling well'
    elif get_numbers == 5:
        return 'I am sick'
    elif get_numbers == 6:
        return 'Yes'
    elif get_numbers == 7:
        return 'No'
    elif get_numbers == 8:
        return 'Maybe'    
    elif get_numbers == 9:
        return 'Definitely' 
    
print("Ask your question, Yes or No?");
input(">");

get_numbers = random.randint(1, 9)
response = get_answers(get_numbers)
print(response);