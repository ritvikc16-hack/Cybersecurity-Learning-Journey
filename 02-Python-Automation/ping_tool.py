import os

target = "8.8.8.8"
print(f"Checking if {target} is online...")

response = os.system("ping -c 1 " + target)

if response == 0:
    print(f"{target} is UP!")
else:
    print(f"{target} is DOWN!")
