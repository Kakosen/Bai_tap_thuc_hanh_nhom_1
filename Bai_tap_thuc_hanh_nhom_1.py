import time 
from datetime import datetime
import board
import adafruit_dht

dhtDevice = adafruit_dht.DHT11(board.D14)

print("Bat dau ghi log du lieu DHT11")

while True:
	try:
		temperature = dhtDevice.temperature
		humidity = dhtDevice.humidity
		
		now = datetime.now()
		time_str = now.strftime("%Y-%m-%d %H-%m-%S")
		log_line = f"{time_str} {temperature}oC {humidity}%\n"
		
		with open("log.txt", "a", encoding = "utf-8") as file:
			file.write(log_line)
		print(f"Da ghi: {log_line.strip()}")
		
	except RuntimeError as error:
		time.sleep(2.0)
		continue
	except Exception as error:
		dhtDevice.exit()
		raise error
	time.sleep(5.0)
