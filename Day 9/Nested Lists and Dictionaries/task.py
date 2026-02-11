indian = {
    "Tamil Nadu": "Chennai",
    "Karnataka": "Bengaluru"
}

detail_india={
    "Tamil Nadu": ["Chennai","Vellore","kanchipuram","Madurai"],
    "Karnataka": ["Bengaluru","Hassan","Tumkur","Coorg"]
}
#print vellore
for key in detail_india:
    if key == "Tamil Nadu":
     print(f"LOOPING THROUGH DIC:{detail_india[key]}")
    for name in detail_india[key]:
          if name == "Vellore":
              print(name)
# #print vellore
# print(detail_india["Tamil Nadu"][1])

l = ["a","b",["c","d"]]
print(l[2][1])
#
#
# travel_log = {
#     "Tamil Nadu":{
#         "cities": ["Chennai","Vellore","kanchipuram","Madurai"],
#         "total_vist":110
#     },
#     "Karnataka": {
#         "cities": ["Bengaluru","Hassan","Tumkur","Coorg"],
#         "total_visit": 90
#     }
# }
#
# print(travel_log["Tamil Nadu"]["cities"][2])
# print(travel_log["Karnataka"]["cities"][2])