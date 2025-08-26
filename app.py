import tkinter as tk
import tkinter.ttk as ttk
import ttkbootstrap as ttp
import sys
import os 
import pyaudio 
import numpy as np
import threading
import statistics


class SpeechApp(tk.Frame):
    def __init__(self, master=None):
        super().__init__(master)
        self.master = master
        master.title("Speech Improvement")
        master.geometry("600x600")
        self.master.configure(bg = "white")
        master.resizable(True, True)
        self.create_widgets()
        self.is_recording = False
        self.stream = None
        icon = tk.PhotoImage(file=self.resource_path("window_icon.png"))
        master.iconphoto(True,icon)
        master.iconbitmap(self.resource_path('favicon.ico'))

        
        self.p = None
    
    def resource_path(self,relative_path):
        try:
            base_path = sys._MEIPASS
        except Exception:
            base_path = os.path.abspath(".")
        return os.path.join(base_path, relative_path)
 
        
    def start_recording(self):
        if not self.is_recording:
            self.is_recording = True
            self.record_button.config(state='disabled')
            self.stop_button.config(state='normal')
            thread = threading.Thread(target=self.record)
            thread.daemon = True
            thread.start()
    
    def stop_recording(self):
        self.is_recording = False
        self.record_button.config(state='normal')
        self.stop_button.config(state='disabled')
        self.master.configure(bg = "grey")
        
        if self.stream:
            self.stream.stop_stream()
            self.stream.close()
        if self.p:
            self.p.terminate()

    def record(self):

        p = pyaudio.PyAudio()
        stream = p.open(format=pyaudio.paInt16,
                channels=1,
                rate=44100,
                input=True,
                frames_per_buffer=1024)
        print("Listening...")
        
        vol_list = []

        while self.is_recording:  
            data = stream.read(1024)
            audio_data = np.frombuffer(data, dtype=np.int16)
            volume = np.sqrt(np.mean(audio_data.astype(np.float32)**2))
            print(volume)   
            vol_list.append(volume)
            
            if volume < 100:
                self.master.configure(bg = "dark red")
            elif volume > 100 and volume < 300:
                self.master.configure(bg = "gold")
            elif volume > 300 and volume < 600:
                self.master.configure(bg = "dark orange")
            elif volume > 600 and volume < 1000:
                self.master.configure(bg = "dark green")
            else:
                self.master.configure(bg = "black")
        self.master.configure(bg="grey")
        average_volume =statistics.mean(vol_list)
        print(average_volume)
        self.rateVolume(average_volume)
        
    def rateVolume(self,volume):
        text = ""
        if volume < 100:
            text = "Your volume is only at " + str(volume) + " try to speak louder."
        elif volume > 100 and volume < 300:
            text = "Your volume is at " + str(volume) + " better, but try to speak louder."
        elif volume > 300 and volume < 600:
            text = "Your volume is at " + str(volume) + " you're getting better."
        elif volume > 600 and volume < 1000:
            text = "Your volume is at " + str(volume) + " this is great."
        else:
            text = "Your volume is at " + str(volume) + " this is pretty loud, good for larger rooms."
        self.label = ttk.Label(self, text = text)
        self.label.pack()
        
        
    def create_widgets(self):
        self.label = ttk.Label(self, text="Step about 2-3 feet away from you computer!", bootstyle = "inverse-info",font= ("Times New Roman",20))
        self.record_button = ttk.Button(self, text = "Let's Hear It!", bootstyle = "success", command =self.start_recording)
        self.label.pack(pady=20)
        exit_button = ttk.Button(self.master, text="Exit", command=self.master.destroy  )
        exit_button.pack()
        self.record_button.pack(pady = 0)
        self.stop_button = ttk.Button(self,text = "Stop", bootstyle = "danger", command = self.stop_recording)
        self.stop_button.pack(pady = 30)
        self.pack()
    
    
            
if __name__ == "__main__":
    app = SpeechApp(master=tk.Tk())
    app.mainloop()