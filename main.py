import webbrowser
import subprocess
import time
import os
from gtts import gTTS
import random
import speech_recognition as sr
import sys
import responses
from datetime import datetime

class voice_assistant():
    recognizer = sr.Recognizer()

    def record_audio(self):
        with sr.Microphone() as source:
            print("Listening...")
            self.recognizer.adjust_for_ambient_noise(source, duration=0.1)
            try:
                audio = self.recognizer.listen(source, timeout=4, phrase_time_limit=4)
                return audio
            except sr.WaitTimeoutError:
                print("No speech detected, please try again.")
                return None

    def recognize_speech(self, audio):
        try:
            print("Recognizing...")
            text = self.recognizer.recognize_google(audio, language="en-US").lower()
            print(f"Recognized: {text}")
            return text
        except sr.UnknownValueError:
            print("Could not understand audio")
            return ""
        except sr.RequestError as e:
            print(f"Speech service error: {e}")
            return ""

    def speak(self, audios):
        tts = gTTS(text=audios, lang="en", slow=False)
        filename = "voice.mp3"
        tts.save(filename)

        import playsound
        playsound.playsound(filename)
        os.remove(filename)

def search_words_in_text(word_list, words):
    return any(word in words for word in word_list)

def greetings_check(command):
    if "hey alexa" in command or "hi alexa" in command:
        alexa.speak(random.choice(responses.responses_salute))
        return True
    return False

def find_best_match_in_file(file_path, command):
    command_words = set(command.lower().split())
    best_match = None
    best_match_score = 0

    with open(file_path, "r") as f:
        for line in f:
            line_words = set(line.strip().lower().split())
            common_words = command_words.intersection(line_words)
            score = len(common_words)
            if score > best_match_score:
                best_match_score = score
                best_match = line.strip()

    return best_match, best_match_score

def respond_to_command(command):
    global theinfo
    global alexa

    if search_words_in_text(["my name", "who am i"], command):
        alexa.speak(random.choice(responses.name_responses))
    elif search_words_in_text(["what time", "time"], command):
        current_time = time.strftime("%I:%M %p")
        alexa.speak(f"The current time is {current_time}")
    elif search_words_in_text(["birthday"], command):
        alexa.speak(random.choice(responses.birthday_responses))
    elif search_words_in_text(["study", "department"], command):
        alexa.speak(random.choice(responses.specialization_responses))
    elif search_words_in_text(["old", "age"], command):
        alexa.speak(random.choice(responses.age_responses))
    elif search_words_in_text([" university", "college"], command):
        alexa.speak('Your university is Cairo University Faculty of Engineering')

    # Webs
    elif search_words_in_text(["open google"], command):
        webbrowser.open("https://www.google.com")
        alexa.speak("Opening Google")
    elif search_words_in_text(["open youtube"], command):
        webbrowser.open("https://www.youtube.com")
        alexa.speak("Opening YouTube")
    elif search_words_in_text(["open facebook"], command):
        webbrowser.open("https://www.facebook.com")
        alexa.speak("Opening Facebook")
    elif search_words_in_text(["open instagram"], command):
        webbrowser.open("https://www.instagram.com")
        alexa.speak("Opening Instagram")
    elif search_words_in_text(["open twitter"], command):
        webbrowser.open("https://www.twitter.com")
        alexa.speak("Opening Twitter")
    elif search_words_in_text(["open gmail"], command):
        webbrowser.open("https://mail.google.com")
        alexa.speak("Opening Gmail")
    elif search_words_in_text(["open linkedin"], command):
        webbrowser.open("https://www.linkedin.com")
        alexa.speak("Opening LinkedIn")
    elif search_words_in_text(["website"], command):
        newcommand = command.replace("website", "").strip()
        webbrowser.open(f"https://{newcommand}.com")
        alexa.speak(f"Opening {newcommand} website")

    # Applications
    elif search_words_in_text(["open discord", "discord", "disc"], command):
        discord_path = r"C:\Users\fouad\AppData\Local\Discord\app-1.0.9201\Discord.exe"
        try:
            subprocess.Popen([discord_path])
            alexa.speak("Opening Discord")
        except Exception as e:
            print(f"Error opening Discord: {e}")
    elif search_words_in_text(["open excel", "excel"], command):
        excel_path = r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE"
        try:
            subprocess.Popen([excel_path])
            alexa.speak("Opening Excel")
        except Exception as e:
            print(f"Error opening Excel: {e}")
    elif search_words_in_text(["open word", "word"], command):
        word_path = r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE"
        try:
            subprocess.Popen([word_path])
            alexa.speak("Opening Word")
        except Exception as e:
            print(f"Error opening Word: {e}")

    # New Info to me
    elif search_words_in_text(["my information", " my database"], command):
        theinfo = open(r"C:\Users\fouad\.vscode\Alexa Project\myinformation.txt", "a+")
        theinfo.seek(0)
        alexa.speak('What information do you want to add?')
        audio = alexa.record_audio()
        new_info = alexa.recognize_speech(audio)
        if new_info:
            theinfo.write(f"{new_info}\n")
            alexa.speak(f'Got it, I know now that you {" ".join(new_info.split()[1:])}')
        else:
            alexa.speak('I did not catch that, please try again.')
        theinfo.close()

    # Check user info file for matches
    elif True:
        user_info_path = r"C:\Users\fouad\.vscode\Alexa Project\myinformation.txt"
        best_match, score = find_best_match_in_file(user_info_path, command)
        if best_match and score > 0:
            alexa.speak(f"You {' '.join(best_match.split()[1:])}")
            return

        # New Info to Alexa
        if search_words_in_text(["your information",'your', " your database"], command):
            theinfo = open(r"C:\Users\fouad\.vscode\Alexa Project\alexainformation.txt", "a+")
            theinfo.seek(0)
            alexa.speak('What information do you want to add?')
            audio = alexa.record_audio()
            new_info = alexa.recognize_speech(audio)
            if new_info:
                for word in new_info.split():
                    if "my" in word.lower():
                        new_info = new_info.replace("my", "your")
                theinfo.write(f"{new_info}\n")
                alexa.speak(f'Got it, I know now that I\'m "{" ".join(new_info.split()[2:])}".')
            else:
                alexa.speak('I did not catch that, please try again.')
            theinfo.close()
            return

        # Check Alexa info file for matches
        alexa_info_path = r"C:\Users\fouad\.vscode\Alexa Project\alexainformation.txt"
        best_match, score = find_best_match_in_file(alexa_info_path, command)
                 
        if best_match and score > 0:
           alexa.speak(f"I'm {' '.join(best_match.split()[2:])}.")

        else:
            alexa.speak("I couldn't find any relevant information.")

MAX_IDLE_TIME = 10
last_interaction = time.time()

alexa = voice_assistant()

while True:
    # Wake word loop
    while True:
        audio_greetings = alexa.record_audio()
        voice_data_greetings = alexa.recognize_speech(audio_greetings)

        if voice_data_greetings and ("hey alexa" in voice_data_greetings or "hi alexa" in voice_data_greetings):
            greetings_check(voice_data_greetings)
            last_interaction = time.time()
            break
        else:
            print("Waiting for wake word...")

    # Command mode
    while True:
        audio = alexa.record_audio()
        voice_data = alexa.recognize_speech(audio)

        if voice_data and voice_data.strip():
            respond_to_command(voice_data)
            last_interaction = time.time()
        else:
            if time.time() - last_interaction > MAX_IDLE_TIME:
                print(f"No interaction for {MAX_IDLE_TIME} seconds. Going back to wake word mode.")
                break
            else:
                print("No voice data detected, continuing to listen...")
