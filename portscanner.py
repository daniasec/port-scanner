import sys
import socket
import errno
from datetime import datetime as dt

if len(sys.argv) == 2:
    target = socket.gethostbyname(sys.argv[1])
else:
    print("Invalid Syntax")
    print("Syntax will be: python3 portscanner.py <ip>")
    sys.exit()

# banners
print("-" * 50)
print("Target IP : " + target)
time1 = dt.now()
print("Start Time: " + str(time1))
print("-" * 50)

# check whether each port is open, closed or filtered
check = False
closed_count = 0
filtered_count = 0

try:
    for port in range(80, 100):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.9)
        print("Scanning the port : {}".format(port))
        result = s.connect_ex((target, port))

        if result == 0:
            check = True
            print("Port {} is OPEN".format(port))
        elif result in (errno.ECONNREFUSED, 10061):
            # target actively refused the connection
            closed_count += 1
            print("Port {} is CLOSED".format(port))
        else:
            # no response (timeout), likely dropped by a firewall
            filtered_count += 1
            print("Port {} is FILTERED (no response)".format(port))
        s.close()

except KeyboardInterrupt:
    print("Key has been pressed")
    sys.exit()

except socket.gaierror:
    print("Host is not up")
    sys.exit()

except socket.error:
    print("Could not found server")
    sys.exit()

time2 = dt.now()
if check == False:
    print("None of the ports is open")

print("Closed ports   : {}".format(closed_count))
print("Filtered ports : {}".format(filtered_count))
print("Time Latency or Time Taken : " + str(time2 - time1))
print("-" * 50)