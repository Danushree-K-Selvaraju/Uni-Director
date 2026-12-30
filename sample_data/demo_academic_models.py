# Uni Director - Academic Models Demonstration

from models.university import University
from models.programme import Programme


# Create a university object

university = University(
    name="Amrita Vishwa Vidyapeetham",
    country="India",
    campus="Coimbatore"
)


# Create a programme object

programme = Programme(
    university_id=university.university_id,
    degree="B.Tech",
    specialization="Computer Science and Engineering",
    regulation="Sample Regulation",
    total_semesters=8
)


# Display university details

print("========== UNIVERSITY ==========")

for key, value in university.to_dict().items():

    print(f"{key}: {value}")


# Display programme details

print("\n========== PROGRAMME ==========")

for key, value in programme.to_dict().items():

    print(f"{key}: {value}")


# Verify relationship

print("\n========== RELATIONSHIP ==========")

print(
    "Programme belongs to university:",
    programme.university_id == university.university_id
)