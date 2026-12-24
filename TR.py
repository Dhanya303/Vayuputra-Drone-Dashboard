
from pymavlink import mavutil

print("VAYUPUTRA TELEMETRY RECEIVER")
print("--------------------------------")

# Listen for MAVLink packets on UDP port 15500
master = mavutil.mavlink_connection(
    "udpin:0.0.0.0:15500"
)

print("Waiting for Pixhawk heartbeat...")

while True:
    msg = master.recv_match(blocking=True)

    if msg is None:
        continue

    if msg.get_type() == "BAD_DATA":
        continue

    print(msg)

