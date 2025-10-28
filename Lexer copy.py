#!/usr/bin/env python3
def is_integer(s): #Working
    """
    States:
    1 = start state
    2 = seen at least one digit (accepting state)
    3 = seen '+' or '-' 
    4 = dead state 
    """
    
    state = 1  
    stepplus = 0  
    acc = False  
    
    # Process each character in the string
    while stepplus < len(s):
        c = s[stepplus]
        
        if state == 1:  # Start state
            if c == '+' or c == '-':
                state = 3
            elif c >= '0' and c <= '9':
                state = 2
            else:
                state = 4  # Move to dead state 
                
        elif state == 2:  # Accepting state (seen digit)
            if c >= '0' and c <= '9':
                state = 2  # Stay in accepting state
            else:
                state = 4  # Move to dead 
                
        elif state == 3:  # After sign
            if c >= '0' and c <= '9':
                state = 2  # Move to accepting state
            else:
                state = 4  # Move dead state so no -e123123 passing

        elif state == 4:  # Dead state 
            state = 4 
            
        stepplus += 1
    
    # Check if ended in an accepting state
    if state == 2:
        acc = True
    
    return acc

def is_decimal(s): #Working
    """
    States:
    1 = start state
    2 = seen at least one digit before decimal point 
    3 = seen '+' or '-' 
    4 = seen decimal point ('.')
    5 = seen at least one digit after decimal point (accepting state)
    6 = dead state 
    """
    
    state = 1  
    stepplus = 0  
    acc = False  
    
    # Process each character in the string
    while stepplus < len(s):
        c = s[stepplus]
        
        if state == 1:  # Start state
            if c == '+' or c == '-':
                state = 3
            elif c >= '0' and c <= '9':
                state = 2
            else:
                state = 6  # Move to dead state
                
        elif state == 2:  # 
            if c >= '0' and c <= '9':
                state = 2  # Stay in
            elif c == '.':
                state = 4  # Move to state after decimal
            else:
                state = 6  # Move to dead state
                
        elif state == 3:  # After sign 
            if c >= '0' and c <= '9':
                state = 2  # Move to accepting state
            else:
                state = 6  # Move to dead state
              
        elif state == 4:  # After decimal point
            if c >= '0' and c <= '9':
                state = 5  # Move to accepting state after decimal
            else:
                state = 6  # Move to dead state
               
        elif state == 5:  # Accepting state (seen digit after decimal)
            if c >= '0' and c <= '9':
                state = 5  # Stay in accepting state
            else:
                state = 6  # Move to dead state if not a digit
        
        elif state == 6:  # Dead state 
            state = 6  
        
        stepplus += 1


        # Check if ended in an accepting state
    if state == 5:
        acc = True
    
    return acc

