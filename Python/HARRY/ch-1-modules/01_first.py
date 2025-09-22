import pyttsx3
engine = pyttsx3.init()


engine.say("I will speak this text" \
"and this is the second line of text. " \
"Now I will speak the third line of text.")
engine.runAndWait()
