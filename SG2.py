def transition(state,c):
    if state ==0:
        if c.isdigit(): return 3
        if c=='+': return 65
        if c=='-': return 66
        if c=='*': return 67
        if c=='/': return 68
        if c=='<': return 69
        if c=='>': return 70
        if c=='=': return 71
        if c=='(': return 72
        if c==')': return 73
        if c==';': return 74
        if c=='.': return 75
        if c==',': return 76
        if c=='`': return 77
        if c=='f': return 5
        if c=='b': return 8
        if c=='e': return 13
        if c=='p': return 16
        if c=='d': return 23
        if c=='v': return 25
        if c=='c': return 33
        if c=='r': return 41
        if c=='i': return 45
        if c=='a': return 59
        if c=='o': return 60
        if c=='n': return 62
        if c.isalpha() and c.isascii():return 1
        return False
        
    if state == 1:
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2

    if state == 2:
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2

    if state ==3:
        if c.isdigit(): return 3
        elif c.isalpha() and c.isascii(): return 4
       
    if state ==4:
        if c.isalpha() and c.isascii(): return 4
        if c.isdigit(): return 78

    if state ==78:
       if c.isdigit(): return 78
       if c.isalpha() and c.isascii(): return 4

    if state==5:
       if c=='o': return 6
       if c.isalpha() and c.isascii(): return 1
       if c.isdigit(): return 2

    if state==6:
       if c=='r': return 7
       if c.isalpha() and c.isascii(): return 1
       if c.isdigit(): return 2

    if state==7: #trj3 for
       if c.isalpha() and c.isascii(): return 1
       if c.isdigit(): return 2

    if state==23:
       if c=='o': return 24
       if c.isalpha() and c.isascii(): return 1
       if c.isdigit(): return 2   
            
    if state==24:
       if c.isalpha() and c.isascii(): return 1
       if c.isdigit(): return 2
    
    if state==59:
       if c=='n': return 81
       if c.isalpha() and c.isascii(): return 1
       if c.isdigit(): return 2

    if state==81:
         if c=='d':return 82
         if c.isalpha() and c.isascii(): return 1
         if c.isdigit(): return 2

    if state==82:
        if c.isalpha() and c.isascii():return 1
        if c.isdigit():return 2

    if state==13:
       if c=='n':return 14
       if c.isalpha() and c.isascii(): return 1
       if c.isdigit(): return 2

    if state==14:
       if c=='d':return 15
       if c.isalpha() and c.isascii(): return 1
       if c.isdigit(): return 2

    if state==15:
         if c.isalpha() and c.isascii(): return 1
         if c.isdigit(): return 2

    if state==60:
         if c=='r':return 61
         if c.isalpha() and c.isascii(): return 1
         if c.isdigit(): return 2

    if state==61:
         if c.isalpha() and c.isascii(): return 1
         if c.isdigit(): return 2

    if state==62:
         if c=='o':return 63
         if c.isalpha() and c.isascii(): return 1
         if c.isdigit(): return 2

    if state==63:
         if c=='t':return 64
         if c.isalpha() and c.isascii(): return 1
         if c.isdigit(): return 2

    if state==64:
         if c.isalpha() and c.isascii(): return 1
         if c.isdigit(): return 2

    if state==8:
         if c=='e':return 9
         if c=='o': return 52
         if c.isalpha() and c.isascii(): return 1
         if c.isdigit(): return 2

    if state==9:
        if c=='g':return 10
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2    

    if state==10:
        if c=='i':return 11
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2

    if state==11:
        if c=='n':return 12
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2

    if state==12:
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2

    if state==52:
        if c=='o':return 53
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2

    if state==53: 
        if c=='l':return 54  
        if c.isalpha() and c.isascii(): return 1 
        if c.isdigit(): return 2

    if state==54:
        if c=='e':return 55
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2 

    if state==55:
        if c=='a':return 79
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2                

    if state==79:
        if c=='n':return 80
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2

    if state==80:
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2

    if state==16:
        if c=='r':return 17
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2

    if state==17: 
        if c=='o' : return 18
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2

    if state==18:
        if c=='g' : return 19
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2    

    if state==19:
        if c=='r' : return 20
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2

    if state==20:
        if c=='a' : return 21
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2

    if state==21:
        if c=='m' : return 22
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2

    if state==22:
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2

    if state==25:
        if c=='a':return 26
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2

    if state==26:  
        if c=='r': return 27
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2

    if state==27:
        if c=='i': return 28
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2

    if state==28:
        if c=='a': return 29
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2 

    if state==29:
        if c=='b': return 30
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2

    if state==30:
        if c=='l': return 31
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2

    if state==31:
        if c=='e': return 32
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2

    if state==32:
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2

    if state==33:   
        if c=='o': return 34
        if c=='h': return 56
        if c.isalpha() and c.isascii(): return 1 
        if c.isdigit(): return 2

    if state==34:
        if c=='n': return 35
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2

    if state==35:   
        if c=='s': return 36
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2

    if state==36:
        if c=='t': return 37
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2

    if state==37:
        if c=='a': return 38
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2

    if state==38:
        if c=='n': return 39
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2

    if state==39:
        if c=='t': return 40
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2

    if state==40:
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2

    if state==56:
        if c=='a': return 57
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2

    if state==57:
        if c=='r': return 58
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2

    if state==58:
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2

    if state==41:
        if c=='e': return 42
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2

    if state==42:
        if c=='a':return 43
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2

    if state==43:
        if c=='l':return 44
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2  

    if state==44:
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2

    if state==45:
        if c=='n':return 46
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2  

    if state==46:
        if c=='t': return 47
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2

    if state==47: 
        if c=='e': return 48
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2

    if state==48:
        if c=='g': return 49
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2

    if state==49:
        if c=='e': return 50
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2

    if state==50:
        if c=='r': return 51
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2

    if state==51:
        if c.isalpha() and c.isascii(): return 1
        if c.isdigit(): return 2

    return False
