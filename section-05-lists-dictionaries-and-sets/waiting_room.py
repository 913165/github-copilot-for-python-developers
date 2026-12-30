patients = ["Emma", "Jack", "Olivia"]
print(patients)

patients.append("Oscar")
print(patients)

patients.insert(0, "Grace")
print(patients)

patients[2] = "Jake"
print(patients)

patients.remove("Olivia")
print(patients)

next_patient = patients.pop(0)
print(patients)
print("Next:", next_patient)
