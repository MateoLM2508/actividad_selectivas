parcial = float(input("nota parciales (0-100):"))
proyecto = float(input("nota proyecto (0-100):"))
examen = float(input("nota examen final (0-100):"))

if (parcial < 0 or parcial > 100) or (proyecto < 0 or proyecto > 100) or (examen < 0 or examen > 100):
    print("error: las notas deben estar entre 0 y 100")
else:
    nota_final = (parcial * 0.4) + (proyecto * 0.3) + (examen * 0.3)
    print("calificacion final:", nota_final)    