def analyze_file(input_file, token_file, error_file):
    with open(input_file, "r", encoding="utf-8") as file:
        text = file.read().lower()
    list_of_tokens = []
    errors = {}
    i = 0
    line_number=1
    while i < len(text):
        if text[i]=="\n":
            line_number += 1
            i+=1
            continue
        if text[i].isspace():
            i += 1
            continue
        token = ""
        state = 0
        while i < len(text):
            c = text[i]
            next_state = transition(state, c)
            if next_state is False:
                break
            state = next_state
            token = token + text[i]
            i += 1
        #yclassy tokens
        if token == "":
            char = text[i]
            if char not in errors:
                errors[char]=[]
            errors[char].append(line_number)
            i += 1

        elif state in [7,24,82,15,61,64,12,80,22,32,40,58,44,51]:
            list_of_tokens.append([token, "keyword"])

        elif state in [1,5,6,23,59,81,13,14,60,62,63,8,9,10,11,52,53,54,55,79,
            16,17,18,19,20,21,25,26,27,28,29,30,31,33,34,35,36,37,38,39,
            56,57,41,42,43,45,46,47,48,49,50]:
            list_of_tokens.append([token, "L_identifier"])

        elif state == 3:
            list_of_tokens.append([token, "Constant"])

        elif state == 78:
            list_of_tokens.append([token, "C_identifier"])

        elif state in [65,66,67,68,69,70,71,72,73,74,75,76,77]:
            list_of_tokens.append([token, "special character"])

        else:
            char=token
            if char not in errors :
                errors[char]=[]
            errors[char].append(line_number)
                
    with open(token_file, "w", encoding="utf-8") as file:
        for element in list_of_tokens:
            file.write(str(element) + "\n")
   
    with open(error_file, "w", encoding="utf-8") as file:
        if errors:
            for char, lines in errors.items():
                file.write("-Unknown token:" +char +"\n")
                file.write("Number of occurrences: " + str(len(lines))+"\n")
                file.write("Lines: " + ", ".join(map(str,sorted(set(lines))))+"\n\n")
        else:
            file.write("No errors found")

    print("Results for", input_file)
    print("Tokens:", list_of_tokens)
    print("Errors:", errors)
analyze_file("Scanner1_correct.txt",
             "Scanner1_tokens.txt",
             "Scanner1_errors.txt")
analyze_file("Scanner2_incorrect.txt",
             "Scanner2_tokens.txt",
             "Scanner2_errors.txt")
