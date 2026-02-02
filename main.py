import tkinter as tk
from weather_service import WeatherEngine
from config import UPDATE_INTERVAL

class WeatherWidget:
    def __init__(self):
        self.root = tk.Tk()
        self.engine = WeatherEngine()
        
        # Настройки окна-виджета
        self.root.title("AuraWeather")
        self.root.overrideredirect(True) # Убираем рамки Windows
        self.root.attributes("-topmost", True) # Всегда поверх окон
        self.root.geometry("250x350+100+100") # Размер и позиция
        
        # Перетаскивание виджета мышкой
        self.root.bind("<Button-1>", self.start_move)
        self.root.bind("<B1-Motion>", self.do_move)
        
        self.setup_ui()
        self.update_weather()
        self.root.mainloop()

    def setup_ui(self):
        self.main_frame = tk.Frame(self.root, padx=20, pady=20)
        self.main_frame.pack(expand=True, fill="both")

        self.temp_label = tk.Label(self.main_frame, font=("Arial", 44, "bold"))
        self.temp_label.pack()

        self.desc_label = tk.Label(self.main_frame, font=("Arial", 12))
        self.desc_label.pack()

        self.wind_label = tk.Label(self.main_frame, font=("Arial", 10))
        self.wind_label.pack(pady=5)

        self.forecast_frame = tk.Frame(self.main_frame, bg="white", alpha=0.5)
        self.forecast_frame.pack(fill="x", pady=10)

    def update_weather(self):
        raw_data = self.engine.get_data()
        if raw_data:
            w = self.engine.parse_forecast(raw_data)
            
            # Логика цвета
            color = "#808080" # Туман/Серый по умолчанию
            if w['temp'] > 30: color = "#FF4500" # Жара
            elif "clear" in w['condition']: color = "#FFD700" # Солнечно
            elif any(x in w['condition'] for x in ["rain", "snow", "clouds"]): color = "#4682B4" # Синий

            self.main_frame.configure(bg=color)
            for widget in self.main_frame.winfo_children():
                widget.configure(bg=color)

            # Вывод данных
            self.temp_label.config(text=f"{w['temp']}°C")
            self.desc_label.config(text=w['description'].capitalize())
            
            # Ветер: скорость + упрощенное направление
            dirs = ["С", "СВ", "В", "ЮВ", "Ю", "ЮЗ", "З", "СЗ"]
            dir_str = dirs[int((w['wind_deg'] + 22.5) // 45) % 8]
            self.wind_label.config(text=f"Ветер: {w['wind_speed']} м/с ({dir_str})")

            # Прогноз на будущее
            for child in self.forecast_frame.winfo_children():
                child.destroy()
            
            for f in w['future']:
                tk.Label(self.forecast_frame, text=f"{f['time']} : {f['temp']}°C", 
                         bg=color, font=("Arial", 9)).pack(side="top")

        self.root.after(UPDATE_INTERVAL * 1000, self.update_weather)

    def start_move(self, event):
        self.x = event.x
        self.y = event.y

    def do_move(self, event):
        deltax = event.x - self.x
        deltay = event.y - self.y
        x = self.root.winfo_x() + deltax
        y = self.root.winfo_y() + deltay
        self.root.geometry(f"+{x}+{y}")

if __name__ == "__main__":
    WeatherWidget()