import can
import time
import threading

# Create virtual CAN bus
bus = can.interface.Bus('test', bustype='virtual')

# Node 1: Engine ECU - sends RPM data
def engine_ecu():
    for i in range(5):
        rpm = 1000 + (i * 500)
        msg = can.Message(arbitration_id=0x100, 
                          data=[rpm >> 8, rpm & 0xFF, 0, 0, 0, 0, 0, 0],
                          is_extended_id=False)
        bus.send(msg)
        print(f"[Engine ECU] Sent: ID=0x{msg.arbitration_id:03X} | RPM={rpm} | Data={list(msg.data)}")
        time.sleep(1)

# Node 2: Temperature Sensor - sends coolant temp
def temp_sensor():
    for i in range(5):
        temp = 70 + i
        msg = can.Message(arbitration_id=0x200,
                          data=[temp, 0, 0, 0, 0, 0, 0, 0],
                          is_extended_id=False)
        bus.send(msg)
        print(f"[Temp Sensor] Sent: ID=0x{msg.arbitration_id:03X} | Temp={temp}C | Data={list(msg.data)}")
        time.sleep(1.5)

# Node 3: Dashboard - receives and displays all messages
def dashboard():
    print("\n[Dashboard] Listening for CAN messages...\n")
    end_time = time.time() + 8
    while time.time() < end_time:
        msg = bus.recv(timeout=1)
        if msg is not None:
            if msg.arbitration_id == 0x100:
                rpm = (msg.data[0] << 8) | msg.data[1]
                print(f"[Dashboard] RECEIVED -> Engine RPM: {rpm}")
            elif msg.arbitration_id == 0x200:
                print(f"[Dashboard] RECEIVED -> Coolant Temp: {msg.data[0]}C")

print("=== CAN Bus Communication Lab Simulation ===\n")
print("Bus initialized: Virtual CAN Bus\n")

# Start all nodes as threads
t1 = threading.Thread(target=engine_ecu)
t2 = threading.Thread(target=temp_sensor)
t3 = threading.Thread(target=dashboard)

t3.start()
time.sleep(0.5)
t1.start()
t2.start()

t1.join()
t2.join()
t3.join()

print("\n=== Simulation Complete ===")
