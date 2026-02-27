import time


#ex0 (inport time)

# def lower_crane(sec=3):
#    print("lowering crane...")
#    time.sleep(sec)
# def spin_crane(sec=3):
#    print("drilling")
#    time.sleep(sec)
# def retract_crane(sec=3):
#    print("retracting...")
#    time.sleep(sec)

# for i in range (5):
#    print(f"hole {i+1}")
#    lower_crane()
#    spin_crane()
#    retract_crane()
# print("process complete")




#ex1

# def temp_sensor(C):
#    F = C * 9/5 +32
#    if C<-50:
#        print("danger: temperature too low")
#    if C>180:
#        print("danger: temperature too high")
#    else:
#        print("sensor is working within intended temp range")
#    print(f"current temp is {C} celsius and {F} fahrenheit")

# def volt_sensor(V):
#    if V>10:
#        print("danger: voltage excessively high, undervolt required")
#    if V<8.3:
#        print("danger: voltage too low")
#    else:
#        print("sensor is working within designed voltage range")
#    print(f"current voltage is {V} volts")

# temp_sensor(58)
# volt_sensor(9)




#ex2

# raw_data = " TEMP_DATA:25.678 "
# raw_data = raw_data.strip()
# clean_data = raw_data.removeprefix("TEMP_DATA:")
# print(clean_data)






#ex3

# torques = [1.2, 5.5, 0.8, 10.2, 4.9, -2.1, 7.0]
# safetorque = [r for r in torques if abs(r)<=5.0]
# safetorque.append(0.0)
# print(safetorque)






#ex4

# raw_gps = (10.823, 106.629, 5.0)
# lat, lon, _ = raw_gps   # underscore method
# lat_lon = raw_gps[0:2]   # slicing method 
# def get_velocity(velocity,axis):
#     return velocity[axis]
# print(f"velocity of axis x: {get_velocity(raw_gps, 0)}")
# print(f"velocity of axis y: {get_velocity(raw_gps, 1)}")







#ex5

# sensor_cfg = {"id": 101, "type": "Lidar", "range": [0.1, 30.0]}
# sensor_cfg["range"] = [0.1, 50.0]
# sensor_cfg["status"] = "active"
# active_types = ["Lidar", "Camera", "Lidar", "IMU", "Camera"]
# unique_sensor = set(active_types)
# print(f"there are {len(unique_sensor)} unique sensors")
# print(f"the unique sensors are {unique_sensor})





#ex6

# dist = 0.8
# emergency_stop = False

# if emergency_stop == True:
#     mode = "EStop"
# elif dist < 0.5:
#     mode = "Collision"
# elif 0.5 <= dist <= 1.5:
#     mode = "Warning"
# else:
#     mode = "Normal"

# print (f"System: {mode}")





#ex7
# voltages = [12.6, 12.5, 12.2, 11.8, 11.5, 10.8, 10.2]
# for index, value in enumerate(voltages):
#     print(f"Index {index}: {value}")

# initial_voltage = 12
# current_voltage = initial_voltage
# while current_voltage > 10:
#     print (f"current voltage: {round(current_voltage, 1)}")
#     current_voltage = current_voltage - 0.2
#     if current_voltage <= 10.5:
#         print(f"low battery")
#         break

# for value in voltages:
#     if value > 12.0:
#         continue
#     if value < 11.0:
#         break
#    print(value)






#ex8 
# def send_motor_command(rpm: float, motor_id: int = 0):
#     if rpm > 1000:
#         raise ValueError(f"safety limit exceeded, {rpm} rpm is too high")
#     return (motor_id, rpm)

# commands = [500,1000,1500,300,100]
# for value in commands:
#     try:
#         m_id, speed = send_motor_command(value, motor_id=1)
#         print(f"SUCCESS: Motor {m_id} set to {speed} RPM")
#     except ValueError as e:
#         print(f"CRITICAL ALERT: {e}")





#ex9
class PressureSensor:
    def __init__(self):
        self._pressure = 0.0

    def update_reading(self, value:float):
        if not 0 <= value <= 10.0:
            raise ValueError (f"error, current value ({value}) out of range (0, 10).")
        self._pressure = value
    
    @property
    def current_pressure(self):
        return self._pressure    
    
sensor_log = [2.5, 4.8, 11.0]
sensor_check = PressureSensor()
for reading in sensor_log:
    try:
        sensor_check.update_reading(reading)
        print (f"all values checked, sensor values after logged: {sensor_check.current_pressure}")
    except ValueError as error_message:
        print (error_message)