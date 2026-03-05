movies_db = {}
cast_dhur = ["Ranveer Singh", "Akshaye Khanna", "Sara Arjun", 2025, "100 cr"]
cast_animal = ["Ranbir Kapoor", "Rashmika Mandanna", "Anil Kapoor", 2023, "900 cr"] 
cast_jawan = ["Shah Rukh Khan", "Nayanthara", "Vijay Sethupathi", 2023, "1100 cr"] 
cast_pathaan = ["Shah Rukh Khan", "Deepika Padukone", "John Abraham", 2023, "1050 cr"]
movies_db["Dhurandar"] = cast_dhur
movies_db["Animal"] = cast_animal
movies_db["Jawan"] = cast_jawan
movies_db["Pathaan"] = cast_pathaan
print(movies_db)
# for k,v in movies_db.items():
#     for n in v :
#         if n=="Akshay kanna":
#             count=count+1
#             print(k)
v1=movies_db.get(cast_dhur)
print(v1)