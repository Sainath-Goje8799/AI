def medical_expert_system():
    print("==========MEDICAL EXPERT SYSTEM===============")

    fever = input("Do you have a fever ? (YES/NO):")
    cough = input("DO you have a cough ? (YES/No): ")
    headach = input("Do you have a headach? (YES/NO)")
    stomach_pain = input("DO you have a stomach pain? (yes/no)")

    if fever =="Yes" and cough =="Yes":
        print("Diagnosis : you may have flu")

    elif fever == "Yes" and headach =="Yes":
        print("Diagnosis: you may have a viral fever")

    elif stomach_pain == "Yes":
        print("Diagnosis: you may have a grastic problem")
    
    else:
        print("Diagnosis : you may seem normal")

medical_expert_system()