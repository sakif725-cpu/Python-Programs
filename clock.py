import time
my_time = int(input("Enter time (in seconds): "))
for x in range(my_time, 0, -1):
    seconds = x % 60
    minutes = int (x/60) % 60  #61 % 60
    hours = int(x / 3600)
    
    #61 sec | 00:01:01 done
    #60 sec | 00:00:60 done
    #59 sec | 00:00:59 done
    #3599 sec | 00:59:59
    #3600 sec | 01:00:00 done
    #3601 sec | 01:00:01 done
    #3663  sec | 01:01:03

    print(f"|{hours:02}:{minutes:02}:{seconds:02}")
   
    time.sleep(1)
print("Time up")    