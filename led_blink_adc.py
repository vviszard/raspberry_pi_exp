import serial
import time

SERIAL_PORT = '/dev/serial0'

BAUD_RATE = 9600

try:
    ser = serial.Serial(SERIAL_PORT, BAUD_RATE)
    print(f"Successfully opened serial port: {SERIAL_PORT} at {BAUD_RATE} baud.")
    print("Waiting for data from ESP32...")
    time.sleep(1)

except serial.SerialException as e:
    print(f"Error opening serial port {SERIAL_PORT}: {e}")
    exit()
    
while True:
    try:
        if ser.in_waiting > 0:
            line = ser.readline()
            
            data_str = line.decode('utf-8').strip()
            
            try:
                adc_value = int(data_str)
                percent = round((adc_value/4095)*100,1)
                print(f"Recieved ADC value: {adc_value}")
                print(f"\nMapped Percent Value: {percent}%")
            
            except ValueError:
                print(f"Recieved non-numeric data: {data_str}")
    except serial.SerialException as e:
        print(f"Serial Communication Error: {e}")
        break
    except KeyboardInterrupt:
        print("\nProgram aborted")

ser.close()
print("Serial Port Closed.")
