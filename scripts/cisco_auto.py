from netmiko import ConnectHandler

device = {
    "device_type": "cisco_ios",
    "host": "10.10.20.35",
    "username": "developer",
    "password": "C1sco12345"
}

conn = ConnectHandler(**device)

output = conn.send_command("show ip interface brief")

print(output)

if "down" in output.lower():
    print("ALERT: Interface Down")