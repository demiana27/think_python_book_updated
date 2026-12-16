import utils.session
mins=42
secs=42
t0t_sec=mins*60+secs
print(t0t_sec)
miles=10/1.61
print(miles)
pace=t0t_sec/miles
print(pace)
pace_minutes = int(pace // 60)
pace_seconds = round(pace % 60)
print(pace_minutes, "minutes and", pace_seconds, "seconds per mile")

#speed=60/ pace in min 
average_speed_miles_perhour=3600/pace
print(average_speed_miles_perhour)