#!/usr/bin/env python3
def is_integer(s): #working
    """
    Hand-coded finite automaton to recognize integers.
    Using the switch-case style automaton encoding from class.
    
    States:
    1 = start state
    2 = seen at least one digit (accepting state)
    3 = seen '+' or '-' 
    4 = dead state (non-accepting)
    """
    
    state = 1  # Start in state 1
    stepplus = 0  # Character counter (as requested in the homework)
    acc = False  # Acceptance flag
    
    # Process each character in the string
    while stepplus < len(s):
        c = s[stepplus]
        
        # State transitions using if-elif structure (like SWITCH-CASE)
        if state == 1:  # Start state
            if c == '+' or c == '-':
                state = 3
            elif c >= '0' and c <= '9':
                state = 2
            else:
                state = 4  # Move to non-accepting state if invalid character
                
        elif state == 2:  # Accepting state (seen digit)
            if c >= '0' and c <= '9':
                state = 2  # Stay in accepting state
            else:
                state = 4  # Move to non-accepting state if not a digit
                
        elif state == 3:  # After sign
            if c >= '0' and c <= '9':
                state = 2  # Move to accepting state
            else:
                state = 4  # Move to non-accepting state so no -e123123 passing

        elif state == 4:  # Dead state 
            state = 4  # Stay in dead state
            
        stepplus += 1
    
    # Check if we ended in an accepting state
    if state == 2:
        acc = True
    
    return acc

def is_decimal(s): #working
    """
    Hand-coded finite automaton to recognize decimal numbers.
    Using the switch-case style automaton encoding from class.
    
    States:
    1 = start state
    2 = seen at least one digit before decimal point 
    3 = seen '+' or '-' 
    4 = seen decimal point ('.')
    5 = seen at least one digit after decimal point (accepting state)
    6 = dead state (non-accepting)
    """
    
    state = 1  # Start in state 1
    stepplus = 0  # Character counter (as requested in the homework)
    acc = False  # Acceptance flag
    
    # Process each character in the string
    while stepplus < len(s):
        c = s[stepplus]
        
        # State transitions using if-elif structure (like SWITCH-CASE)
        if state == 1:  # Start state
            if c == '+' or c == '-':
                state = 3
            elif c >= '0' and c <= '9':
                state = 2
            else:
                state = 6  # Move to non-accepting state if invalid character
                
        elif state == 2:  # 
            if c >= '0' and c <= '9':
                state = 2  # Stay in
            elif c == '.':
                state = 4  # Move to state after decimal
            else:
                state = 6  # Move to dead state if not a digit or '.'
                
        elif state == 3:  # After sign 
            if c >= '0' and c <= '9':
                state = 2  # Move to accepting state
            else:
                state = 6  # Move to non-accepting state
              
        elif state == 4:  # After decimal point
            if c >= '0' and c <= '9':
                state = 5  # Move to accepting state after decimal
            else:
                state = 6  # Move to non-accepting state
               
        elif state == 5:  # Accepting state (seen digit after decimal)
            if c >= '0' and c <= '9':
                state = 5  # Stay in accepting state
            else:
                state = 6  # Move to non-accepting state if not a digit
        
        elif state == 6:  # Dead state 
            state = 6  # Stay in dead state
        
        stepplus += 1


        # Check if we ended in an accepting state
    if state == 5:
        acc = True
    
    return acc

def is_scientific(s): #DO a few more test cases but for his example it works
    """
    Hand-coded finite automaton to recognize decimal numbers.
    Using the switch-case style automaton encoding from class.
    
    States:
    1 = start state
    2 = seen at least one digit before decimal point 
    3 = seen '+' or '-' 
    4 = seen decimal point ('.')
    5 = seen at least one digit after decimal point 
    --------delete before sumbit but im tired this is to show ^^^^ is the same as decimal VVVV is scientific-------
    6 = seen 'e' or 'E'
    7 = seen + or - after 'e' or 'E' 
    8 = seen at least one digit after 'e' or 'E' (accepting state)
    9 = dead state (non-accepting)
    """
    
    state = 1  # Start in state 1
    stepplus = 0  # Character counter (as requested in the homework)
    acc = False  # Acceptance flag
    
    # Process each character in the string
    while stepplus < len(s):
        c = s[stepplus]
        
        # State transitions using if-elif structure (like SWITCH-CASE)
        if state == 1:  # Start state
            if c == '+' or c == '-':
                state = 3
            elif c >= '0' and c <= '9':
                state = 2
            else:
                state = 9  # Move dead state if invalid character
                
        elif state == 2:  # 
            if c >= '0' and c <= '9':
                state = 2  # Stay in
            elif c == '.':
                state = 4  # Move to state after decimal
            else:
                state = 9  # Move to dead state if not a digit or '.'
                
        elif state == 3:  # After sign 
            if c >= '0' and c <= '9':
                state = 2  # Move to accepting state
            else:
                state = 9  # Move to non-accepting state
              
        elif state == 4:  # After decimal point
            if c >= '0' and c <= '9':
                state = 5  # Move to accepting state after decimal
            else:
                state = 9  # Move to dead state
               
        elif state == 5:  # Accepting state (seen digit after decimal)
            if c >= '0' and c <= '9':
                state = 5  # Stay in accepting state
            elif c == 'e' or c == 'E':
                state = 6  # Move to state after 'e' or 'E'
            else:
                state = 9  # Move to dead state if not a digit

        elif state == 6:  # After 'e' or 'E'
            if c == '+' or c == '-':
                state = 7  # Move to state after sign
            elif c >= '0' and c <= '9':
                state = 8  # Move to accepting state
            else:
                state = 9  # Move to dead state if not a digit or sign

        elif state == 7:  # After sign following 'e' or 'E'
            if c >= '0' and c <= '9':
                state = 8  # Move to accepting state
            else:
                state = 9  # Move to dead state if not a digit

        elif state == 8:  # Accepting state (seen digit after 'e' or 'E')
            if c >= '0' and c <= '9':
                state = 8  # Stay in accepting state
            else:
                state = 9  # Move to dead state if not a digit
        
        elif state == 9:  # Dead state 
            state = 9  # Stay in dead state
        
        stepplus += 1


        # Check if we ended in an accepting state
    if state == 8:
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
        else:
            print(f"{i}: INVALID!")


if __name__ == "__main__":
    main()