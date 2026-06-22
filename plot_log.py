import matplotlib
matplotlib.use('Agg') # 💡 Thêm dòng này để chạy trên Raspberry Pi không có màn hình
import matplotlib.pyplot as plt

times = []
temps = []
humidity = []

with open("log.txt", "r") as file:
    for line in file:
        parts = line.strip().split()
        if len(parts) == 4:
            time = parts[0] + " " + parts[1]
            temp_str = parts[2].replace("oC", "")
            hum_str = parts[3].replace("%", "")

            times.append(time)
            temps.append(float(temp_str))
            humidity.append(float(hum_str))

plt.figure(figsize=(12,6))
plt.plot(times, humidity, marker="o", color="blue", label="Độ ẩm (%)")
plt.plot(times, temps, marker="x", color="red", label="Nhiệt độ (°C)")

plt.title("Nhiệt độ và độ ẩm theo thời gian")
plt.xlabel("Thời gian")
plt.ylabel("Giá trị")
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()

# plt.show() # ❌ Xóa hoặc tắt dòng này đi
plt.savefig("do_thi.png") # 💡 Thay bằng dòng này để lưu thành file ảnh
print("Đã vẽ xong! Biểu đồ được lưu tại file do_thi.png")
