from kivy.app import App
from kivy.uix.button import Button

class FirstApp(App):
    def build(self):
        return Button(text='Hello Android!', font_size='30sp')

FirstApp().run()
 
