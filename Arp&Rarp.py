arp = {}

while True:
    print("\n1. Add IP and MAC")
    print("2. ARP (IP to MAC)")
    print("3. RARP (MAC to IP)")
    print("4. Exit")

    ch = input("Enter choice: ")

    if ch == "1":
        ip = input("Enter IP Address: ")
        mac = input("Enter MAC Address: ")
        arp[ip] = mac.upper()
        print("Address Added Successfully")

    elif ch == "2":
        ip = input("Enter IP Address: ")
        if ip in arp:
            print("MAC Address:", arp[ip])
        else:
            print("IP Not Found")

    elif ch == "3":
        mac = input("Enter MAC Address: ").upper()
        found = False

        for ip in arp:
            if arp[ip] == mac:
                print("IP Address:", ip)
                found = True
                break

        if not found:
            print("MAC Not Found")

    elif ch == "4":
        print("Program Terminated")
        break

    else:
        print("Invalid Choice")
