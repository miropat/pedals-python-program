import serial
import pyvjoy

# Setup vJoy device
j = pyvjoy.VJoyDevice(1)

# Open serial connection (change COM port if needed)
ser = serial.Serial("COM9", 115200)

# Calibration zones for throttle
THROTTLE_MIN = 40    # ignore noise below this
THROTTLE_MAX = 350  # treat anything above this as full throttle

# Calibration zones for brake
BRAKE_MIN = 50       # ignore noise below this

BRAKE_MAX = 400     # treat anything above this as full brake

# Max value for vJoy axis
MAX_VJOY_VALUE = 32767

while True:
    try:
        # Read one line from serial and split into values
        line = ser.readline().decode().strip()
        data = line.split(",")  # assuming Arduino sends "throttle,brake"
        
        throttle_raw = int(data[0])
        brake_raw = int(data[1])

        # --- Map throttle ---
        if throttle_raw < THROTTLE_MIN:
            throttle_vjoy = 0
        elif throttle_raw > THROTTLE_MAX:
            throttle_vjoy = MAX_VJOY_VALUE
        else:
            throttle_vjoy = int(
                (throttle_raw - THROTTLE_MIN) / (THROTTLE_MAX - THROTTLE_MIN) * MAX_VJOY_VALUE
            )

        # --- Map brake ---
        if brake_raw < BRAKE_MIN:
            brake_vjoy = 0
        elif brake_raw > BRAKE_MAX:
            brake_vjoy = MAX_VJOY_VALUE
        else:
            brake_vjoy = int(
                (brake_raw - BRAKE_MIN) / (BRAKE_MAX - BRAKE_MIN) * MAX_VJOY_VALUE
            )

        # Send values to vJoy
        j.set_axis(pyvjoy.HID_USAGE_X, throttle_vjoy)  # X axis = throttle
        j.set_axis(pyvjoy.HID_USAGE_Y, brake_vjoy)     # Y axis = brake

        # Debug prints
        print(
            f"Throttle RAW: {throttle_raw:4d} -> vJoy: {throttle_vjoy:5d} | "
            f"Brake RAW: {brake_raw:4d} -> vJoy: {brake_vjoy:5d}"
        )

    except Exception as e:
        print("Error:", e)