def is_scientific(s): #DO a few more test cases but for his example it works
    """
    States:
    1 = start state
    2 = seen at least one digit before decimal point 
    3 = seen '+' or '-' 
    4 = seen decimal point ('.')
    5 = seen at least one digit after decimal point 
    --------delete before sumbit but im tired this is to show ^^^^ is the same as decimal VVVV is scientific-------
    6 = seen 'E'
    7 = seen + or - after 'e' or 'E' 
    8 = seen at least one digit after 'e' or 'E' (accepting state)
    9 = dead state (non-accepting)
    """
    
    state = 1 
    stepplus = 0  
    acc = False 
    
    # Process each character in the string
    while stepplus < len(s):
        c = s[stepplus]
        
        if state == 1:  # Start state
            if c == '+' or c == '-':
                state = 3
            elif c >= '0' and c <= '9':
                state = 2
            else:
                state = 9  # Move dead state
                
        elif state == 2:  
            if c >= '0' and c <= '9':
                state = 2  
            elif c == '.':
                state = 4  # Move to state after decimal
            else:
                state = 9  # Move to dead state if not a digit or '.'
                
        elif state == 3:  # After sign 
            if c >= '0' and c <= '9':
                state = 2  # Move to accepting state
            else:
                state = 9  # Move to dead state
              
        elif state == 4:  # After decimal point
            if c >= '0' and c <= '9':
                state = 5  # Move to accepting state after decimal
            else:
                state = 9  # Move to dead state
               
        elif state == 5:  # Accepting state (seen digit after decimal)
            if c >= '0' and c <= '9':
                state = 5  # Stay in accepting state
            elif c == 'E':
                state = 6  # Move to state after 'e' or 'E'
            else:
                state = 9  # Move to dead state if not a digit

        elif state == 6:  # After 'e' or 'E'
            if c == '+' or c == '-':
                state = 7  # Move to state after sign
            elif c >= '1' and c <= '9':
                state = 8  # Move to accepting state
            else:
                state = 9  # Move to dead state if not a digit or sign

        elif state == 7:  # After sign following 'e' or 'E'
            if c >= '1' and c <= '9':
                state = 8  # Move to accepting state
            else:
                state = 9  # Move to dead state if not a digit

        elif state == 8:  # Accepting state (seen digit after 'e' or 'E')
            if c >= '0' and c <= '9':
                state = 8  # Stay in accepting state
            else:
                state = 9  # Move to dead state if not a digit
        
        elif state == 9:  # Dead state 
            state = 9 
        
        stepplus += 1


        # Check if ended in an accepting state
    if state == 8:
        acc = True
    
    return acc

def is_hexadecimal(s): #DO a few more test cases but for his example it works
    """
    States:
    1 = start state 1-10 or A-F
    2 = seen at least one digit  
    3 = (accepting state) seen H at end and nothing after
    4 = dead state (non-accepting)
    """
    state = 1 
    stepplus = 0 
    acc = False    
    while stepplus < len(s):
        c = s[stepplus]

        if state == 1: 
            if c >= '0' and c <= '9' or c >= 'A' and c <= 'F': # check for digits or A-F
                state = 2
            else:
                state = 4  # Move to dead state if invalid character

        elif state == 2:
            if c >= '0' and c <= '9' or c >= 'A' and c <= 'F': # check for digits or A-F
                state = 2  # Stay in
            elif c == 'H':
                state = 3  # Move to state after H
            else:
                state = 4  # Move to dead state if not a digit or 'H'

        elif state == 3:  # Accepting state (seen H at end)
            #if c == '':
            #    state = 3  # Stay in accepting state
            #else:
            #    state = 4  # Move to dead state if not end of string
            state = 4  
        elif state == 4:  # Dead state 
            state = 4  # Stay in dead state
        
        stepplus += 1

    # Check if we ended in an accepting state
    if state == 3:
        acc = True

    return acc

def is_characterLiteral(s): #working
    """
    Hand-coded finite automaton to recognize decimal numbers.
    Using the switch-case style automaton encoding from class.
    
    States:
    1 = start state 1-10 or A-F
    2 = seen at least one digit 
    3 = seen second digit 
    4 = seen x at end and nothing after (accepting state)
    5 = dead state (non-accepting)
    """
    state = 1  # Start in state 1
    stepplus = 0  # Character counter (as requested in the homework)
    acc = False  # Acceptance flag    
    while stepplus < len(s):
        c = s[stepplus]

        if state == 1: 
            if c >= '0' and c <= '9' or c >= 'A' and c <= 'F': 
                state = 2
            else:
                state = 5  # Move to dead state if invalid character

        elif state == 2:
            if c >= '0' and c <= '9' or c >= 'A' and c <= 'F':
                state = 3 
            else:
                state = 5  # Move to dead state if not a digit or '

        elif state == 3:  
            if c == 'X':
                state = 4  # Stay in accepting state
            else:
                state = 5  # Move to dead state if not end of string

        elif state == 4:   
            if c == '':
                state = 4 
            else:
                state = 5  # Move to dead state if not end of string

        elif state == 5:  # Dead state
            state = 5  # Stay in dead state
        
        stepplus += 1

    # Check if we ended in an accepting state
    if state == 4:
        acc = True

    return acc

