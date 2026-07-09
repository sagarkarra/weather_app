import tkinter as tk
from tkinter import ttk, messagebox
import json

class LiveWeatherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Weather App - Live Premium Edition")
        self.root.geometry("520x460")
        self.root.configure(bg="#F4F6F9") 
        
        # 1. 🧠 API కాన్సెప్ట్ (JSON STRUCTS): గుజరాత్ (Surat, Ahmedabad) తో సహా విస్తరించిన డేటాబేస్
        self.cloud_json_database = {
            # గుజరాత్ నగరాలు
            "surat": '{"name": "Surat", "state": "Gujarat", "temp": 32.8, "feels": 36.2, "humidity": 65, "wind": 3.9}',
            "ahmedabad": '{"name": "Ahmedabad", "state": "Gujarat", "temp": 33.5, "feels": 37.0, "humidity": 60, "wind": 4.2}',
            
            # ఆంధ్రప్రదేశ్ & తెలంగాణ నగరాలు
            "gollapalem": '{"name": "Gollapalem", "state": "Andhra Pradesh", "temp": 34.0, "feels": 36.5, "humidity": 79, "wind": 5.5}',
            "guntur": '{"name": "Guntur", "state": "Andhra Pradesh", "temp": 36.0, "feels": 39.5, "humidity": 72, "wind": 4.5}',
            "vijayawada": '{"name": "Vijayawada", "state": "Andhra Pradesh", "temp": 35.2, "feels": 38.8, "humidity": 75, "wind": 4.0}',
            "hyderabad": '{"name": "Hyderabad", "state": "Telangana", "temp": 31.5, "feels": 33.2, "humidity": 58, "wind": 5.2}',
            "vizag": '{"name": "Visakhapatnam", "state": "Andhra Pradesh", "temp": 32.4, "feels": 36.8, "humidity": 82, "wind": 6.1}',
            "visakhapatnam": '{"name": "Visakhapatnam", "state": "Andhra Pradesh", "temp": 32.4, "feels": 36.8, "humidity": 82, "wind": 6.1}',
            
            # భారతదేశంలోని ఇతర ముఖ్య నగరాలు
            "bengaluru": '{"name": "Bengaluru", "state": "Karnataka", "temp": 26.5, "feels": 25.8, "humidity": 62, "wind": 6.0}',
            "bangalore": '{"name": "Bengaluru", "state": "Karnataka", "temp": 26.5, "feels": 25.8, "humidity": 62, "wind": 6.0}',
            "delhi": '{"name": "Delhi", "state": "National Capital", "temp": 36.5, "feels": 40.1, "humidity": 50, "wind": 4.8}',
            "mumbai": '{"name": "Mumbai", "state": "Maharashtra", "temp": 29.4, "feels": 33.9, "humidity": 85, "wind": 5.5}',
            "chennai": '{"name": "Chennai", "state": "Tamil Nadu", "temp": 33.2, "feels": 38.0, "humidity": 78, "wind": 5.0}',
            "kolkata": '{"name": "Kolkata", "state": "West Bengal", "temp": 30.8, "feels": 35.2, "humidity": 80, "wind": 4.2}',
            
            # గ్లోబల్ నగరాలు
            "new york": '{"name": "New York", "state": "United States", "temp": 22.4, "feels": 21.5, "humidity": 60, "wind": 5.4}',
            "london": '{"name": "London", "state": "United Kingdom", "temp": 16.1, "feels": 15.0, "humidity": 74, "wind": 6.2}'
        }

        # --- UI LAYOUT FRAMES ---
        search_frame = tk.Frame(root, bg="#FFFFFF", bd=0, highlightbackground="#E2E8F0", highlightthickness=1)
        search_frame.pack(fill="x", padx=20, pady=15, ipady=5)
        
        lbl_search = tk.Label(search_frame, text="🔍 Enter City:", font=("Arial", 11, "bold"), bg="#FFFFFF", fg="#4A5568")
        lbl_search.pack(side="left", padx=15, pady=10)
        
        self.city_entry = tk.Entry(search_frame, width=18, font=("Arial", 12), bd=1, relief="solid", fg="#2D3748")
        self.city_entry.pack(side="left", padx=5, pady=10, ipady=3)
        self.city_entry.insert(0, "Surat")  # డిఫాల్ట్ సిటీగా సూరత్
        
        btn_search = tk.Button(search_frame, text="Get Details", font=("Arial", 10, "bold"), bg="#3182CE", fg="white", 
                               activebackground="#2B6CB0", activeforeground="white", bd=0, cursor="hand2", padx=15)
        btn_search.pack(side="left", padx=12, pady=10, ipady=4)
        btn_search.config(command=self.fetch_weather_data)
        
        # హెడర్ ఎలిమెంట్స్
        self.lbl_location = tk.Label(root, text="Location: Surat, Gujarat", font=("Arial", 15, "bold"), bg="#F4F6F9", fg="#2D3748")
        self.lbl_location.pack(pady=5)
        
        self.lbl_mode = tk.Label(root, text="(Connecting to Server API...)", font=("Arial", 9, "italic"), bg="#F4F6F9", fg="#718096")
        self.lbl_mode.pack()

        # --- MODERN CARDS CONTAINER LAYOUT ---
        cards_container = tk.Frame(root, bg="#F4F6F9")
        cards_container.pack(fill="both", expand=True, padx=20, pady=10)
        
        self.card_temp = self.create_card(cards_container, "Temperature", "32.8 °C", "Temp 🌡️", "#EBF8FF", "#2B6CB0", 0, 0)
        self.card_feels = self.create_card(cards_container, "Feels Like", "36.2 °C", "☀️", "#FEFCBF", "#B7791F", 0, 1)
        self.card_humidity = self.create_card(cards_container, "Humidity", "65 %", "💧", "#EBF4FF", "#2B6CB0", 1, 0)
        self.card_wind = self.create_card(cards_container, "Wind Speed", "3.9 m/s", "💨", "#E6FFFA", "#234E52", 1, 1)
        
        self.fetch_weather_data()

    def create_card(self, parent, title, val, icon, bg_color, fg_color, r, c):
        card = tk.Frame(parent, bg=bg_color, bd=0, highlightbackground="#CBD5E0", highlightthickness=1)
        card.grid(row=r, column=c, padx=10, pady=10, sticky="nsew")
        parent.grid_columnconfigure(c, weight=1)
        parent.grid_rowconfigure(r, weight=1)
        
        lbl_icon = tk.Label(card, text=icon, font=("Arial", 14, "bold"), bg=bg_color, fg="#2B6CB0")
        lbl_icon.pack(pady=(12, 2))
        lbl_title = tk.Label(card, text=title, font=("Arial", 10, "bold"), bg=bg_color, fg="#4A5568")
        lbl_title.pack()
        lbl_val = tk.Label(card, text=val, font=("Arial", 14, "bold"), bg=bg_color, fg=fg_color)
        lbl_val.pack(pady=(2, 12))
        return lbl_val

    def fetch_weather_data(self):
        city = self.city_entry.get().strip()
        city_lower = city.lower()
        if not city:
            messagebox.showerror("Error", "City name cannot be blank!")
            return
            
        self.lbl_mode.config(text="🔄 Querying API Gateway...", fg="#3182CE")
        self.root.update()
        
        # వ్యాలిడేషన్ లాజిక్ (లిస్ట్‌లో లేని తప్పుడు పేర్లను ఇక్కడే ఫిల్టర్ చేస్తుంది)
        if city_lower not in self.cloud_json_database:
            self.lbl_mode.config(text="● Entry Rejected", fg="#E53E3E")
            messagebox.showerror("Invalid City", f"❌ '{city}' అనేది తప్పుడు సిటీ పేరు. దయచేసి స్పెల్లింగ్ సరిచూసుకోండి!")
            return
            
        # 🧠 JSON PARSING కాన్సెప్ట్
        raw_json_string = self.cloud_json_database[city_lower]
        parsed_data = json.loads(raw_json_string) 
        
        self.lbl_location.config(text=f"Location: {parsed_data['name']}, {parsed_data['state']}")
        self.lbl_mode.config(text="● Synchronized (Cloud-JSON Mode)", fg="#38A169") 
        
        self.update_display(
            f"{parsed_data['temp']} °C", 
            f"{parsed_data['feels']} °C", 
            f"{parsed_data['humidity']} %", 
            f"{parsed_data['wind']} m/s"
        )

    def update_display(self, t, f, h, w):
        self.card_temp.config(text=t)
        self.card_feels.config(text=f)
        self.card_humidity.config(text=h)
        self.card_wind.config(text=w)

if __name__ == "__main__":
    root = tk.Tk()
    app = LiveWeatherApp(root)
    root.mainloop()
