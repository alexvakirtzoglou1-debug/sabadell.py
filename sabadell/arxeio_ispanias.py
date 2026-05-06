import random 
import time
import os
from tkinter import *
import webbrowser

button = ""

def clicka():
        global button
        button = "a"
        win1.destroy()

def clickb():
        global button
        button = "b"
        win1.destroy()


win1 = Tk()
win1.title("Program Selection")
win1.geometry("400x250")
win1.configure(bg="#2c3e50")

title = Label(
        win1,
        text="Choose a Program",
        font=("Arial", 18, "bold"),
        fg="white",
        bg="#2c3e50"
)
title.pack(pady=20)

a_button = Button(
        win1,
        text="Addiction Game",
        font=("Arial", 14),
        width=20,
        bg="#3498db",
        fg="white",
        command=clicka
)
a_button.pack(pady=10)

b_button = Button(
        win1,
        text="Coding Test",
        font=("Arial", 14),
        width=20,
        bg="#2ecc71",
        fg="white",
        command=clickb
)
b_button.pack(pady=10)

win1.mainloop()





def clear():
        if os.name == 'nt':
                os.system('cls')
        else:
                os.system('clear')
description = ""###########na to svisw
l2 = ["1","2"]
l3=["1","2","3"]
l4=["1","2","3","4"]
l5=["1","2","3","4","5"]
l6=["1","2","3","4","5","6"]
onomata = []
answers =  ["yes","YES","Y","y"]
        #with open("addictions.txt", 'w', encoding='utf-8' , errors="replace" ) as file1:
                #file1.write("---START---\n")