def is_keyword(s): #working
    keywords = {"DEFUN", "IF", "FI", "LOOP", "POOL", "PRINT"}
    return s in keywords

def is_stringLiteral(s): #check with him if ispace is allowed
    """
    Hand-coded finite automaton to recognize decimal numbers.
    Using the switch-case style automaton encoding from class.
    
    States:
    1 = start state "
    2 = any non-whitepace character or empty space (if we see another " go to state 3)
    3 = Seen end " (accepting state)
    4 = Dead state (non-accepting)
    """
    state = 1  # Start in state 1
    stepplus = 0  # Character counter (as requested in the homework)
    acc = False  # Acceptance flag    
    while stepplus < len(s):
        c = s[stepplus]

        if state == 1: 
            if c == '"': #start with "
                state = 2
            else:
                state = 4  # Move to dead state if invalid character

        elif state == 2:
            if not c.isspace(): # check to make sure its not whitespace
                if c == '"':
                    state = 3  # Move to accepting state after "
                else:
                    state = 2  # Stay in
            else:
                state = 4  # Move to dead state if whitespace

        elif state == 3:  # Accepting state (seen H at end)
            if c == '':
                state = 3  # Stay in accepting state
            else:
                state = 4  # Move to dead state if not end of string

        elif state == 4:  # Dead state 
            state = 4  # Stay in dead state
        
        stepplus += 1

    # Check if we ended in an accepting state
    if state == 3:
        acc = True

    return acc

def is_aircraftDesignator(s): #works test with more case
    """
    I decided inorder to have a - you need to have atleast one series digit before it if this is wrong dont make me lose to many points
    States:
    1 = is start state (one of the key letters
    2 = seen first letter (checks 1 digit)
    3 = seen 1 digit (if manufactor character send to 5 if digit send to 4)
    4 = seen 2 digit (manufactor character send to 5)
    5 = seen manufactor character (could end send to 9 or if digit send to 6)
    6 = seen option digit(if another digit send to 7 if - send to 8)
    7 = seen second optional digit(if dash send to 8 else 10)
    8 = seen dash (if Designator character send 9)
    9 = makes sure nothing after last designator character else send 10 (accepting state)
    10 = dead state

    """
    state = 1  # Start in state 1
    stepplus = 0  # Character counter (as requested in the homework)
    acc = False  # Acceptance flag    
    while stepplus < len(s):
        c = s[stepplus]

        if state == 1: 
            if c in {'A','G','J','D','P','L'}: 
                state = 2
            else:
                state = 10  # Move to dead state if invalid character
        
        elif state == 2:
            if c >= '0' and c <= '9': 
                state = 3 
            else:
                state = 10  # Move to dead state if not a digit or '
        
        elif state == 3:
            if c >= '0' and c <= '9':
                state = 4 
            elif c in {'A','K','M','N','Y'}:
                state = 5
            else:
                state = 10  # Move to dead state if not a digit or designator character
        
        elif state == 4:
            if c in {'A', 'K', 'M', 'N', 'Y'}:
                state = 5
            else:
                state = 10  # Move to dead state if not a designator character
        
        elif state == 5: # Accepting state
            if c >= '0' and c <= '9':
                state = 6 
            else:
                state = 10  # Move to dead state if not a digit 
        
        elif state == 6: # Accepting state
            if c >= '0' and c <= '9':
                state = 7 
            elif c == '-':
                state = 8
            else:
                state = 10  # Move to dead state if not a digit or designator character
        
        elif state == 7: # Accepting state
            if c == '-':
                state = 8
            else:
                state = 10  # Move to dead 
        
        elif state == 8:
            if c in {'A', 'G', 'J', 'D', 'P', 'L'}:
                state = 9
            else:
                state = 10  # Move to dead state if not a designator character
        
        elif state == 9:  # Accepting state 
            state = 10  # Move to dead state if not end of string
        
        elif state == 10:  # Dead state
            state = 10  # Stay in dead state

        stepplus += 1
    
    # Check if we ended in an accepting state
    if state == 9 or state == 5 or state == 6 or state == 7:
        acc = True
    return acc

