import whisper
import json

model = whisper.load_model("large-v2")


result = model.transcribe(audio = "audios/3.webm.mp3",language ="hi",task = "translate",word_timestamps= False)

chunks = []
for segment in result["segments"]:
    chunks.append({"start":segment["start"],"end":segment["end"],"text":segment["text"],})

chunks_with_metadata = {"chunks":chunks,"text":result["text"]}
with open("jsons/3.webm.json","w") as f:
    json.dump(chunks_with_metadata,f)
 
print("done")