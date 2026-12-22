# Edit the Equipment Register 

equipment_codes = {"MIC01", "CAM02", "TRP03"} 

print(equipment_codes)

equipment_codes.add("LGT04") 

print(equipment_codes)

equipment_codes.update(("CAB05", "BAT06")) 

print(equipment_codes) 

equipment_codes.remove("CAM02") 

print(equipment_codes) 

equipment_codes.discard("MIX07") 

print(equipment_codes)