import time
battery = 10

while battery < 100 :
    time.sleep(1)
    battery += 10
    print(f"charging.. total pecentage: {battery}%")
    if battery >= 80 and battery < 100:
        time.sleep(2)
        print(f"fast charging slowing down..")        
print("charging completed")