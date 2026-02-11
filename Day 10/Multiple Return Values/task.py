def format_name(f_name, l_name):
    if f_name == "" or l_name == "":
        return "Please provide valid input"
    formated_f_name = f_name.title()
    formated_l_name = l_name.title()
    return f"{formated_f_name} {formated_l_name}"
# function at return line. if you print anything after line it won't excecute

print(format_name(input("what is fname?") ,input("what is lname?")))
