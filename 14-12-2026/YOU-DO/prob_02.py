# Reconcile a Volunteer Roster 

active_ids = {"V01", "V02", "V04"} 

for item in active_ids: 
    print(item) 

active_ids.add("V03") 
print(active_ids) 

active_ids.update(("V05", "V06")) 
print(active_ids) 

active_ids.remove("V02") 
print(active_ids) 

active_ids.discard("V09") 
print(active_ids) 
