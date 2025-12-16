def stable_matching(n, men_preferences, women_preferences):
    
    # Initialize all men and women as free
    free_men = list(men_preferences.keys())  # Use the names as keys
    engaged = {}  # A dictionary to store the engagements
    women_partner = {woman: None for woman in women_preferences}  # Init all women as free
    men_next_proposal = {man: 0 for man in men_preferences}  # Next woman each man will propose to

    while free_men:

        man = free_men.pop(0)  # Take the first free man
        woman_index = men_next_proposal[man]  # Get the index of the next woman in his list
        
        # if there are no more women in the males preference list 
        if woman_index >= len(men_preferences[man]):
            print("-")
            exit()

        woman = men_preferences[man][woman_index]  # Get the woman's name
        men_next_proposal[man] += 1  # He will propose to the next woman in his list next time

        if women_partner[woman] is None:
            
            # If the woman is free, engage them
            women_partner[woman] = man
            engaged[man] = woman

        else:
            
            # The woman is already engaged, check if she prefers this new man
            current_partner = women_partner[woman]

            if women_preferences[woman].index(man) < women_preferences[woman].index(current_partner):
                
                # She prefers the new man, so she breaks off her engagement
                free_men.append(current_partner)
                women_partner[woman] = man
                engaged[man] = woman

            else:
                # She prefers her current partner, so the new man remains free
                free_men.append(man)

    # Return the list of engagements (man -> woman)
    return engaged

def main(): 

    line = input()
    n, m = line.split(" ")
    n = int(n)
    m = int(m)

    # Initialize dictionaries to hold preferences
    men_preferences = {}
    women_preferences = {}

    # Read the next n lines for the first group's preferences
    for i in range(n // 2):
        line = input().split()
        name = line[0]
        preferences = line[1:]
        men_preferences[name] = preferences

    # Read the next n lines for the second group's preferences
    for i in range(n // 2):
        line = input().split()
        name = line[0]
        preferences = line[1:]
        women_preferences[name] = preferences

    print("Men's Preferences:")

    for man, prefs in men_preferences.items():
        print(f"{man}: {prefs}")

    print("\nWomen's Preferences:")
    for woman, prefs in women_preferences.items():
        print(f"{woman}: {prefs}")
    

    result = stable_matching(n, men_preferences, women_preferences)
    print("Result")

    
    for man, woman in result.items():
       print(f"{man} {woman}")

# run the main method as default
if __name__ == "__main__":
    main()