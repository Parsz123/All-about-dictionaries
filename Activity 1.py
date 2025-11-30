student_data = {
    'id1': {'name': ['Parshva'], 'class': ['V'], 'subject_integration': ['coding']},
    'id2': {'name': ['David'], 'class': ['V'], 'subject_integration': ['coding']},
    'id3': {'name': ['Parshva'], 'class': ['V'], 'subject_integration': ['coding']},
    'id4': {'name': ['Surya'], 'class': ['V'], 'subject_integration': ['coding']}
}

result = {}
for key, value in student_data.items():
    if value not in result.values():
        result[key] = value

print(result)