prost_onomata = []
allnames = []
lista_kwdikwn1=["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
lista_kwdikwn2=["1","2","3","4","5","6","7","8","9"]
stathnames=[]
stathcodes=[]


def apodosh_kwdikou (codes):
        lista_kwdikwn1=["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
        lista_kwdikwn2=["1","2","3","4","5","6","7","8","9"]
        code = ""
        for k in range(3): #ejapsifios kwdikos
                code += random.choice(lista_kwdikwn1)
                code += random.choice(lista_kwdikwn2)
        codes.append(code)
        return code

kwdikoi=[]
def submit():
        global plithos
        plithos = int(entryplithos.get())
        window.destroy()


######################

if button == "a":
        plithos=0
        window = Tk()
        window.title("Game Setup")
        window.geometry("500x350")
        window.configure(bg="#2c3e50")


        plithoslabel = Label(
        window,
        text="How many students are participating?",
        bg="#2ecc71", 
        fg="white", 
        font=("Arial", 16, "bold"),
        padx=20,
        pady=10
        )
        plithoslabel.pack(pady=(40, 20)) 


        entryplithos = Entry(
        window,
        bg="#ecf0f1", 
        fg="#2c3e50",
        font=("Arial", 22, "bold"),
        justify="center",
        relief="flat"   
        )
        entryplithos.pack(pady=10, ipady=5) 


        submitbutton = Button(
        window,
        text="SUBMIT",
        command=submit,
        bg="#3498db", 
        fg="white",
        font=("Arial", 14, "bold"),
        width=15,
        relief="raised",
        cursor="hand2"
        )
        submitbutton.pack(pady=30)

        window.mainloop()

        ###plithos=int(input("How many students are participating? ")) ################# thema me thn apodosh kwdikwn de dinei tuxaious
        diathesimoi_paiktes = plithos
        for students in range (plithos):
                



                kwdikos = apodosh_kwdikou (kwdikoi)
                time.sleep(2)
                print ("Your code is: ",kwdikos)
                print ("You better NOT forget your code!!!")
                time.sleep(0.5)
                name = input(f" What is the name of the student  {students}: ")
                stathnames.append(name)
                stathcodes.append(kwdikos)
                onomata.append(name)
                allnames.append(name)
                genos = input("What is your gender: 1.Male --- 2.Female: ")
                while genos not in l2:
                        genos = input("What is your gender: 1.Male --- 2.Female: ")
                if genos == "1":
                        gender = "Male"
                        ant = "he"
                        d_ant = "his"
                        d_nigg = "him"
                else:
                        gender = "Female"
                        ant = "she"
                        d_ant = "her"
                        d_nigg="her"
                

                addict=0

                social_addict=0
                video_addict=0
                game_addict=0
                music_addict=0
                katastash=""
        #1
                time.sleep(0.5)
                print ("1") ######################################################
                screentime = float(input("How many hours are you spending on your phone / pc daily: "))
                while screentime < 0 or screentime > 24:
                        screentime = float(input("How many hours are you spending on your phone / pc: "))
                if screentime <=3:
                        hours_spending = ("normal")
                elif screentime <=5:
                        hours_spending = ("medium")
                        addict+=5
                else:
                        hours_spending= ("high")
                        addict+=8
                time.sleep(0.5)


        #2
                print ("2")
                print ("How do you spend your time at your phone / pc: ")
                category = input("Choose what applies you: 1 = Social Media --- 2 = Games --- 3 = Video / Streaming --- 4 = Music --- 5 = Other ")


                while category not in l5:
                        category = input("Type a number 1-5 : ")
                category= int(category)
                if category ==1:
                        kyria_asxolia = "Social Media"
                        social_addict+=1
                elif category ==2:
                        kyria_asxolia = "Games"
                        game_addict+=1
                elif category ==3:
                        kyria_asxolia = "Video/Streaming"
                        video_addict+=1
                elif category ==4:
                        kyria_asxolia = "Music"
                        music_addict+=1
                elif category==5:
                        kyria_asxolia = input("What is your interest: ")
                time.sleep(0.5)


                
        #3      
                print ("3")
                print ("When do you mostly use your phone / pc: ")
                u_time = input("Choose what applies you: 1 = Morning --- 2 = Afternoon --- 3 = Evening --- 4 = Night: ")
                while u_time not in l4:
                        u_time = input("Type a number 1-4: ")
                u_time=int(u_time)
                if u_time ==1:
                        wra = "morning"
                elif u_time ==2:
                        wra = "afternoon"
                elif u_time ==3:
                        wra = "evening"
                elif u_time ==4:
                        wra = "night"

                time.sleep(0.5)


        #4      
                print ("4")
                print ("What is the first thing you do when you open your phone / pc: ")
                first_thing=input("Choose what applies you: 1 = Instagram / TikTok --- 2 = Messages --- 3 = YouTube --- 4 = Games --- 5 = Music --- 6 = Something else: ")
                while first_thing not in l6:
                        first_thing = input("Type a number 1-6: ")
                first_thing = int(first_thing)
                if first_thing ==1:
                        prwto_pragma= "Instagram/Tiktok"
                        social_addict+=1
                elif first_thing ==2:
                        prwto_pragma = "messages"
                        social_addict+=1
                elif first_thing ==3:
                        prwto_pragma = "youtube"
                        video_addict+=1
                elif first_thing ==4:
                        prwto_pragma = "games"
                        game_addict+=1
                elif first_thing ==5:
                        prwto_pragma = "music"
                        music_addict+=1
                elif first_thing==6:
                        prwto_pragma = input("What is the first thing you do when you open your phone / pc: ")
                time.sleep(0.5)
        #5      
                print ("5")
                print ("Do you ever use your phone at school;")
                sch_adict=input("Choose what applies you: 1 = never --- 2 = rarely --- 3 = often --- 4 = always: ")
                while sch_adict not in l4:
                        sch_adict = input("Type a number 1-4: ")
                sch_adict = int(sch_adict)
                if sch_adict ==1:
                        sch_phone= "never"
                        addict-=3
                elif sch_adict ==2:
                        sch_phone = "rarely"
                        addict+=3
                elif sch_adict ==3:
                        sch_phone = "often"
                        addict+=6
                elif sch_adict ==4:
                        sch_phone = "always"
                        addict+=9
                time.sleep(0.5)
        #6
                print ("6")
                print("How would you feel if they took your phone or your computer away for one day: ")
                ferma=input("Choose what applies to you: 1 = not bad at all --- 2 = a little upset --- 3 = terrible --- 4 = panic --- 5 = depression: ")
                while ferma not in l5:
                        ferma = input("Type a number 1-5: ")
                ferma = int(ferma)
                if ferma ==1:
                        no_dev= "not bad at all"
                        addict-=3
                elif ferma ==2:
                        no_dev = "a little upset"
                        addict+=1
                elif ferma ==3:
                        no_dev = "terrible"
                        addict+=4
                elif ferma ==4:
                        no_dev = "panic"
                        addict+=6
                elif ferma ==5:
                        no_dev = "depression"
                        addict+=8       
                time.sleep(0.5)
        #7
                print ("7")
                print("How often do you pick up your phone without a specific reason?")
                habit=input("Choose what applies to you: 1 = almost never --- 2 = sometimes --- 3 = often --- 4 = very often: ")
                while habit not in l4:
                        habit = input("Type a number 1-4: ")
                habit = int(habit)
                if habit ==1:
                        b_habbit= "almost never"
                        addict-=5
                elif habit ==2:
                        b_habbit = "sometimes"
                        addict+=1
                elif habit ==3:
                        b_habbit = "often"
                        addict+=3
                elif habit ==4:
                        b_habbit = "very often"
                        addict+=6
                time.sleep(0.5)

        #8
                print ("8")
                print("What do you usually do when you're waiting (e.g., at a bus stop or in a line)?")
                wait=input("Choose what applies to you: 1 = I look at my phone --- 2 = I listen to music --- 3 = I look around me --- 4 = I talk to others: ")
                while wait not in l4:
                        wait = input("Type a number 1-4: ")
                wait = int(wait)
                if wait ==1:
                        out_wait= "I look at my phone"
                        addict+=3
                        social_addict+=1
                elif wait ==2:
                        out_wait = "I listen to music"
                        music_addict+=1
                elif wait ==3:
                        out_wait = "I look around me"
                        addict-=3
                elif wait ==4:
                        out_wait = "I talk to others"
                        addict-=4
                time.sleep(0.5)

        #9
                print ("9")
                print("How easily can you put your phone / pc down when you need to do something else?")
                leave_phone=input("Choose what applies to you: 1 = very easily --- 2 = with a little difficulty --- 3 = with difficulty --- 4 = very difficult: ")
                while leave_phone not in l4:
                        leave_phone = input("Type a number 1-4: ")
                leave_phone = int (leave_phone)
                if leave_phone ==1:
                        l_phone= "very easily"
                        addict-=3
                elif leave_phone ==2:
                        l_phone = "with a little difficulty"

                elif leave_phone ==3:
                        l_phone = "with difficulty"
                        addict+=3
                elif leave_phone ==4:
                        l_phone = "very difficult"
                        addict+=6
                time.sleep(0.5)

        #10
                print("10")
                print("When do you realize that you've been on your phone for too long?")
                lots_time=input("Choose what applies to you: 1 = I check the time --- 2 = when my eyes get tired --- 3 = when someone tells me --- 4 = when the battery runs out --- 5 = when the phone starts smoking: ")
                while lots_time not in l5:
                        lots_time = input("Enter a number 1-5: ")
                lots_time = int (lots_time)
                if lots_time ==1:
                        l_time= "I check the time"
                        addict-=2
                elif lots_time==2:
                        l_time = "when my eyes get tired"
                        addict+=2
                elif lots_time ==3:
                        l_time = "when someone tells me"
                        addict+=4
                elif lots_time ==4:
                        l_time = "when the battery runs out"
                        addict+=6
                elif lots_time == 5:
                        l_time = "when the phone starts smoking"
                        addict+=8
                time.sleep(0.5)
        #11     
                print ("11")
                app_delete = input("If you had to delete one app for a week, which one would it be and why?: ")
                reason_delete = input("Why did you choose this app?: ")
                while len(app_delete) == 0 or len(reason_delete) == 0:
                        app_delete = input("App name: ")
                        reason_delete = input("Why did you choose this app? ")
                time.sleep(0.5)


        #12
                print ("12")
                print("What do you think you couldn’t handle?")
                c_without = input("Choose what applies to you: 1 = one day without a phone/computer --- 2 = one day without internet --- 3 = one day without music --- 4 = one day without going out: ")
                while c_without not in l4:
                        c_without = input("Enter a number 1-4: ")
                c_without = int(c_without)
                if c_without == 1:
                        cant_without = "one day without a phone/computer"
                        addict += 4
                elif c_without == 2:
                        cant_without = "one day without internet"
                        addict += 2
                elif c_without == 3:
                        cant_without = "one day without music"
                        music_addict+=3
                elif c_without == 4:
                        cant_without = "one day without going out"
                        addict -= 2
                time.sleep(0.5)

        #apo dw kai katw
        #13
                print ("13")
                print("Which phrase describes you the most?")
                phrase = input ("Choose the one that fits you: 1 = 'I control it' --- 2 = 'Sometimes it controls me' --- 3 = 'I lose track of time' --- 4 = 'I can't live without it' --- 5 = 'I can quit whenever I want': ")

                while phrase not in l5:
                        phrase = input("Enter a number 1-5: ")
                phrase = int(phrase)
                if phrase == 1:
                        exp_phrase = "'I control it'"
                        addict -= 3
                elif phrase == 2:
                        exp_phrase = "'Sometimes it controls me'"
                        addict += 1
                elif phrase == 3:
                        exp_phrase = "'I lose track of time'"
                        addict += 3
                elif phrase == 4:
                        exp_phrase = "'I can't live without it'"
                        addict += 5
                elif phrase == 5:
                        exp_phrase = "'I can quit whenever I want'"
                        addict += 8
                time.sleep(0.5)

        #14
                print ("14")
                print("Which of the following has been most affected by your use of your mobile phone / computer?")
                
                affection = input("Choose the one that applies to you: 1 = sleep --- 2 = studying/school --- 3 = concentration --- 4 = nothing: ")

                while affection not in l4:
                        affection = input("Enter a number 1-4: ")

                affection = int(affection)

                if affection == 1:
                        l_affection = "sleep"
                        addict += 2
                elif affection == 2:
                        l_affection = "studying/school"
                        addict += 4
                elif affection == 3:
                        l_affection = "concentration"
                        addict += 3
                elif affection == 4:
                        l_affection = "nothing (you're lying)"
                        print("I know you're lying but I can't prove it...")
                        addict -= 1
                time.sleep(0.5)


        #15
                print ("15")
                print("When do you most often pick up your phone/computer?")
                often_use = input("Choose the one that applies to you: 1 = When I'm bored --- 2 = When I want to see what others are doing --- 3 = When I want to 'play a game' --- 4 = When I'm stressed --- 5 = When I want to listen to music: ")
                while often_use not in l5:
                        often_use = input("Enter a number 1-5: ")

                often_use = int(often_use)

                if often_use == 1:
                        o_usage = "When I'm bored"
                        addict += 2
                        video_addict += 1
                elif often_use == 2:
                        o_usage = "When I want to see what others are doing"
                        addict += 3
                        social_addict += 1
                elif often_use == 3:
                        o_usage = "When I want to 'play a game'"
                        addict += 2
                        video_addict += 1
                elif often_use == 4:
                        o_usage = "When I'm stressed"
                        addict += 3
                        video_addict += 1
                        social_addict += 1
                elif often_use == 5:
                        o_usage = "When I want to listen to music"
                        music_addict += 1
                time.sleep(0.5)


        #16
                print ("16")
                print("What is it that keeps you in front of the screen?")
                

                keeps_on_screen = input("Choose the one that applies to you: 1 = New posts / stories --- 2 = The 'next video' --- 3 = The next level / match --- 4 = Notifications --- 5 = The next song: ")

                while keeps_on_screen not in l5:
                        keeps_on_screen = input("Enter a number 1-5: ")

                keeps_on_screen = int(keeps_on_screen)

                if keeps_on_screen == 1:
                        keep_s = "New posts / stories"
                        addict += 2
                        social_addict += 1
                elif keeps_on_screen == 2:
                        keep_s = "The 'next video'"
                        addict += 1
                        social_addict += 1
                        video_addict += 1
                elif keeps_on_screen == 3:
                        keep_s = "The next level / match"
                        addict += 2
                        game_addict += 1
                elif keeps_on_screen == 4:
                        keep_s = "Notifications"
                        addict += 3
                        social_addict += 1
                elif keeps_on_screen == 5:
                        keep_s = "The next song"
                        addict += 1
                        music_addict += 1
                time.sleep(0.5)

                #17
                print ("17")
                relationship = input("If you had to describe your relationship with your phone in ONE word, what would it be?: ")
                while len(relationship) == 0 or " " in relationship:
                        relationship = input("If you had to describe your relationship with your phone in ONE word, what would it be?: ")
                time.sleep(0.5)

        #18
                print ("18")
                change = input("If social media didn’t exist tomorrow, what do you think would change the most in your day?: ")
                while len(change)==0:
                        change = input("If social media didn’t exist tomorrow, what do you think would change the most in your day?: ")
                time.sleep(0.5)

        #19
                print ("19")
                favourite=input ("What is your favourite app/game/site: ")
                while len(favourite)==0:
                        favourite=input ("What is your favourite app/game/site: ")
                time.sleep(0.5)
        #20
                print ("20)")
                stuck = input("What makes you get more hooked on your phone/computer?: ")
                while len(stuck)==0:
                        stuck = input("What makes you get more hooked on your phone/computer?: ")
                time.sleep(0.5)

        #21
                print ("21")
                special_thing = input("Say something that describes you / something you do very often.: ")
                while len(special_thing)==0:
                        special_thing = input("Say something that describes you / something you do very often.: ")
                time.sleep(0.5)

        #22
                print ("22")
                bad_habbit= input("What is a bad habbit you have and you want to change? ")
                while len(bad_habbit)==0:
                        bad_habbit= input("What is a bad habbit you have and you want to change? ")
                time.sleep(0.5)
        #23     
                print ("23")
                paratsoukli = input("What is your nickname? ")
                while len (paratsoukli) == 0:
                        paratsoukli = input("What is your nickname? ")
                time.sleep(0.5)
                



                addictions=[social_addict,game_addict,video_addict,music_addict,]
                naddictions=["social_addict","game_addict","video_addict","music_addict"]
                status = ""
                n=len(addictions)
                for i in range (n):
                        for j in range (1,n):
                                if addictions[j]>addictions[j-1]:
                                        addictions[j-1],addictions[j]=addictions[j],addictions[j-1]
                                        naddictions[j-1],naddictions[j]=naddictions[j],naddictions[j-1]
                ethismos= naddictions[0]
                score = addictions [0]
                second_addiction = naddictions[1]
                score_secaddict = addictions[1]
                if addict <10:
                        katastash = "not addicted"
                elif addict <20:
                        katastash = "almost addicted"
                elif addict <30:
                        katastash = "addicted"
                else:
                        katastash = "addicted pro max"

                if addictions[0] > 1.5*(addictions[1]):
                        if naddictions[0] == "social_addict":
                                ethismos = naddictions[0]
                                if katastash== "not addicted":
                                        status=("Silent Observer")
                                        description= ("You are a digital ghost. You watch everyone else’s lives from the shadows, rarely posting but always lurking. You use social media like a newspaper—you’re informed, but not involved.")
                                        tip=("Stop being a spectator. For every 10 minutes you spend lurking, spend 10 minutes doing something worth telling a story about in real life.")
                                elif katastash == "almost addicted":
                                        status=("Validation Seeker")
                                        description=("Your self-worth is starting to be measured in red notification dots. You don't just eat a meal; you curate it for the Gram. If nobody saw it, did it even happen?")
                                        tip=("Try the Secret Joy challenge. Do something awesome today—a great workout or a beautiful walk—and don't post it. Keep the memory for yourself.")
                                elif katastash=="addicted":
                                        status=("Scroll Dependent")
                                        description=("Your thumb has its own muscle memory. You open apps without even thinking about it, scrolling through content you don't even like just to fill the silence in your head.")
                                        tip=("Move your social apps to the very last page of your phone inside a folder named Waste of Time. Breaking the habit starts with breaking the convenience.")
                                elif katastash=="addicted pro max":
                                        status = ("Algorithm Prisoner")
                                        description=("You’ve lost your free will. The AI knows you better than your mother does, feeding you exactly what you want to see so you never leave. You are the product being sold.")
                                        tip=("Go Grayscale. Turn your phone’s display to black and white in the settings. Apps are designed like slot machines to hook your brain with colors—strip the color, strip the power.")

                        elif naddictions[0] == "game_addict":
                                ethismos = naddictions[0]
                                if katastash== "not addicted":
                                        status=("Casual Player")
                                        description=("Gaming is just a tool for relaxation. You can hit Save and Quit the moment a friend calls or dinner is ready. The real world is still your main quest.")
                                        tip=("Keep using games as a reward. Only play after your real-life dailies (homework, chores, gym) are 100% complete.")
                                elif katastash == "almost addicted":
                                        status=("Escape Gamer")
                                        description=("When life gets stressful, you dive into a digital world. You’re starting to prefer your Character Level over your real-life progress because it’s easier to win there.")
                                        tip=("Identify one real-life problem you are hiding from. Spend 30 minutes addressing it before you allow yourself to log in. Face the boss in reality first.")
                                elif katastash=="addicted":
                                        status=("Reality Dodger")
                                        description=("You’ve built a digital fortress. You’d rather grind for 5 hours for a virtual sword than spend 1 hour studying or talking to your family. Reality feels like a boring side-quest.")
                                        tip=("Set a hard Shutdown timer on your router or PC. When the clock hits zero, the game ends. No just one more round.")
                                elif katastash=="addicted pro max":
                                        status = ("Digital Warrior (Offline Lost)")
                                        description=("You’re an elite legend in the server, but a ghost in the real world. You’ve mastered complex mechanics but haven't touched grass in days. Your body is just a vessel for your avatar.")
                                        tip=("It's time for a Hard Reset. Go offline for an entire weekend. No PC, no console. Your Stamina and Social stats in real life need a massive, urgent buff.")

                        elif naddictions[0] == "video_addict":
                                ethismos = naddictions[0]
                                if katastash== "not addicted":
                                        status=("Selective Watcher")
                                        description=("You watch with purpose. You have a show you like, you watch it, and you turn it off. You control the remote; the remote doesn't control you.")
                                        tip=("Avoid Shorts or Reels. These are designed to break your focus. Stick to long-form content that you actually planned to watch.")
                                elif katastash == "almost addicted":
                                        status=("Auto-Play Victim")
                                        description=("You are at the mercy of the Next Video countdown. You start with a 5-minute tutorial and end up 2 hours deep into Restoring a 1920s Toaster.")
                                        tip=("Force yourself to manually click every single video. That 2-second pause is enough for your brain to realize it's time to stop.")
                                elif katastash=="addicted":
                                        status=("Time Drifter")
                                        description=("Hours disappear into the screen like a black hole. You lose track of time so completely that you forget to eat, shower, or sleep. You’re just a pair of eyes staring at a glow.")
                                        tip=("Set a physical alarm clock on the other side of the room. When it rings, you have to stand up to turn it off. Once you're standing, keep walking away from the screen.")
                                elif katastash=="addicted pro max":
                                        status = ("Binge Trapped")
                                        description=("You don't watch shows; you consume them whole. You’ll stay up until 4 AM to finish a season, even if you have school or work at 8 AM. Your life is just a series of Next Episodes.")
                                        tip=("Limit yourself to two episodes per day. If you can't stop, you must delete the streaming app from your phone and only watch on a TV where it’s less convenient.")

                        elif naddictions[0] == "music_addict":
                                ethismos = naddictions[0]
                                if katastash== "not addicted":
                                        status=("Mood Listener")
                                        description=("Music is your companion, not your master. It enhances your workout or your commute, but you’re perfectly fine in silence too.")
                                        tip=("Try a Sound Walk. Go for a walk without headphones and try to identify 5 different sounds in your environment. Keep your ears sharp.")
                                elif katastash == "almost addicted":
                                        status=("Emotional Loop")
                                        description=("You use music to stay in a specific mood—usually a sad or angry one. You’re trapped in a playlist that keeps you from moving on from your feelings.")
                                        tip=("Shuffle a genre you hate or have never heard. Break the emotional loop by forcing your brain to process a different rhythm.")
                                elif katastash=="addicted":
                                        status=("Sound Dependent")
                                        description=("You can't do anything in silence. Studying, walking, or even falling asleep requires a constant stream of audio. You've forgotten what your own thoughts sound like.")
                                        tip=("Practice Pure Focus. Do one task—like cleaning your room or eating—in total silence. Let your thoughts be the only noise.")
                                elif katastash=="addicted pro max":
                                        status = ("Noise Escape Artist")
                                        description=("Headphones are your armor. You wear them to drown out the world and your own anxiety. You’re terrified of silence because that’s when the real world catches up to you.")
                                        tip=("Start with 10 minutes of silence every morning. No music, no podcasts. Just you and the air. Realize that silence isn't an enemy; it’s where clarity lives.")
                else:
                        if naddictions[0] == "social_addict" or naddictions[1]== "social_addict":
                                if naddictions[0] == "game_addict" or naddictions[1]== "game_addict":
                                        if ethismos == "social_addict":
                                                if katastash == "addicted pro max":
                                                        status = "The God-Tier Clout Raider"
                                                        description=("You don't play for fun; you play for the clip. Your identity is entirely fused with your digital stats and your followers' reactions. If you aren't trending in your circle, you feel invisible.")
                                                        tip=("Try Ghost Mode for 48 hours. Play a single-player game with no internet connection. Remember what it's like to enjoy a game without needing anyone to Like it.")
                                                elif katastash == "addicted":
                                                        status = "The Full-Time Stream-Sniper"
                                                        description=("You are obsessed with the meta. You spend more time watching others play and talking about it on social media than actually playing yourself. You’re a spectator in your own life.")
                                                        tip=("Limit your Meta-Consumption. For every 1 hour you spend watching streams or scrolling gaming news, you must spend 1 hour doing a physical activity.")
                                                elif katastash == "almost addicted":
                                                        status = "The Aspiring Influencer-Gamer"
                                                        description=("You’re starting to see your hobbies as content. You worry about your setup and your brand more than your actual happiness. The digital mask is starting to feel heavy.")
                                                        tip=("Practice Analog Branding. Spend time improving a real-life skill (like cooking or fitness) that you don't share online. Build a self that doesn't need a screen to exist.")
                                                elif katastash == "not addicted":
                                                        status = "The Casual Social Player"
                                                        description=("You use games as a modern-day coffee shop. You’re here for the vibes and the friends. If the chat is dead, you usually turn the game off.")
                                                        tip=("Keep that balance! Just make sure that once a month, you meet those same online friends in person or over a video call to keep the human connection real.")

                                        elif ethismos == "game_addict": 
                                                if katastash == "addicted pro max":
                                                        status = "The Final Boss of Discord"
                                                        description=("You are the cornerstone of the server. You lead raids, manage drama, and your chair has a permanent indent. You haven't seen natural sunlight in a long time, and outside feels like a low-res map.")
                                                        tip=("Sunlight Patch. Go outside for 30 minutes every morning before touching a keyboard. Your brain needs the Vitamin D to process all that data you're handling.")
                                                elif katastash == "addicted":
                                                        status = "The Elite Lobby Legend"
                                                        description=("Your social life exists entirely in voice chats. You are highly skilled, but your Social stat in the real world is under-leveled. You feel more comfortable talking to a headset than a human face.")
                                                        tip=("De-Digitalize your voice. Try joining a local club or hobby group where you have to speak to people without a microphone. It’s the ultimate Hard Mode social quest.")
                                                elif katastash == "almost addicted":
                                                        status = "The Noisy Newbie"
                                                        description=("You’re falling down the rabbit hole. You’re starting to spend your lunch money on skins and your study time on Discord. The digital world is starting to look a lot more fun than school or work.")
                                                        tip=("Set a Gold Limit. Put a strict cap on how much money and time you spend on digital items. Once you hit the limit, you’re locked out for the week.")
                                                elif katastash == "not addicted":
                                                        status = "The Weekend Warrior"
                                                        description=("You play hard on your time off, but you know when to quit. You’re the healthy balance that everyone else is jealous of. You have the skills, but you also have a life.")
                                                        tip=("Guard your sleep. Don't let a late-night session with friends bleed into your Monday morning. Use a Blue Light Filter to make sure your brain can actually shut down when the game ends.")
                                                

                                elif naddictions[0] == "video_addict" or naddictions[1]== "video_addict":
                                        if ethismos == "social_addict": 
                                                if katastash == "addicted pro max":
                                                        status = "The Infinite Doomscroller"
                                                        description=("You’ve turned your brain into a colander—content flows through you but nothing sticks. You scroll past thousands of videos a day, looking for a dopamine hit that never lasts longer than 15 seconds.")
                                                        tip=("Use Screen Time widgets on your home screen. Seeing that you’ve spent 4 hours on vertical videos today is the cold shower your brain needs to wake up.")
                                                elif katastash == "addicted":
                                                        status = "The Viral Trend-Setter"
                                                        description=("You don't watch videos for entertainment; you watch them for research. You’re obsessed with what’s trending so you can be the first to post about it or recreate it.")
                                                        tip=("For every trend you follow, spend a day doing something completely unique. Stop being a mirror and start being the original.")
                                                elif katastash == "almost addicted":
                                                        status = "The Reel Enthusiast"
                                                        description=("You just check one notification and find yourself 45 minutes deep into a rabbit hole of cat videos and life hacks. You’re on the edge of the abyss.")
                                                        tip=("Delete the apps from your phone and only access them via a computer. The lack of a swipe gesture makes it much harder to lose track of time.")
                                                elif katastash == "not addicted":
                                                        status = "The Occasional Scroller"
                                                        description=("You use video platforms as a digital waiting room. You scroll when the bus is late or the coffee is brewing, then you put it away without a second thought.")
                                                        tip=("Keep your notifications off. Only enter the feed on your own terms, not when the app pings you.")

                                        elif ethismos == "video_addict": 
                                                if katastash == "addicted pro max":
                                                        status = "The Binge-Watching Reactionist"
                                                        description=("You consume entire seasons in one sitting just so you can argue about them on Reddit or Discord. Your life is a series of spoilers and fan theories.")
                                                        tip=("Try the One-Episode Rule. Watch one episode, then do a physical chore before you’re allowed to watch the next. Break the auto-play trance.")
                                                elif katastash == "addicted":
                                                        status = "The High-Speed Content Consumer"
                                                        description=("You watch everything at 2x speed. You’re in a rush to finish content so you can move on to the next thing. You’re consuming, but you’re not actually enjoying.")
                                                        tip=("Watch something at 1x speed. Force yourself to sit through the silence and the slow scenes. Learn to appreciate the slow burn of reality.")
                                                elif katastash == "almost addicted":
                                                        status = "The Spoiler Spreader"
                                                        description=("You have a fear of missing out (FOMO) on the latest shows. You rush to watch things the moment they drop so you can be the one in the know in your social circle.")
                                                        tip=("Wait 48 hours before watching a new release. Prove to yourself that the world won't end if you aren't the first person to see a fictional character's fate.")
                                                elif katastash == "not addicted":
                                                        status = "The Movie Night Tourist"
                                                        description=("You enjoy a good story, but you’d rather watch it with friends than alone. For you, the video is just an excuse to hang out.")
                                                        tip=("Host a Silent Movie Night—no phones allowed. Focus purely on the art and the company.")

                                elif naddictions[0] == "music_addict" or naddictions[1]== "music_addict":
                                        if ethismos == "social_addict":
                                                if katastash == "addicted pro max":
                                                        status = "The TikTok Sound Curator"
                                                        description=("You don't listen to songs; you listen to sounds. You’re always looking for the perfect 10-second clip to pair with your next post. Music has become a background tool for your digital ego.")
                                                        tip=("Listen to a full album from start to finish. No skipping, no pausing to record a clip. Reconnect with music as an art form, not a soundtrack for a post.")
                                                elif katastash == "addicted":
                                                        status = "The Aesthetic Trend-Hunter"
                                                        description=("Your music taste is dictated by what looks cool on your profile. You follow genres not because you like the sound, but because you like the aesthetic they represent.")
                                                        tip=("Guilty Pleasure Day. Listen to music that is objectively uncool but that you actually enjoy. Stop curating your taste for an audience that isn't really listening.")
                                                elif katastash == "almost addicted":
                                                        status = "The Vibe Seeker"
                                                        description=("You use music to curate your mood for social interactions. You need the right song playing before you can even send a text or post a photo.")
                                                        tip=("Try a Silent Commute. Walk or drive without any audio. Let the vibe come from the world around you instead of a digital playlist.")
                                                elif katastash == "not addicted":
                                                        status = "The Background Listener"
                                                        description=("Music is just white noise to you. It's there, but it doesn't define you. You’re more interested in the conversation than the playlist.")
                                                        tip=("Occasionally turn off the background noise and see how your focus changes. You might find you're more productive in total silence.")

                                        elif ethismos == "music_addict": 
                                                if katastash == "addicted pro max":
                                                        status = "The Main Character Energy"
                                                        description=("You live your life like you’re in a music video. Every walk to the store is a dramatic montage. You use music to disconnect from reality and stay in a fantasy version of yourself.")
                                                        tip=("Take your headphones off in public. You aren't the star of a movie; you're a member of a community. Try to notice three things about the people around you.")
                                                elif katastash == "addicted":
                                                        status = "The Lyric Quote Poster"
                                                        description=("You can't express your feelings in your own words, so you use someone else's lyrics. Every Instagram caption or status update is a cryptic line from a song.")
                                                        tip=("Write a journal entry using zero song lyrics. Describe how you feel in your own, plain words. Reclaim your own voice.")
                                                elif katastash == "almost addicted":
                                                        status = "The Melodic Soul"
                                                        description=("You’re deeply connected to music, but it’s starting to interfere with your social life. You’d rather keep your headphones on than talk to the person sitting next to you.")
                                                        tip=("The One-Earbud Rule. When in social settings, keep one ear open to the world. It’s a physical reminder to stay present.")
                                                elif katastash == "not addicted":
                                                        status = "The Radio Shuffler"
                                                        description=("You’re easy to please. You hit shuffle and let it ride. Music is a pleasant addition to your life, but it doesn't rule it.")
                                                        tip=("Once a week, pick a specific artist and learn their history. Move from passive listening to active appreciation.") #μεχρι εδω

                        elif naddictions[0] == "game_addict" or naddictions[1]== "game_addict":
                                if naddictions[0] == "video_addict" or naddictions[1]== "video_addict":
                                        if ethismos == "game_addict": 
                                                if katastash == "addicted pro max":
                                                        status = "The God-Mode Lore Detective"
                                                        description=("You don’t just play the game; you live in its history. If you aren't playing, you’re watching 3-hour video essays on the hidden lore of a single character. Reality feels thin compared to the deep, complex history of your favorite virtual world.")
                                                        tip=("Stop being an observer of fictional history and start making your own. Pick up a physical history book or visit a local museum. Real-world lore is often weirder and more rewarding than a programmed script.")
                                                elif katastash == "addicted":
                                                        status = "The Hardcore Trophy Hunter"
                                                        description=("You are a completionist to a fault. You spend hours watching 100% Walkthrough videos to make sure you don't miss a single pixel. Gaming has become a second job, and your fun is now a checklist.")
                                                        tip=("Try a Blind Playthrough. Play a new game without looking at a single guide or video. Rediscover the joy of making mistakes and discovering things on your own without a digital roadmap.")
                                                elif katastash == "almost addicted":
                                                        status = "The Tutorial Follower"
                                                        description=("You’ve lost your sense of digital direction. You find it hard to enjoy a game without a video guide running on your second monitor. You’re starting to value the correct way to play over your own instinct.")
                                                        tip=("Limit yourself to one guide per week. Force yourself to solve puzzles and find secrets using only your brain for at least 30 minutes before searching for the answer online.")
                                                elif katastash == "not addicted":
                                                        status = "The Part-Time Hero"
                                                        description=("You enjoy a good story and a good guide, but you know when to put the controller down. You use videos to help you get unstuck, but you’d rather spend your time actually playing.")
                                                        tip=("Keep the balance. Try to finish your next game without watching the ending explained video immediately after. Let the story sit with you for a day.")

                                        elif ethismos == "video_addict": 
                                                if katastash == "addicted pro max":
                                                        status = "The Pro Backseat Driver"
                                                        description=("You rarely play, but you have an opinion on every move a pro player makes. You spend your life in Twitch chats telling people how they should have played that, while your own console gathers dust.")
                                                        tip=("Log off the stream and actually play the game for 30 minutes. Realize how much harder it is when you’re the one holding the controller. It’s time to move from the bleachers to the field.")
                                                elif katastash == "addicted":
                                                        status = "The Twitch Prime Junkie"
                                                        description=("Live streams are your background noise for life. You feel lonely if you don't have a streamer's voice in your ear while you play your own games. Your social life is essentially a parasocial relationship with a screen.")
                                                        tip=("Set a No-Stream Zone. Eat your meals or play your games in total silence for 2 days. Re-learn how to be alone with your own thoughts without the constant chatter of a broadcast.")
                                                elif katastash == "almost addicted":
                                                        status = "The Cutscene Watcher"
                                                        description=("You skip the gameplay just to get to the movies. You’re more interested in the Cinematic Experience than the mechanics. You often find yourself watching Game Movies on YouTube rather than playing the game you bought.")
                                                        tip=("Go to a real cinema or watch a high-quality movie without your phone in your hand. Practice focusing on one screen at a time without the urge to skip to the next action scene.")
                                                elif katastash == "not addicted":
                                                        status = "The Cinematic Tourist"
                                                        description=("You love a good trailer and a flashy cutscene. You use videos to get hyped for a game, but you still enjoy the act of playing once the game is in your hands.")
                                                        tip=("Avoid YouTube Shorts and TikTok gaming clips for a week. They are designed to give you the highlights without the effort, which ruins your attention span for the actual game.")

                        elif naddictions[0] == "music_addict" or naddictions[1]== "music_addict":
                                if ethismos == "game_addict":
                                        if ethismos == "game_addict": 
                                                if katastash == "addicted pro max":
                                                        status = "The Legendary Rhythm Warrior"
                                                        description=("To you, music and gaming are the same thing. You spend your life chasing Perfect combos and high scores in rhythm games. If a game doesn't have a banger soundtrack, you won't even install it.")
                                                        tip=("The hand-eye coordination you’ve built in games is a superpower. Apply it to a guitar, a piano, or a drum kit. Create the music instead of just hitting buttons to it.")
                                                elif katastash == "addicted":
                                                        status = "The Soundtrack Grinder"
                                                        description=("You play games just to hear the loops. You’ll sit in a specific area for an hour just because the music is fire. You’ve stopped caring about the quest and started caring about the playlist.")
                                                        tip=("Play a high-stakes game with zero sound. No music, no SFX. It will feel uncomfortable, but it will force you to focus on the visual mechanics and the reality of the game itself.")
                                                elif katastash == "almost addicted":
                                                        status = "The Beat Battler"
                                                        description=("You need a specific vibe to play well. You spend 20 minutes picking the right Spotify playlist before you even start a match. Without the music, your skill drops significantly.")
                                                        tip=("Try Silent Gaming for your next session. Trust your own internal rhythm. You’ll find that without the music, you notice more details about the game world that you were ignoring before.")
                                                elif katastash == "not addicted":
                                                        status = "The Silent Player"
                                                        description=("Music is a nice bonus, but it doesn't distract you. You’re there for the gameplay, and if the sound is off, you’re still a threat.")
                                                        tip=("Try listening to a podcast or an audiobook while you play a low-stress game. It’s a great way to learn something new while you relax.") #mexri edw

                                        elif ethismos == "music_addict":                              #combo gia game kai music
                                                if katastash == "addicted pro max":
                                                        status = "The Lofi Farming God"
                                                        description=("You’ve spent hundreds of hours in cozy games or endless grinders, always with a lofi or chill-hop playlist running. You aren't playing for the challenge; you're playing to numb your brain and escape reality in a loop of beats and repetitive tasks.")
                                                        tip=("Try Active Creation. Instead of farming virtual crops to music, try a real-world repetitive hobby like gardening, sketching, or even folding laundry in total silence. Relearn how to accomplish things without a digital buffer.")
                                                elif katastash == "addicted":
                                                        status = "The Chill-Zone Gamer"
                                                        description=("You can’t launch a game without your custom Spotify playlist. The game’s original sound is muted because you’ve replaced its world with your own vibe. You're more addicted to the atmosphere than the gameplay itself.")
                                                        tip=("Play a game with only the original game audio for a full hour. Listen to the footsteps, the wind, and the intended sound design. It forces your brain to engage with the environment rather than just zoning out.")
                                                elif katastash == "almost addicted":
                                                        status = "The Background Farmer"
                                                        description=("You treat gaming like a fidget spinner. You play low-stakes games while listening to music or podcasts to keep your secondary focus busy. You’re starting to find it impossible to just sit still.")
                                                        tip=("Practice Single-Tasking. Sit for 15 minutes and just listen to an album—no phone, no game, no distractions. Train your brain to enjoy one stimulus at a time.")
                                                elif katastash == "not addicted":
                                                        status = "The Casual Head-Banger"
                                                        description=("You like some tunes while you play, but you can easily turn them off if the game gets intense. You use music to enhance the fun, not to hide from your thoughts.")
                                                        tip=("Keep it balanced! Try anAnalog Session once a week—play a physical board game or card game with friends and put on some background vinyl or radio.")

                        elif naddictions[0] == "video_addict" or naddictions[1]== "video_addict":
                                if naddictions[0] == "music_addict" or naddictions[1]== "music_addict":
                                        if ethismos == "video_addict": 
                                                if katastash == "addicted pro max":
                                                        status = "The Cinema Junkie Extreme"
                                                        description=("Your life is a 24/7 film festival. You jump from movies to video essays to documentaries without a break. You’ve seen so many fictional lives that you’ve forgotten how to live your own.")
                                                        tip=("The No-Screen Sunday rule. For one day, no movies, no YouTube, no streaming. Read a physical book or go people-watching at a park. Observe real humans, not edited characters.")
                                                elif katastash == "addicted":
                                                        status = "The Music Video Critic"
                                                        description=("ou are obsessed with visuals and rhythm. You spend hours watching music videos or edits of your favorite shows. You’re addicted to the high of perfectly synced audio and video.")
                                                        tip=("Listen to a Radio Play or an Audiobook. It forces your brain to generate its own visuals instead of relying on a screen to feed them to you. It strengthens your imagination.")
                                                elif katastash == "almost addicted":
                                                        status = "The Aesthetic Collector"
                                                        description=("You love vibey videos—travel vlogs, aesthetic room tours, or day in the life clips. You’re starting to compare your messy reality to these perfectly edited, music-backed fantasies.")
                                                        tip=("Take a Raw Photo of your room or your day. No filters, no music, no editing. Accept the beauty in the unfiltered reality of your life.")
                                                elif katastash == "not addicted":
                                                        status = "The Trailer Watcher"
                                                        description=("You watch clips to stay informed, but you don't get sucked in. You’re a tourist in the digital world—you visit, look around, and leave when you’re done.")
                                                        tip=("Try to find a local Open Mic or small concert. The raw, live sound is a great way to stay grounded in the real world's vibe.")

                                        elif ethismos == "music_addict": 
                                                if katastash == "addicted pro max":
                                                        status = "The Ultimate Concert Streamer"
                                                        description=("You don't just listen to music; you need to see the live energy. You spend your nights watching full festival sets or live recordings. You’re chasing the feeling of being in a crowd while you're actually alone in your room.")
                                                        tip=("Even a small street performer counts. The physical vibration of real instruments and the presence of other people is the only true detox for stream-addiction.")
                                                elif katastash == "addicted":
                                                        status = "The Documentary Hunter"
                                                        description=("You are addicted to the behind the scenes. You watch every interview and music documentary, obsessing over the lives of artists to avoid dealing with your own daily tasks.")
                                                        tip=("Instead of watching a documentary about a creator, create something yourself. Spend 30 minutes writing, humming, or recording something. Be the artist, not the fan.")
                                                elif katastash == "almost addicted":
                                                        status = "The Visual Album Fan"
                                                        description=("You can’t just listen to a song anymore; you need the visualizer or the lyrics on screen to pay attention. Your eyes have to be fed for your ears to work.")
                                                        tip=("Close your eyes. Lie down and listen to three songs in total darkness. Re-train your ears to lead your brain without help from your eyes.")
                                                elif katastash == "not addicted":
                                                        status = "The Passive Observer"
                                                        description=("You occasionally watch a music video or a clip, but it’s a rare treat. You’d much rather just have the radio on or the TV as background noise while you do something else.")
                                                        tip=("Try a Sound-Only week. Limit your music consumption to devices without screens (like a dedicated MP3 player or a radio) to see how much more focused you become.")


                data_to_save = (
                        
                        f"01. Student code: {kwdikos}\n" #3kwdikos pou dwthike apo to susthma
                        f"02. And finally this was the student you were looking for : {name}\n" #1 onoma
                        f"03. This is {d_ant} nickname: {paratsoukli}\n" #2 paratsoukli
                        f"04. Student number: {students}\n" #4 arithmos seiras pou dhlwthike ara otan tha psaxnei tha koitaei se poia grammh einai o kwdikos tou onomatos kai ustera apo ekei tha upologizei se poia grammh vrisketai o aithmos pou dhlvnei th seira sth opoia dhlwthike o mathiths
                        f"05. Student's Screentime: {screentime} hours\n" #5 screentime
                        f"06. Hours spending: {hours_spending}\n" #6 poses wres jodevei
                        f"07. Student's Main activity: {kyria_asxolia}\n" #7kuria asxolia
                        f"08. Time of day: {wra}\n" #8 pote xzrhsimopoiei perissotero kinhto
                        f"09. First thing: {prwto_pragma} \n"#9 ti kanei otan pianei to kinhto sta xeria tou
                        f"10. How much this student uses {d_ant} phone at school: {sch_phone}\n" #10 poso xrhsimopoiei to kinhto sto sxoleio
                        f"11. How would this student feel without a phone for a day: {no_dev}\n" #11
                        f"12. Open without reason: {b_habbit}\n"#12
                        f"13. While waiting: {out_wait}\n"#13
                        f"14. Leave phone: {l_phone}\n"#14
                        f"15. Understand time: {l_time} \n"#15
                        f"16. This student stated that {ant} would like to delete this app: {app_delete}\n"#16
                        f"17. The reason to delete this app is: {reason_delete}\n"#17
                        f"18. This student can't live without: {cant_without} for a day\n"#18
                        f"19. phrase that express you: {exp_phrase}\n"#19
                        f"20. phone usage in life affection: {l_affection}\n"#20
                        f"21. Time when this student often uses {d_ant} phone {o_usage}\n"#21
                        f"22. What keeps this student on screen: {keep_s}\n"#22
                        f"23. {d_ant} relationship with phone with ONE word: {relationship}\n"#23
                        f"24. How would {d_ant} day change if there weren't social media: {change}\n"#24
                        f"25. Student's favourite app/site/game: {favourite}\n"#25
                        f"26. Why {ant} gets stuck on his/her phone: {stuck}\n"#26
                        f"27. A special thing about this person: {special_thing}\n"#27
                        f"28. A bad habbit {ant} wants to change: {bad_habbit}\n"#28
                        f"29. Student's Addiction score: {addict}\n"#29
                        f"30. addiction state: {katastash}\n"#30
                        f"31. Student's main addiction: {ethismos}\n"#31
                        f"32. This status was given to {d_nigg}: {status}\n"#32
                        f"33. your description: {description}\n"#33
                        f"34. tip for change: {tip}\n" #34
                        f"---NEXT RECORD---\n" #35
                )
                with open("addictions.txt", 'a', encoding='utf-8' , errors="replace" ) as file2:
                        file2.write(data_to_save)


                print ("Your status is", status)
                print (description)
                ready = input("Press Enter to continue: " )
                #while ready not in answers:
                        #for sec in range(15,-1):  
                                #print(f"{sec} second(s) remaining...")
                                #time.sleep(1)
                print ("Profile saved") 
                clear()


        #sthn arch tha emfanizei mono to hours spending kai to screentime tha xrishmopoihthei sth sugkrish sto leaderboard
        #na humithw na kanw th metatrwph apo str se int THA MOU XRHSIMEUESEI STO LEADERBOARD GIA TH SUGKRISH TOU ADDICTION    EPISHS ISWS NA VALW STO LEADERBOARD KAI POIO EJEIDIKEUMENO SE KATHGORIES ETJISMWN!!!!!!




        exoun_mantepsei=[] #osoi exoun idh mantepsei apothikeuontai edw
        exoun_vrethei = [] #osoi exoun vrethei apothikeuontai edw
        found = False #den exei vrethei o anazhtoumenos


        Aagnostos =""
        if len(kwdikoi)>2:
                while len(prost_onomata) != plithos:
                        mantepsias = random.choice (kwdikoi)
                        while mantepsias in exoun_mantepsei:
                                mantepsias = random.choice (kwdikoi)  
                        prost_onomata.append(Aagnostos)
                        exoun_mantepsei.append(mantepsias)
                        print ("The student guessing is: ",mantepsias)
                        agnostos = random.choice(kwdikoi)
                        while agnostos == mantepsias or agnostos in exoun_vrethei:   
                                agnostos = random.choice(kwdikoi)
                        
                        for i in range(len(kwdikoi)):
                                if kwdikoi[i] == agnostos: 
                                        Aagnostos = stathnames[i]
                                        if Aagnostos in onomata:
                                                onomata.remove(Aagnostos)
                        start = 0
                        end = 0
                        #apo dw
                        current_student_records = []
                        allines=[]
                        with open("addictions.txt", 'r', encoding='utf-8' , errors="replace" ) as file3:
                                allines = file3.readlines()
                        for grammh in range(len(allines)):
                                if str(agnostos) in allines[grammh]:
                                        start = grammh
                                        end = grammh + 35
                                        if end > len(allines):
                                                end = len(allines)
                                        
                                        current_student_records = allines[start:end]
                                        firstq = current_student_records [4] 
                                        thirdq = current_student_records [6] 
                                        sixthq = current_student_records [9] 
                                        seventhq = current_student_records [10] 
                                        twelvethq = current_student_records [15] + current_student_records [16] 
                                        fourtithq = current_student_records [17] 
                                        sixteenthq = current_student_records [20] 
                                        seventeenthq = current_student_records [21] 
                                        eighteenthq = current_student_records [22] 
                                        nineteenthq = current_student_records [23] 
                                        twentythq = current_student_records [24]
                                        twentyfirstq = current_student_records [25] 
                                        twentysecondthq = current_student_records [26] 
                                        twentythirdthq = current_student_records [27] 
                                        twentyforthq = current_student_records [28] 
                                        twentysixthq = current_student_records [30] 
                                        twentyseventhq = current_student_records [31] 
                                        thirtythq = current_student_records [2]
                                        thirtyfirstq = current_student_records [1] 
                                
                                        print ("The person you are looking for has the code",agnostos)
                                        print ("list of the people you are looking for",allnames)
                                
                                
                        
                        




        ########SE ALLO UPOLOGISTH MPOREI NA MHN VALEI TO START OPOTE THA PREPEI NA SVISW TO SXOLIO GIA NA EINAI H KATHE ERWTHSH STH SEIRA THS

                        easy = [twentyforthq,thirdq,twentysixthq,twentyseventhq,sixteenthq] #emfanizontai 3-3
                        medium = [sixthq,seventhq,fourtithq,twelvethq,seventeenthq,nineteenthq , twentyfirstq] 
                        hard = [eighteenthq,twentythq, twentysecondthq,twentythirdthq, thirtythq, thirtyfirstq]
        #########ws edw einai kala-----------------------------------------------------------------------------------------
                #if found == True:### meionei tous diathesimous paiktes
                        #diathesimoi_paiktes -=1


                #tha dialegei epipedo duskolias analoga tha emfanizei perissoteres apanthseis mazi



        #=------------------------------------------------------------------
        ######o agnostos einai enas kwdikos pou exei dwthei se ena tuxaio atomo opote prepei na psajw kathe grammh tou arxeiou gia na vrw se poia kataxorish vrisketai o agnostos wste na parw tis plirofories pou xreiazomai

        #otan pernei apo to arxeio arithmous na tous kanei jana int
                        tries = 0
                        give_up = False
                        need_clues = False
                        clues_used=0
                        prok_tries = 20
                        stop = False
                        found = False
                        give = ""
                        print (firstq)
                        answers =  ["yes","YES","Y","y"]
                        while give_up==False and found == False and not stop:#found != True and tries <20 and give_up == False: #kati me ta tries paei lathos
                
                                time.sleep(0.5)
                                while not found and not stop and not give_up:#need_clues == False and 
                                        guess = str(input ("Who do you think this is: "))
                                        if tries == 10:
                                                give = input("Do you want to give up?: ")
                                                if give in answers:
                                                        give_up = True
                                                else:
                                                        give_up=False 
                                        #if guess == "0":
                                                #give_up = True
                                                
                                        if prok_tries == 0:
                                                stop = True
                                        else:
                                                tries +=1
                                                prok_tries -=1
                                                if guess.lower() == Aagnostos.lower():#in current_student_records[1].lower():
                                                        found = True
                                                else:
                                                        print ("Wrong, try again!")
                                                        
                                                        print ("you have",prok_tries,"tries remaining")
                                                        if prok_tries %2 ==0:
                                                                clues = input ("need a clue? ")
                                                                if clues in answers:
                                                                        need_clues = True
                                                        else:
                                                                continue
                                                        
                                                        #else: 
                                                        # guess = input ("Who do you think this is?")
                                                        # if guess == 0:
                                                                #     give_up = True
                                                                #else:
                                                                # tries +=1
                                                                # print ("you have",prok_tries,"tries remaining")
                                                        #  if guess.lower() == Aagnostos.lower: #in current_student_records[1].lower():
                                                                # found = True


                                        while need_clues:
                                                if len(easy) > 0:
                                                        if len(easy) >=3:
                                                                for i in range (3):
                                                                        #animation apo test.py
                                                                        print (easy[0])
                                                                        easy.pop(0)
                                                        else:
                                                                for i in range(len (easy)):
                                                                        print (easy[0])
                                                                        easy.pop(0)
                                                elif len(medium) > 0:
                                                        if len(medium) >=2:
                                                                for j in range (2):
                                                                        print (medium[0])
                                                                        medium.pop(0)
                                                        else:
                                                                for j in range (len (medium)):
                                                                        print (medium[0])
                                                                        medium.pop(0)
                                                elif len (hard) > 0:
                                                        #for k in range (1):
                                                        print (hard[0])
                                                        hard.pop(0)
                                                
                                                more_clues = input ("do you need more clues? ")
                                                if clues_used >4:
                                                        print ("Just stop already...")
                                        
                                                if more_clues in answers:
                                                        need_clues = True
                                                        clues_used+=1
                                                        if clues_used >4:
                                                                print ("Just stop already...")
                                                else:
                                                        need_clues = False
                #checking for answer ... (Isws na ta valw na kouniountai)\
                #an de to vrei emfanizw perissotera stoixeia
                                
                                time.sleep(0.5)
                
                #false guess
                                

                        
                                                                ########################mexri edw
                #kapou na mpei ena give up button to opoio otan patithei na kanei break kai na emfanizei to analogo munhma` tha koitajw na to exw energo olh th diarkeia`
                        if found == True:
                                if tries < 5: #na prosthesw kai analoga me ta clues h na ftiajw ena sustima isostatmishs score me prospathiwn kai stoixeion pou dothikan gia na ypologizetai sto leaderboard dinontas sugkekrimenoi varos analoga me tis prospathies kai ta clues
                                        if clues_used<3:
                                                print ("Congratsulations you found the uknown person in ",tries,"Tries, you are a great friend!!") 
                                        else:
                                                print ("I guess you need some clues o find your friend... ")
                                        
                                elif tries <10:
                                        if clues_used<3:
                                                print ("You could have done it better but ", tries,"Tries is a decent score, you still know your friend tho.")
                                        else:
                                                print ("Hmm not that sure if you really are that good..")
                                elif tries <15:
                                        if clues_used <3:
                                                print (tries , "tries huh, you probably are not that close with this person it is okay.")
                                        else:
                                                print ("Even using clues isn't enough for you..")
                                elif give_up == True :
                                        print ("You didn't even try did you?")
                                else:
                                        print ("do you really know this person?")
                                time.sleep(5)
                                print ("---NEXT---")
                                exoun_vrethei.append (Aagnostos)##de jerw pws tha sumperiferthei
                                time.sleep(0.5)
                        else:
                                print ("Better luck next time!")
                                time.sleep(5)
                                print ("---NEXT---")
                                exoun_vrethei.append (Aagnostos)#(current_student_records[1])
                        clear()
        else:
                print ("Not enough players to start")
        print ("--THE END--")
        #na metraei pososto se osous ta parathsan
        #meta apo ta 3 tries na rwtaei -any clues? an apanthsei me oxi tote emfanizei 3 mazi meta apo kapoies prospatheies pali tha rwtaei to idio kai tha emfanisei to ligotero profanes apo to hard

                        #ean to onoma pou tha dwsei vrisketai sth grammh tou onomatos h opoia exw idh apotikeumenh tote dwdike to onoma na valw omws lower h upper kai allous elegxous gia na vevaiwthw oti dwthike swsta to onoma
        #NA KATATAJW TIS ERVTHSEIS SE EPIPEDA DUSKOLIAS isws na tis valw se jexoristes listes kai na tis kalw me ton deikth

        #animation apo to test.py gia na mpei anamesa sta for

        #na valw epanallhpsh sto atomo pou ta vriskei oste kathe fora na shkwnetai diaforetiko atomo na manteuei mexri na vrethoun ola ta atoma diladi na adiasei hg mia lista kai mexri na shkwthoun oloi na mantepsoun


        #NA PROSTESW TO CLUES SYSTEM STA AN TO XEI VREIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIII



        #grafika tha exei h arxh pou epilegoume programma, to plithos twn mathitwn kai to stadio ths mantepsias

elif button == "b":
                # -*- coding: utf-8 -*-
        


        def show_instructions():
                print(" APPLICATION USER INSTRUCTIONS")
                instructions = """
                This application is designed to help you test and improve your programming (Python) and web design (HTML) skills in an interactive and fun way.

                The process begins with the Welcome Window (GUI). By clicking the "Program Launch" button, the application will transition to the console (terminal), where the Main Menu will appear.

                BASIC STEPS:
                Create Student (Option 1): Enter your personal details (Name, Age, Class).

                Select Module (Option 2): Choose between Python or HTML.

                Start Exam (Option 3): The heart of the application! Before starting, you will be asked about your mood and your score goal. If you answer incorrectly, don't worry—Review Mode will immediately explain the correct answer.

                Study Time: For every mistake you make, a personalized 'Study Guide' (.txt) file is automatically created for your future review.

                EXTRA FEATURES:
                Visuals & Graphs (15 & 20): View the overall class progress through bar and pie charts.

                Educational Links (18): Direct access to top-tier resources (W3Schools, Python Tutor, etc.) for further study.

                Individual Report (17): Generate and export your personal progress report as a .txt file.

                Waiting Queue (11-12): If you are working in a group, use the FIFO queue to maintain a fair order for the examination.


                Attention: In the HTML, the tag must be written normally using the < > symbols!!!!!!!!.
                """
                print(instructions)
                print("="*60)
                input("Press ENTER to continue to the Main Menu...")

        def show_learning_resources():
        
                print("\n=== Educational Links ===")
                print("1. Python Tutorial (W3Schools)")
                print("2. HTML Tutorial (W3Schools)")
                print("3. Python Documentation ")
                print("4. Greek Programming Aid (AEPP)")
                print("5. Python Tutor")
                print("6. Codecademy")
                
                
                choice = input("Select source (or 0 to return): ")
                
                links = {
                        "1": "https://www.w3schools.com/python/",
                        "2": "https://www.w3schools.com/html/",
                        "3": "https://docs.python.org/3/", 
                        "4": "https://alkisg.mysch.gr/",
                        "5": "https://pythontutor.com/",
                        "6": "https://www.codecademy.com/catalog/language/html/",
                        "7": "https://e-books.ebooks.edu.gr/"
                }
                
                if choice in links:
                        webbrowser.open(links[choice])
                        print(">> The page opens...")
                elif choice == "0":
                        return
                else:
                        print("Invalid selection.")

        # ==============================
        # GUI Παράθυρο Καλωσορίσματος
        # ==============================
        def launch_gui():
                root = tk.Tk()
                root.title("EPAL Student Application")
                root.geometry("420x260")
                root.configure(bg="#1e1e2f")

                title = tk.Label(
                        root,
                        text="Student & Exam Management",
                        font=("Arial", 16, "bold"),
                        fg="white",
                        bg="#1e1e2f",
                        pady=20
                )
                title.pack()

                info = tk.Label(
                        root,
                        text="Press the button to start the program on the console.",
                        font=("Arial", 11),
                        fg="#dcdcdc",
                        bg="#1e1e2f"
                )
                info.pack(pady=10)

    # Εδώ είναι η διόρθωση: Προσθέσαμε το command=root.destroy
                start_button = tk.Button(
                        root,
                        text="Start Program",
                        font=("Arial", 12, "bold"),
                        bg="#4CAF50",
                        fg="white",
                        width=18,
                        height=2,
                        command=root.destroy  # <--- ΑΥΤΟ ΚΛΕΙΝΕΙ ΤΟ ΠΑΡΑΘΥΡΟ
                )
                start_button.pack(pady=20)

                root.mainloop()
                
                
       
        import tkinter as tk
        from tkinter import messagebox
        def start_now():
                messagebox.showinfo("Ready!", "The program will start in the console.")
                root.destroy()

        root = tk.Tk()
        root.title("EPAL Student Application")
        root.geometry("400x250")
        root.configure(bg="#2c3e50")

        title = tk.Label(
                root,
                text="Program Launcher",
                font=("Helvetica", 16, "bold"),
                fg="white",
                bg="#2c3e50"
        )
        title.pack(pady=30)

        btn = tk.Button(
                root,
                text="Launch Program",
                command=start_now,
                bg="#4CAF50",
                fg="white",
                font=("Helvetica", 12, "bold"),
                padx=25,
                pady=12
        )
        btn.pack(pady=20)

        root.mainloop()

        # ==============================
        # Ερωτήσεις ανά ενότητα
        # ==============================
        # Λίστα ερωτήσεων Python
        python_questions = [
                ["What does the command print('Hello World') display;", "Hello World", "The print() function displays text on the screen."],
                ["What is the comment symbol in Python;", "#", "The # symbol is used for comments."],
                ["What symbol is used to create a list;", "[]", "Square brackets [] are used for lists."],
                ["How do we declare a function;", "def", "The keyword 'def' comes from 'define'."],
                ["Which command is used for printing output;", "print()", "print() is the basic output command."],
                ["What does len([1,2,3]) return;", "3", "The len() function counts the elements."],
                ["What is the result of: 2 + 3 * 2;", "8", "Multiplication has priority over addition."],
                ["How do we create an empty dictionary;", "{}", "Curly braces {} are used for dictionaries."],
                ["How does an if statement start;", "if", "The 'if' keyword checks a condition."],
                ["How do we declare a while loop;", "while", "The 'while' loop repeats code."],
                ["What does the append() method do;", "Adds an element", "append() adds an element to the end."],
                ["Which data structure follows LIFO;", "Stack", "A Stack follows the Last-In-First-Out principle."],
                ["Which data structure follows FIFO;", "Queue", "A Queue follows the First-In-First-Out principle."],
                ["What does float('10.5') return;", "10.5", "It converts a string into a decimal number."],
                ["Which command is used to import libraries;", "import", "The import statement brings ready-made code."]
        ]

        # Λίστα ερωτήσεων HTML
        html_questions = [
                ["Which tag is used for the page title;", "<title>", "The <title> tag defines the name of the page."],
                ["Which tag is used for a paragraph;", "<p>", "The <p> stands for paragraph."],
                ["Which tag is used for a hyperlink;", "<a>", "The <a> (anchor) tag creates links."],
                ["Which tag is used for an image;", "<img>", "The <img> tag requires the 'src' attribute."],
                ["Which tag is used for a list;", "<ul>", "The <ul> tag is an unordered list."],
                ["Which tag is used for a numbered list;", "<ol>", "The <ol> tag is an ordered list."],
                ["Which tag is used for bold text;", "<b>", "The <b> tag means bold."],
                ["Which tag is used for italic text;", "<i>", "The <i> tag means italic."],
                ["Which attribute is used for a link;", "href", "The <href> attribute defines the address."],
                ["Which attribute is used for an image;", "src", "The <src> attribute defines the image source."],
                ["Which tag defines the body of the page;", "<body>", "The <body> tag contains the main content."],
                ["Which tag is used for tables;", "<table>", "It creates a table."],
                ["Which keyword is used for email links;", "mailto", "It is used inside the href attribute."],
                ["What does HTML stand for;", "HyperText Markup Language", "It is a markup language."],
                ["Which tag is used for a dropdown list;", "<select>", "It creates a selection list."]
        ]
        # ==============================
        # Lista mathitwn
        # ==============================

        students = []
        exam_queue = []   
        action_stack = [] 
        # ==============================
        # Αποθήκευση μαθητών
        # ==============================

        def save_students():
                with open("students.txt", "w") as f:
                        for s in students:
                                f.write(str(s[0]) + "\n")  
                                f.write(str(s[1]) + "\n")  
                                f.write(str(s[2]) + "\n")  
                                f.write(str(s[3]) + "\n")
                                grammi_vathmon = ""
                        for vathmos in s[4]:
                                grammi_vathmon += str(vathmos) + " "
                        f.write(grammi_vathmon + "\n")

        # ==============================
        # Φόρτωση μαθητών
        # ==============================

        def load_students():
                if not os.path.exists("students.txt"):
                        return
                with open("students.txt", "r") as f:
                        lines = f.readlines()
                        i = 0
                        while i < len(lines):
                                try:    
                                        name = lines[i].strip()
                                        age = lines[i+1].strip()
                                        grade_class = lines[i+2].strip()
                                        topic = lines[i+3].strip()
                                        grades_line = lines[i+4].strip()
                                        lista_vathmon = []
                                        vathmoi_leksis = grades_line.split()
                                        for v in vathmoi_leksis:
                                                v=v.strip()
                                                if v.isdigit(): 
                                                        lista_vathmon.append(int(v))
                                                else:
                                                        print(f"Skipping invalid grade found: {v}")
                                        students.append([name, age, grade_class, topic, lista_vathmon])
                                        i += 5
                                except IndexError:
                                        break

        # ==============================
        # Δημιουργία μαθητή
        # ==============================
        def create_student():
                print("--- Create a Student ---")
        
                name = input("Give student name: ")
                age = input("Give student  age: ")
                grade_class = input("Give class: ")
                topic = input("Give topic(Python/HTML): ") 
                
                grades = []
                
                new_student = [name, age, grade_class, topic, grades]
                
                students.append(new_student)

                print("The student", name, "successfully added!") 
                
                save_students()

        # ==============================
        # Επιλογή ενότητας
        # ==============================

        def choose_topic(student_index):
                print("--- Select Topic ---")
                print("1. Python")
                print("2. HTML")
    
                choice = input("Select a topic (1 ή 2): ")
    
                if choice == "1":
                        selected_topic = "Python"
                elif choice == "2":
                        selected_topic = "HTML"
                else:
                        print("Invalid selection, Python was automatically selected.")
                        selected_topic = "Python"

    
                if len(students[student_index]) <= 3:
                        students[student_index].append(selected_topic)
                else:
        
                        students[student_index][3] = selected_topic
        
                print(f"The student selected the topic: {students[student_index][3]}")
                save_students()

        # ==============================
        # Logging εξετάσεων 
        # ==============================
        def log_exam(student, grade, score, total_questions):
                with open("exam_log.txt", "a", encoding="utf-8") as f:
                        onoma = student[0]
        
        # ΕΛΕΓΧΟΣ: Αν η λίστα είναι μικρή, δώσε μια προεπιλεγμένη τιμή στην ενότητα
                if len(student) > 3:
                        enotita = student[3]
                else:
                        enotita = "General/Undefined"
            
                grammi = f"Student: {onoma}  Topic: {enotita}  Grade: {grade}  Correct: {score}/{total_questions}\n" 
                f.write(grammi)

        # ==============================
        # Διαγώνισμα
        # ==============================

        def save_study_guide(student_name, errors):
                filename = f"{student_name}_study_guide.txt"
                with open(filename, "a", encoding="utf-8") as f:
                        f.write(f"\n--- Date: {time.ctime()}\n")
                        for item in errors:
                                erotisi = item[0]
                                apantisi = item[1]
                                giati = item[2]
                                grammi = f"inquiry: {erotisi}\n Correct Answer: {apantisi}\n Explanation: {giati}\n"
                                f.write(grammi)
                
                
                print(f"The study brochure has been updated in the archive.: {filename}")
        def get_feedback(v):
                if v >= 18:
                        return "Excellent performance! Keep it up, you're ready for certification!"
                elif v >= 15:
                        return "Very good effort! With a little more study of your mistakes you will become excellent."
                elif v >= 10:
                        return "You've mastered the basics, but you need to practice the difficult parts to feel confident.."
                else:
                        return "A bad luck this time. Reread the section and try again, you can do it.!"
        def check_mood(student_name):
                print(f"HELLO {student_name}! Before we start the test...") 
                
                mood = input("How are you feeling today? (e.g. good, stressed, tired, ready): ").lower()
                
                if "good" in mood or "great" in mood:
                        print("Great! A good mood is 50% of success.")
                        print("With a clear mind, the answers will come by themselves!")
                        
                elif "stressed" in mood or "fear" in mood:
                        print("Don't stress! The test is just an opportunity to learn.")
                        print("Take a deep breath. You can do it!")
                        
                elif "tired" in mood or "sleepy" in mood:
                        print("Fatigue is a difficult opponent.")
                        print("Try drinking some water and focusing only on the question you see..")
                        
                elif "ready" in mood or "read" in mood:
                        print("That's what I want to hear! Your confidence will take you to 20.")
                        print("Let's show what you know!")
                        
                elif "bored" in mood or "boredom" in mood:
                        print("I understand, but think of the satisfaction when you finish it with a good grade.!")
                        print("Give your best for a while and then rest..")
                        
                else:
                        print("Whatever you're feeling, I'm here to help you get through it..")
                        print("Your mind is powerful, start with concentration!")

                time.sleep(2)

        def start_exam(student_index):
        # 1. Ανάκτηση δεδομένων μαθητή (student = ενικός)
                student = students[student_index]
                onoma = student[0]
                check_mood(onoma)
                enotita = student[3]

                if enotita == "":
                        print("Error: You must select a module first!")
                        return

        # 2. Επιλογή ερωτήσεων
                if enotita == "Python":
                        oles_oi_erwtiseis = python_questions
                else:
                        oles_oi_erwtiseis = html_questions
        
        # Επιλογή 3 τυχαίων ερωτήσεων
                erwtiseis_exetasis = random.sample(oles_oi_erwtiseis, 8)   
                score = 0
                lathi = [] 
        
                print(f"\nEXAM START: {onoma} | ENOTITA: {enotita}")
                print("=" * 40)

        # 3. Στόχος και Ερωτήσεις
                target = input("Give your personal goal (10-20): ")
                target = int(target) if target.isdigit() else 0

                start_time = time.time() 
                for i in range(len(erwtiseis_exetasis)):
                        q, a, exp = erwtiseis_exetasis[i]

                        print(f"\n[Inquiry {i + 1}]: {q}")
                        user_ans = input("Answer: ")
                        if user_ans == a:
                                print(" >> CORRECTLY! :)")
                                score += 1
                        else:
                                print(" >> MISTAKE! :(")
                                lathi.append([q, a, exp])
                
                time.sleep(0.5)

        # 4. Υπολογισμός αποτελεσμάτων
                end_time = time.time()
                exam_time = int(end_time - start_time)
                vathmos = int((score / len(erwtiseis_exetasis)) * 20)
        
                print(f"\nRESULT: {vathmos}/20")
                print(get_feedback(vathmos)) 

        # --- Έλεγχος Χρόνου ---
                if exam_time <= 30:
                        print(" Very fast completion! You are very strong in unity.")
                elif exam_time <= 60:
                        print(" Good time! Thinking and speed in balance.")
                else:
                        print(" You took your time. With a little more practice it will get faster.!")
        
        # --- Έλεγχος Στόχου ---
                if target > 0:
                        if vathmos >= target:
                                print(" Congratulations! You achieved your personal goal.!")
                        else:
                                print(" You haven't reached your goal yet. Keep trying.!")

        # --- Σύγκριση με Προηγούμενο Βαθμό (ΠΡΟΣΟΧΗ: student[4]) ---
                if len(student[4]) > 0: 
                        previous_grade = student[4][-1]
                        if vathmos > previous_grade:
                                print(f" Improvement! You moved up from {previous_grade} to {vathmos}")
                        elif vathmos < previous_grade:
                                print(f" Slight drop from {previous_grade} to {vathmos}. Don't worry!")
                        else:
                                print(f" Steady grade {vathmos}. Keep it up!")

        # 5. Προσθήκη νέου βαθμού στη λίστα του μαθητή
                student[4].append(vathmos)

        # --- Review Mode (Λάθη) ---
                if len(lathi) > 0:
                        print("\n--- REVIEW MODE (Learn from your mistakes.) ---")
                        for item in lathi:
                                print(f"Inquiry: {item[0]}")
                                print(f"Correct answer: {item[1]}")
                                print(f"Explanation: {item[2]}\n")
                        save_study_guide(onoma, lathi)
                else:
                        print(" Congratulations! Perfect score, no review needed.")

        # 6. Αποθήκευση και Log
                save_students()
                log_exam(students, vathmos, score, len(erwtiseis_exetasis))
        
        # 7. Επανάληψη
                again = input("\nDo you want the same student to retake? (yes/no): ")
                if again.lower() == "yes":
                        start_exam(student_index)

        import matplotlib.pyplot as plt

        def plot_student_progress(student_index):
                student = students[student_index]
                onoma = student[0]
                lista_vathmon = student[4] 
                
                if len(lista_vathmon) == 0:
                        print(f"Student {onoma} has no grades yet.") 
                        return

                arithmos_diagonismatos = list(range(1, len(lista_vathmon) + 1))
                
                plt.plot(arithmos_diagonismatos, lista_vathmon, marker='s', linestyle='-', color='blue')
                
                plt.title(f"Student Progress: {onoma}")
                plt.xlabel("Exam  Number")
                plt.ylabel("Grade (0-20)")
                
                
                plt.ylim(0, 21) 
                plt.grid(True)
                
                plt.show()

        # ==============================
        # Ιστορικό μαθητή 
        # ==============================

        def show_student_history(student_index):
                student = students[student_index]
                print(f"\n=== Student History: {student[0]} ===")
                print(f"Age: {student[1]} | Class: {student[2]}")
                print(f"Topic : {student[3]}")
                
                if len(student[4]) == 0:
                        print("There are no exams.")
                        return
                
                while True:
                        print("\n--- History Options ---")
                        print("1. Show all grades")
                        print("2.Show average")
                        print("3. Return to previous menu")
                        
                        choice = input("Choose: ") 
                        
                        if choice == "1":
                                print(f"\nHis/Her Ratings {student[0]}:")
                                for idx, grade in enumerate(student[4]):
                                        print(f"Exam {idx + 1}: {grade} / 20")
                        
                        elif choice == "2":
                                total = sum(student[4])
                                count = len(student[4])
                        
                                avg = total / count
                                print(f"\nAverage: {round(avg, 2)} / 20")
                        
                
                                if avg >= 18:
                                        print("Condition: Excellent")
                                elif avg >= 10:
                                        print("Condition: Adequate")
                                else:
                                        print("Status: Needs effort")
                                
                        elif choice == "3":
                                break
                        else:
                                print("Invalid selection.")
        def search_binary_student():
                if not students:
                        print("There are no students..")
                        return
                # Ταξινόμηση πριν την αναζήτηση
                students.sort(key=lambda x: x[0])
                target = input("Enter a name to search for: ")
                
                first = 0
                last = len(students) - 1
                found = False
                
                while first <= last and not found:
                        mid = (first + last) // 2
                        if students[mid][0] == target:
                                found = True
                                print(f"Found! Student: {students[mid][0]}, M.O: {sum(students[mid][4])/len(students[mid][4]) if students[mid][4] else 0:.2f}")
                        else:
                                if target < students[mid][0]:
                                        last = mid - 1
                                else:
                                        first = mid + 1
                if not found:
                        print("The student was not found..")
        # ==============================
        # Εμφάνιση όλων των μαθητών με Bubble Sort
        # ==============================

        def show_all_students():
                if len(students) == 0:
                        print("There are no students..")
                        return
                
                print("\n--- The entire list of students ---")
                print("1. Ascending by name")
                print("2. Declining on average")
                
                choice = input("Choose a display methodς: ")
                
                
                sorted_students = students[:]
                
                n = len(sorted_students)
                
                if choice == "1":
                        for i in range(n):
                                for j in range(0, n - i - 1):
                                        if sorted_students[j][0] > sorted_students[j + 1][0]:
                                                sorted_students[j], sorted_students[j + 1] = sorted_students[j + 1], sorted_students[j]
                                
                elif choice == "2":
                        for i in range(n):
                                for j in range(0, n - i - 1):
                        
                                        v_j = sorted_students[j][4]
                                        avg_j = sum(v_j) / len(v_j) if len(v_j) > 0 else 0
                                
                                        v_j1 = sorted_students[j + 1][4]
                                        avg_j1 = sum(v_j1) / len(v_j1) if len(v_j1) > 0 else 0
                                
                        
                                        if avg_j < avg_j1:
                                                sorted_students[j], sorted_students[j + 1] = sorted_students[j + 1], sorted_students[j]
                
                for s in sorted_students:
                        vathmoi = s[4]
                        avg = sum(vathmoi) / len(vathmoi) if len(vathmoi) > 0 else 0
                        

                        print(f"Student: {s[0]:<15} | Topic: {s[3]:<8} | Μ.Ο.: {round(avg, 2):<5} | Test: {len(vathmoi)}")
        def delete_student():
                for i, s in enumerate(students):
                        print(f"{i + 1}. {s[0]}")
                try:
                        idx = int(input("Select student number to delete: ")) - 1
                        if 0 <= idx < len(students):
                                removed = students.pop(idx)
                                print(f"Student {removed[0]} was deleted.")
                                save_students()
                        else:
                                print("Wrong choice.")
                except ValueError:
                        print("Give a number.")
        # ==============================
        # Στατιστικά ανά ενότητα 
        # ==============================
        def show_statistics_by_topic():
                if len(students) == 0:
                        print("There are no students for statistics..")
                        return
                        
                
                topics = {}
                
                for s in students:
                        enotita = s[3]
                        if enotita == "":
                                enotita = "Without Unit"
                        
                        if enotita not in topics:
                                topics[enotita] = []
                        
                        lista_vathmon = s[4]
                        
                        if len(lista_vathmon) > 0:
                                mo_mathiti = sum(lista_vathmon) / len(lista_vathmon)
                        else:
                                mo_mathiti = 0
                        
                        topics[enotita].append(mo_mathiti)
                
                print("\n=== Statistics by Topic ===")
                
                for enotita, lista_mo in topics.items():
                        plithos_mathiton = len(lista_mo)
                        
                        if plithos_mathiton > 0:

                                genikos_mo_enotitas = sum(lista_mo) / plithos_mathiton
                        else:
                                genikos_mo_enotitas = 0
                        
                        print(f"Topic: {enotita}")
                        print(f"  Number of students: {plithos_mathiton}")
                        print(f"  Average unit: {round(genikos_mo_enotitas, 2)}")
                        print("-" * 30)

        # ==============================
        # Στατιστικά όλων των διαγωνισμάτων
        # ==============================
        def show_overall_statistics():
                total_exams = 0
                total_score = 0
                passed = 0
                failed = 0
                max_grade = 0
                min_grade = 20  

                for s in students:
                        for grade in s[4]:
                                total_exams += 1
                                total_score += grade
                                if grade >= 10:
                                        passed += 1
                                else:
                                        failed += 1
                        
                                if grade > max_grade:
                                        max_grade = grade
                                if grade < min_grade:
                                        min_grade = grade

                if total_exams == 0:
                        print("There are no exams for statistics..")
                        return


                avg_score = total_score / total_exams

                print("\n" + "="*40)
                print(" STATISTICS OF ALL EXAMS ")
                print("="*40)
                print(f"Total number of exams: {total_exams}")
                print(f"Average grade:  {round(avg_score, 2)}")
                print(f"Successes (>=10):{passed}")
                print(f"Failures (<10): {failed}")
                print(f"Maximum grade:  {max_grade}")
                print(f"Minimum grade: {min_grade}")

        def best_average_by_topic():
                if not students:
                        print("There are no students..")
                        return

                best_students = {}
    
                for s in students:
                        onoma = s[0]
                        enotita = s[3] if s[3] != "" else "Without Unit"
                        lista_vathmon = s[4]
        
        # Only proceed if the student has grades to calculate an average
                if len(lista_vathmon) > 0:
                        mo_mathiti = sum(lista_vathmon) / len(lista_vathmon)
            
            # Check if this is the first student for this topic OR if they are better
                if enotita not in best_students or mo_mathiti > best_students[enotita][1]:
                        best_students[enotita] = [onoma, mo_mathiti]

                print("\n--- The best by section ---")
                if not best_students:
                        print("No students with grades found.")
                        return

    # Using .items() is more "Pythonic" for iterating over dictionaries
                for enotita, data in best_students.items():
                        print(f"Topic: {enotita}")
                        print(f"  Student: {data[0]}")
                        print(f"  M.O: {round(data[1], 2)}")
        def add_to_exam_queue():
                print("--- Add to Review Queue ---")
                
                for i in range(len(students)):
                        print(f"{i + 1}. {students[i][0]}")
                
                try:

                        epilogi_str = input("Select a student for the queue.: ")
                        epilogi = int(epilogi_str) - 1
                        
                        if 0 <= epilogi < len(students):
                                student = students[epilogi]
                        
                                exam_queue.append(student) 
                        
                                action_stack.append(f"He joined the queue. {student[0]}")
                        
                                print(f"Student {student[0]} joined the queue.")
                        else:
                                print("Wrong choice: The number does not correspond to a student..")
                        
                except ValueError:
                        print("Error: Please enter a valid number.")  

        def process_queue():
                if len(exam_queue) > 0:
                        mathitis = exam_queue.pop(0) 
                        
                        print(f"The student has the turn: {mathitis[0]}")
                        
                        action_stack.append(f"The was examined {mathitis[0]}")
                else:
                        print("The queue is empty!")

        def show_last_actions():
                print("\n--- Action History (LIFO) ---")
                
                if len(action_stack) == 0:
                        print("There are no actions in history..")
                        return
                for action in action_stack[::-1]:
                        print(f"-> {action}")
        def show_top_student():
                if len(students) == 0:
                        print("There are no students to find an excellent student.")
                        return

                best_student = None
                max_avg = -1

                print("\n--- Finding a Master ---")

                for s in students:
                        onoma = s[0]
                        vathmoi = s[4]
                        
                
                        if len(vathmoi) > 0:
                        
                                mo = sum(vathmoi) / len(vathmoi)
                        else:
                                mo = 0
                
                
                        if mo > max_avg:
                                max_avg = mo
                                best_student = onoma

                if best_student and max_avg > 0:
                        
                        print(f"The best is : {best_student} with m.o: {max_avg:.2f}")
                else:
                        print("There are no graded exams yet..")

        def update_student():
                print("\n--- Modifying Data ---")
                
                
                for i, s in enumerate(students):
                        print(f"{i + 1}. {s[0]}")
                
                try:
                        idx = int(input("Select the student number: ")) - 1
                        
                        if 0 <= idx < len(students):
                                print("Do you want to change it? (1. Name, 2. Age, 3. Class)")
                                choice = input("Choice: ")
                        
                                if choice == "1":
                                        students[idx][0] = input("New Name: ")
                                elif choice == "2":
                                        students[idx][1] = input("New Age: ")
                                elif choice == "3":
                                        students[idx][2] = input("New Class: ")
                                else:
                                        print("Invalid selection.")
                                        return

                                save_students()
                                print("The data was updated successfully!")
                        else:
                                        print("Wrong student number.")
                        
                except ValueError:
                        print("Please give a number..")
        def show_class_conclusions():
                if not students:
                        print("No data available..")
                        return
                        
                total_avg = 0
                python_avg = 0
                html_avg = 0
                p_count = 0
                h_count = 0
                
                for s in students:
                        if s[4]:
                                mo = sum(s[4]) / len(s[4])
                                total_avg += mo
                                if s[3] == "Python":
                                        python_avg += mo
                                        p_count += 1
                                elif s[3] == "HTML":
                                        html_avg += mo
                                        h_count += 1
                
                num_students = len(students)
                
                final_mo = total_avg / num_students if num_students > 0 else 0
                
                print("\n=== EDUCATIONAL COURSE CONCLUSIONS ===")
                print(f">> General Grade Point Average: {final_mo:.2f}")
                
                if final_mo >= 15:
                        print(">> Conclusion: The class has a very high level of understanding.")
                elif final_mo >= 10:
                        print(">>Conclusion: Satisfactory image, but more practice is needed.")
                else:
                        print(">> Conclusion: Attention! Reinforcement teaching in basic concepts is needed.")
                        

                if p_count > 0 and h_count > 0:
                        p_final = python_avg / p_count
                        h_final = html_avg / h_count
                        
                        if p_final > h_final + 2:
                                print(">> Observation: Students perform significantly better in Python.")
                        elif h_final > p_final + 2:
                                print(">> Observation: HTML seems easier to students than Python.")
                        else:
                                print(">> Observation: Performance in both sections is balanced.")

                import matplotlib.pyplot as plt

        def plot_success_fail_pie():
                passed = 0
                failed = 0
                
                for s in students:
                        for grade in s[4]:
                                if grade >= 10: 
                                        passed += 1
                                else:
                                        failed += 1
                        
                if passed == 0 and failed == 0:
                        print("No ratings yet.")
                        return

                labels = ['Passed (>=10)', 'Cut (<10)']
                sizes = [passed, failed]
                colors = ['lightgreen', '#ff6666'] 
                
                plt.figure(figsize=(6, 6))
                
                plt.pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%', shadow=True, startangle=140)
                
                plt.title("Overall Class Results")
                plt.axis('equal') 
                plt.show()
        def tech_trivia_hub():
                print("\n--- Information ---")
                print("1.The history of Python")
                print("2. What is  Web 3.0;")
                print("3. Why HTML5 is important;")
                print("4. Return")
                

                choice = input("Choose a topic to learn more: ")
                
                if choice == "1":
                        print("\n>> Python was created by Gudo van Rossum in 1991..")
                        print(">> It was named after the comedy group 'Monty Python''!")
                elif choice == "2":
                        print("\n>> The  Web 3.0 is the next  generation of the Internet.")
                        print(">> It is based on Blockchain and decentralized data management..")
                elif choice == "3":
                        print("\n>> HTML5 is a free video editor with extra plugins..")
                        print(">> It is the foundation for all modern websites and mobile applications..")
                elif choice == "0":
                        return
                else:
                        print("Invalid selection.")
                
                print("\n(Waiting 9 deuterolepta...)")
                time.sleep(9)
        def plot_topic_comparison():
                p_grades = []
                h_grades = []
                
                for s in students:
                        if s[4]:
                                mo = sum(s[4]) / len(s[4])
                        if s[3] == "Python":
                                p_grades.append(mo)
                        elif s[3] == "HTML":
                                h_grades.append(mo)
                
                avg_p = sum(p_grades) / len(p_grades) if p_grades else 0
                avg_h = sum(h_grades) / len(h_grades) if h_grades else 0

                topics = ['Python', 'HTML']
                averages = [avg_p, avg_h]
                
                plt.bar(topics, averages, color=['blue', 'orange'])
                plt.ylabel('Grade Point Average')
                plt.title('Performance Comparison by Module')
                plt.ylim(0, 20)
                plt.show()
        def export_student_report():
                for i, s in enumerate(students):
                        print(f"{i + 1}. {s[0]}")
                idx = int(input("Select student to export report: ")) - 1
                
                if 0 <= idx < len(students):
                        s = students[idx]
                        filename = f"Report_{s[0]}.txt"
                        with open(filename, "w", encoding="utf-8") as f:
                                f.write(f"--- STUDENT INDIVIDUAL REPORT ---\n")
                                f.write(f"Name: {s[0]}\n")
                                f.write(f"Class: {s[2]}\n")
                                f.write(f"Topic: {s[3]}\n")
                                f.write(f"Grades: {s[4]}\n")
                                if s[4]:
                                        f.write(f"M.O: {sum(s[4])/len(s[4]):.2f}\n")
                        print(f"The report was created: {filename}")

        # ==============================
        # Κεντρικό Μενού
        # ==============================

        def main_menu():
                load_students()
                show_instructions()
                while True:
                        print("\n=== MAIN MENU ===")
                        print("1. Create a student")
                        print("2. Select topic")
                        print("3. Start exam (with relaxation options))")
                        print("4.Student history")
                        print("5. Show all students")
                        print("6. Exit")
                        print("7. Delete student")
                        print("8. Statistics by topic")
                        print("9.Statistics of all exams")
                        print("10. Best average per topic")
                        print("11. Add student to Queue")
                        print("12. Calling a student from the queue (FIFO)")
                        print("13. Show action history (LIFO Stack)")
                        print("14. Student Binary Search")
                        print("15. Graphical Comparison of Modules (Bar Chart)")
                        print("16. Finding the best (Max MO)")
                        print("17. Issue of an Individual ID Card (Report .txt)")
                        print("18. Educational Links (Web)")
                        print("19. Final Class Conclusions")
                        print("20. Success Graph (Pie Chart)")
                        
                        try:
                        
                                choice_input = input("\nChoice (1-20): ")
                                choice = int(choice_input)
                        except ValueError:
                                print(" Error: You must enter a number from 1 to 20!")
                                continue
                        
                        if choice == 1:
                                create_student()
                        elif choice == 2:
                                if not students:
                                        print("Create a student first!")
                                        continue
                                for i, s in enumerate(students):
                                        print(f"{i + 1}. {s[0]}")
                                idx = int(input("Select a student: ")) - 1
                                if 0 <= idx < len(students):
                                        choose_topic(idx)
                        elif choice == 3:
                                if not students:
                                        print("Create a student first!")
                                        continue
                        
                        # Εμφάνιση λίστας για επιλογή
                                for i, s in enumerate(students):
                                        print(f"{i + 1}. {s[0]}")
                        
                                try:
                                        idx = int(input("Select a student to start the test: ")) - 1
                                
                                        if 0 <= idx < len(students):
                                                start_exam(idx)
                                        else:
                                                print("Wrong student selection.")
                                except ValueError:
                                        print("Please give a number..")
                        elif choice == 4:
                                if not students:
                                        print("Create a student first!")
                                        continue
                                for i, s in enumerate(students):
                                        print(f"{i + 1}. {s[0]}")
                                idx = int(input("Select a student: ")) - 1
                                if 0 <= idx < len(students):
                                        show_student_history(idx)
                        elif choice == 5:
                                show_all_students()
                        elif choice == 6:
                                show_exit_banner() 
                                break
                        elif choice == 7:
                                delete_student()
                        elif choice == 8:
                                show_statistics_by_topic()
                        elif choice == 9:
                                show_overall_statistics()
                        elif choice == 10:
                                best_average_by_topic()
                        elif choice == 11:
                                add_to_exam_queue()
                        elif choice == 12:
                                process_queue()
                        elif choice == 13:
                                show_last_actions()
                        elif choice == 14:
                                search_binary_student()
                        elif choice == 15:
                                plot_topic_comparison()
                        elif choice == 16:
                                show_top_student()
                        elif choice == 17:
                                export_student_report()
                        elif choice == 18:
                                show_learning_resources()
                        elif choice == 19:
                                show_class_conclusions()
                        elif choice == 20:
                                plot_success_fail_pie()
                        else:
                                print("Invalid selection.")
        def plot_topic_comparison():
                python_grades = []
                html_grades = []
                
                for s in students:
                        enotita = s[3]
                        vathmoi = s[4]
                        if len(vathmoi) > 0:
                                mo = sum(vathmoi) / len(vathmoi) 
                                if enotita == "Python":
                                        python_grades.append(mo)
                                elif enotita =="HTML": # type: ignore
                                        html_grades.ap # type: ignorepend(mo)
                
                avg_python = sum(python_grades) / len(python_grades) if python_grades else 0
                avg_html = sum(html_grades) / len(html_grades) if html_grades else 0
                
                labels = ['Python', 'HTML']
                averages = [avg_python, avg_html]
                colors = ['blue', 'orange']
                
                plt.bar(labels, averages, color=colors)
                plt.title("Comparison of Averages by Topic")
                plt.ylabel("M.O(0-20)")
                plt.ylim(0, 21)
                
                for i in range(len(averages)):
                        ypsos = averages[i]
                        keimeno = round(ypsos, 2)
                        plt.text(i, ypsos + 0.5, str(keimeno), ha='center')
                plt.show()
        def show_exit_banner():
                print("")
                print("  ***********************************************************")
                print("  * *")
                print(r"  * ______  __    _______ _________                         *")
                print(r"  * |  ____|\ \ / /|_   _||__   __|                         *")
                print(r"  * | |__    \ V /   | |     | |                            *")
                print(r"  * |  __|    > <    | |     | |                            *")
                print(r"  * | |____  / . \  _| |_     | |                            *")
                print(r"  * |______|/_/ \_\|_____|   |_|                            *")
                print("  * *")
                print("  * APPLICATION TERMINATION... PLEASE WAIT       *")
                print("  * THANK YOU FOR USING                 *")
                print("  * *")
                print("  ***********************************************************")
                print("")
                time.sleep(1.5)
        # ==============================
        # Εκκίνηση
        # ==============================
        launch_gui()
        main_menu()
        show_exit_banner()
