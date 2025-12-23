def generate_checklist(keywords):
    checklist = []
    for kw in keywords[:5]:
        checklist.append(f"Student explained the concept of {kw}")
        checklist.append(f"Student justified the usage of {kw}")
    return checklist
