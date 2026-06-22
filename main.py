import speech_recognition as sr

def transcribe_speech():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Đang điều chỉnh nhiễu môi trường... Xin chờ 2 giây.")
        recognizer.adjust_for_ambient_noise(source, duration=2)
        print("Mời bạn nói (Hỗ trợ cả Tiếng Việt và Tiếng Anh)...")
        
        audio_data = recognizer.listen(source)
        print("Đang xử lý dữ liệu âm thanh...")

    try:
        text = recognizer.recognize_google(audio_data, language='vi-VN')
        print("\nKết quả nhận diện:")
        print(f"-> {text}")
        return text
        
    except sr.UnknownValueError:
        print("Hệ thống không nghe rõ hoặc không nhận diện được âm thanh.")
    except sr.RequestError as e:
        print(f"Không thể kết nối đến dịch vụ Google Speech Recognition; {e}")

if __name__ == "__main__":
    transcribe_speech()