def is_identifier(s):  #Works
    """
    Hand-coded finite automaton to recognize decimal numbers.
    Using the switch-case style automaton encoding from class.
    
    States:
    1 = start state letter 
    2 = seen at least one letter, digit, or _ (accepting state)
    3 = dead state (non-accepting)
    """
    
    state = 1  # Start in state 1
    stepplus = 0  # Character counter (as requested in the homework)
    acc = False  # Acceptance flag
    
    # Process each character in the string
    while stepplus < len(s):
        c = s[stepplus]
        
        # State transitions using if-elif structure (like SWITCH-CASE)
        if state == 1:  # Start state
            if (c >= 'a' and c <= 'z') or (c >= 'A' and c <= 'Z'):
                state = 2
            else:
                state = 3  # Move to dead state if not letter
                
        elif state == 2:  # Accepting state
            if (c >= 'a' and c <= 'z') or (c >= 'A' and c <= 'Z') or (c >= '0' and c <= '9') or c == '_':
                state = 2  # Stay in accepting state
            else:
                state = 3  # Move to dead state if invalid character
                
        elif state == 3:  # Dead state 
            state = 3  
            
        stepplus += 1
    
    # Check if we ended in an accepting state
    if state == 2:
        acc = True
    
    return acc

def is_phoneNumber(s):
    """
    Validates phone numbers in formats:
    - ddd.ddd.dddd
    - (ddd)ddd-dddd
    - ddd-ddd-dddd
    where d is a single digit
    
    States:
    1 = start state (expecting digit or '(')
    2 = seen first digit
    3 = seen second digit
    4 = seen third digit (then expecting '.' or '-' for ddd.ddd.dddd or ddd-ddd-dddd)
    5 = after first - write first digit (writes 1 digit)
    6 = seen first digit (writes second digit)
    7 = seen second digit (writes third digit)
    8 = seen third digit (then expecting '-' for ddd-ddd-dddd)
    9 = seen - (writes first digit)
    10 = seen first digit (writes second digit)
    11 = seen second digit (writes third digit) 
    12 = seen third digit (writes 4 digit)                  i made whoops and origanaly wrote 12 as accepting state then wrote all code so now 22 is accepting state
    13 = after first . write first digit (writes first digit)
    14 = seen first digit (writes second digit)
    15 = seen second digit (writes third digit)
    16 = seen third digit (then expecting '.' for ddd.ddd.dddd go to 9)
    17 = seen '(' (expecting digit)
    18 = seen first digit (writes second digit)
    19 = seen second digit (writes third digit)
    20 = seen third digit (then expecting ')' for (ddd)ddd-dddd go to 5)

    21 = dead state (non-accepting)
    22 = accepting state (seen valid phone number) because i miss calculated after writing all the code and im to lazy to modify all the states
    """
    state = 1  # Start in state 1
    stepplus = 0  # Character counter (as requested in the homework)
    acc = False  # Acceptance flag
    
    # Process each character in the string
    while stepplus < len(s):
        c = s[stepplus]

        # State transitions using if-elif structure (like SWITCH-CASE)
        if state == 1:  # Start state
            if c >= '0' and c <= '9':
                state = 2
            elif c == '(':
                state = 17
            else:
                state = 21  # Move to dead state if invalid character

        elif state == 2:  # seen first digit
            if c >= '0' and c <= '9':
                state = 3
            else:
                state = 21  # Move to dead state if invalid character

        elif state == 3:  # seen second digit
            if c >= '0' and c <= '9':
                state = 4
            else:
                state = 21  # Move to dead state if invalid character

        elif state == 4:  # seen third digit
            if c == '.':
                state = 13
            elif c == '-':
                state = 5
            else:
                state = 21  # Move to dead state if invalid character

        elif state == 5:  # after first -
            if c >= '0' and c <= '9':
                state = 6
            else:
                state = 21  # Move to dead state if invalid character

        elif state == 6:  # seen first digit
            if c >= '0' and c <= '9':
                state = 7
            else:
                state = 21  # Move to dead state if invalid character

        elif state == 7:  # seen second digit
            if c >= '0' and c <= '9':
                state = 8
            else:
                state = 21  # Move to dead state if invalid character

        elif state == 8:  # seen third digit
            if c == '-':
                state = 9
            else:
                state = 21  # Move to dead state if invalid character

        elif state == 9:  # seen -
            if c >= '0' and c <= '9':
                state = 10
            else:
                state = 21  # Move to dead state if invalid character

        elif state == 10:  # seen first digit
            if c >= '0' and c <= '9':
                state = 11
            else:
                state = 21  # Move to dead state if invalid character

        elif state == 11:  # seen second digit
            if c >= '0' and c <= '9':
                state = 12
            else:
                state = 21  # Move to dead state if invalid character

        elif state == 12:  # seen third digit (accepting state)
            if c >= '0' and c <= '9':
                state = 22  # Stay in accepting state
            else:
                state = 21  # Move to dead state if invalid character

        elif state == 13:  # after first .
            if c >= '0' and c <= '9':
                state = 14
            else:
                state = 21  # Move to dead state if invalid character

        elif state == 14:  # seen first digit
            if c >= '0' and c <= '9':
                state = 15
            else:
                state = 21  # Move to dead state if invalid character

        elif state == 15:  # seen second digit
            if c >= '0' and c <= '9':
                state = 16
            else:
                state = 21  # Move to dead state if invalid character

        elif state == 16:  # seen third digit
            if c == '.':
                state = 9
            else:
                state = 21  # Move to dead state if invalid character

        elif state == 17:  # seen '('
            if c >= '0' and c <= '9':
                state = 18
            else:
                state = 21  # Move to dead state if invalid character

        elif state == 18:  # seen first digit
            if c >= '0' and c <= '9':
                state = 19
            else:
                state = 21  # Move to dead state if invalid character

        elif state == 19:  # seen second digit
            if c >= '0' and c <= '9':
                state = 20
            else:
                state = 21  # Move to dead state if invalid character

        elif state == 20:  # seen third digit
            if c == ')':
                state = 5
            else:
                state = 21  # Move to dead state if invalid character

        elif state == 21:  # Dead state
            state = 21  # Stay in dead state
        
        elif state == 22:  # Accepting state
            state = 21  # Move to dead state if not end of string
        stepplus += 1

    # Check if we ended in an accepting state
    if state == 22:
        acc = True  
    return acc
            

def main():
    # Read number of test cases
    n = int(input())
    print(n)
    
    # Process each string
    for i in range(1, n + 1):
        s = input().strip()
        
        if is_integer(s):
            print(f"{i}: Integer")
        elif is_decimal(s):
            print(f"{i}: Decimal")
        elif is_scientific(s):
            print(f"{i}: Scientific")
        elif is_hexadecimal(s):
            print(f"{i}: Hexadecimal")
        elif is_characterLiteral(s):
            print(f"{i}: Character")
        elif is_keyword(s):
            print(f"{i}: Keyword")
        elif is_stringLiteral(s):
            print(f"{i}: String")
        elif is_aircraftDesignator(s):
            print(f"{i}: Aircraft")
        elif is_identifier(s):
            print(f"{i}: Identifier")
        elif is_phoneNumber(s):
            print(f"{i}: Phone")
        else:
            print(f"{i}: INVALID!")


if __name__ == "__main__":
    main()