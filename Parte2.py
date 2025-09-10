import re

def validate(tokens):
    if len(tokens) < 3 or tokens[-1] != ';': 
        return "Error: sintaxis inválida"
    
    cmd, entity = tokens[0], tokens[1]
    student_pattern = r'^202[0-9]-[0-9]{5}$'
    course_pattern = r'^[A-Z]{3}[0-9]{3}$'
    
    if (cmd, entity) == ('INSERT', 'estudiante') and len(tokens) == 5:
        return "OK" if tokens[2].isalpha() and re.match(student_pattern, tokens[3]) else f"Error: código de estudiante inválido ({tokens[3]})"
    elif (cmd, entity) == ('INSERT', 'curso') and len(tokens) == 5:
        return "OK" if tokens[2].isalpha() and re.match(course_pattern, tokens[3]) else f"Error: código de curso inválido ({tokens[3]})"
    elif (cmd, entity) == ('SHOW', 'estudiante') and len(tokens) == 4:
        return "OK" if tokens[2].isalpha() else f"Error: nombre inválido ({tokens[2]})"
    elif (cmd, entity) == ('SHOW', 'curso') and len(tokens) == 4:
        return "OK" if re.match(course_pattern, tokens[2]) else f"Error: código de curso inválido ({tokens[2]})"
    
    return "Error: sintaxis inválida"

def execute(line):
    tokens = line.strip().replace(';', ' ;').split()
    result = validate(tokens)
    return "Instrucción válida: ejecutada" if result == "OK" else result

# Leer y procesar archivo
with open("programa.txt", 'r') as file:
    for line in file:
        if line.strip():
            print(execute(line))