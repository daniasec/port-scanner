import sys
import socket
from datetime import datetime as dt


if len(sys.argv) ==2:
    target= socket.gethostbyname(sys.argv[1])
else:
    print ("Invalid Syntax")
    print ("Syntax will be: python3 portscanner.py <ip>")
    sys.exit()

#banners
print("-" * 50)
print ("Target IP : " + target)
time1 = dt.now()
print("Start Time: " + str(time1))
print("-" * 50)


 #check any port is open or not
check =False
try:
    for port in range(80,100):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        socket.setdefaulttimeout(0.9)
        print("Scanning the port : {} " .format(port))
        result= s.connect_ex((target,port))
        if (result==0) :
            check = True
            print ("The Open port is : {}". format(port))
        s.close()

except KeyboardInterrupt:
    print("Key has been pressed")
    sys.exit()

except socket.gaierror:
    print ("Host is not up")
    sys.exit()

except socket.error:
    print("Could not found server")
    sys.exit()

time2 = dt.now()
if (check ==False):
    print("None of the ports is open")

print("Time Latency or Time Taken : " + str(time2 - time1))
print("-" * 50)



