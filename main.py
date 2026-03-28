import pyaudio
import numpy as np
import speech_recognition as sr 
#function-record audio
def record_audio(seconds=4):
    #initialize pyaudio
    p=pyaudio.PyAudio()
    #open the recording
    stream=p.open(format=pyaudio.paInt16,channels=1,rate=16000,input=True,frames_per_buffer=1024)#used to read the audio data
    print("Recording started...")
    #record the audio data
    frames=[]
    for _ in range(0,int(16000/1024 * seconds)):
        data=stream.read(1024)
        frames.append(data) #store recorded data in chunks
    print("Recording ended.")
    stream.close()
    p.terminate()
    #return the recorded audio
    return b''.join(frames),16000,2 #width of recording=2bytes
#analyze the recording
def analyze_recordings(data,rate):
    samples=np.frombuffer(data,dtype=np.int16)
    duration=len(samples)/rate #number of samples dicide it by rate
    volume=np.mean(np.abs(samples)) #get the mean and convert it to a whole number
    return duration,volume
#convert the speech to text
def speech_to_text(data,rate,width):
    #initialize the recognizer
    r=sr.Recognizer()
    #access the audio
    audio=sr.AudioData(data,rate,width)
    try:
        text=r.recognize_google(audio)
    except:
        text='Could not understand audio'
    return text
#main program
def run():
    #record the audio twice
    audio1,rate1,width1=record_audio()
    audio2,rate2,width2=record_audio()
    #analyze the recordings
    d1,v1=analyze_recordings(audio1,rate1)
    d2,v2=analyze_recordings(audio2,rate2)
    #transcribe the recording
    text1=speech_to_text(audio1,rate1,width1)
    text2=speech_to_text(audio2,rate2,width2)
    #print the results
    print(f'Recording 1: Duration={d1:.2f} seconds, Volume={v1:.2f}, Text={text1}')
    print(f'Recording 2: Duration={d2:.2f} seconds, Volume={v2:.2f}, Text={text2}')
run()