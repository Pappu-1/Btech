import speech_recognition as sr
import win32com.client
import os
import webbrowser
import openai
import random

apikey = ""
chatStr = ""
def chat(query):
    global chatStr
    print(chatStr)
    openai.api_key = apikey
    chatStr += f"Harry: {query}\n Jarvis: "
    response = openai.Completion.create(
        model="text-davinci-003",
        prompt=chatStr,
        temperature=0.7,
        max_tokens=256,
        top_p=1,
        frequency_penalty=0,
        presence_penalty=0
    )
    # todo: wrap this inside of a  try catch block
    say(response["choices"][0]["text"])
    chatStr += f"{response['choices'][0]['text']}\n"
    return response["choices"][0]["text"]

    # with open(f"Openai/prompt- {random.randint(1,2345678234)}","w") as f:
    with open(f"Openai/{''.join(prompt.split('intelligence')[1:]).strip()}.txt", "w") as f:
        f.write(text)

def ai(prompt):
    openai.api_key = apikey
    text = f"OpenAI response for Prompt: {prompt} \n *******************\n\n"

    response = openai.Completion.create(
        model="text-davinci-003",
        prompt="write an email to my boss for resignation?",
        temperature=0.7,
        max_tokens=256,
        top_p=1,
        frequency_penalty=0,
        presence_penalty=0
    )
    # todo: wrap this inside of a  try catch block
    # print(response["choices"][0]["text"])
    text += response["choices"][0]["text"]
    if not os.path.exists("Openai"):
        os.mkdir("Openai")

    # with open(f"Openai/prompt- {random.randint(1,2345678234)}","w") as f:
    with open(f"Openai/{''.join(prompt.split('intelligence')[1:]).strip()}.txt", "w") as f:
        f.write(text)

def say(text):
    # os.system(f"say {text}")
    speaker = win32com.client.Dispatch("SAPI.Spvoice")
    speaker.Speak(text)

def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.pause_threshold = 0.6
        audio = r.listen(source)
        try:
            print("Recognising...")
            query = r.recognize_google(audio, language="en-in")
            print(f"User said: {query}")
            return query
        except Exception as e:
            return "Some Error Occurred. Sorry From Jarvis"

if __name__ == '__main__':
    print('Pycharm')
    say("Hello I am Desktop virtual assistance AI")
    while True:
        print("Listening...")
        query = takeCommand()
        # sites = ["youtube",]
        if "Open Youtube".lower() in query.lower():
            say("Opening Youtube sir...")
            webbrowser.open("https://youtube.com")
        # todo: Add a features to play a specific song
        elif "Open music".lower() in query.lower():
            musicPath ="https://youtu.be/X7WXHhokylc?si=Nb9d43cSpRMz6sEO"
            os.system(f"open {musicPath}")

        elif "using artificial intelligence".lower() in query.lower():
            ai(prompt=query)

        elif"Jarvis Quit".lower() in query.lower():
            exit()

        elif "reset chat".lower() in query.lower():
            chatStr = ""

        else:
            print("Chatting...")
            chat(query)
        # say(text)