class Speaker:
    def __init__(self,enabled=True,rate=180):
        self.enabled,self.rate,self.engine=enabled,rate,None
        if enabled:
            try:
                import pyttsx3
                self.engine=pyttsx3.init(); self.engine.setProperty("rate",rate)
            except Exception: self.engine=None
    def say(self,text):
        if self.engine: self.engine.say(text); self.engine.runAndWait()
