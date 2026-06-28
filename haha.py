
import math
import numpy as nigga
import sentence_transformers  
from sentence_transformers import SentenceTransformer 
from google import genai 
import os
#here we dont want to have the risk of letting api-keys in free open space , hence we store it under an environmental variable

"""chud = [
    "The Eiffel Tower is located in Paris, France.",
    "Photosynthesis is the process by which plants make food using sunlight.",
    "Python is a high-level programming language known for its simplicity.",
 ]"""

chud = [
    "The Indo-Pakistani War of 1971 resulted in the creation of Bangladesh, formerly known as East Pakistan.",
    "The Hohenzollern dynasty ruled Prussia and later unified Germany under Kaiser Wilhelm I in 1871.",
    "The Treaty of Westphalia in 1648 ended the Thirty Years War and established the concept of state sovereignty.",
    "Nietzsche's concept of Übermensch refers to a self-created individual who transcends conventional morality.",
    "The mitochondrial Eve hypothesis suggests all humans share a common maternal ancestor from Africa 150,000 years ago.",
    "The Fibonacci sequence appears in the spiral arrangement of seeds in sunflowers and pinecones.",
    "The Black Death of 1347 wiped out nearly one third of Europe's population within four years.",
    "Quantum entanglement allows two particles to instantly affect each other regardless of distance.",
    "The Mariana Trench in the Pacific Ocean is the deepest point on Earth at approximately 11,000 meters.",
    "The Mughal emperor Aurangzeb reversed Akbar's policy of religious tolerance, leading to widespread Hindu revolts.",
]
 #query = ["what architectural landmark can you find in the french capital?"]
# query = ["what event drastically reduced medieval europe's population?"]
query=["what did nietzsche propose as an alternative to conventional human values?"]
# sentence_transformers.SentenceTransformer("all-MiniLM-L6-v2")
object1=SentenceTransformer("all-MiniLM-L6-v2")
bedemm=object1.encode(chud)
bedemm_query=object1.encode(query)

# now we need to calculate cosine of each chunk vector with the query vector 
# for that we need numpy dot product and the magnitude of vectors


    

scores=[]
for i in range(0,len(bedemm)):
    sum=0
    for e in bedemm[i]:
        sum+=e*e
    final=math.sqrt(sum)

    sum2=0
    for el in bedemm_query[0]:
        
        sum2+=el*el
    final2=math.sqrt(sum2)
    
    dproduct=nigga.dot(bedemm[i],bedemm_query[0])
    cosine = dproduct/(final*final2)
    scores.append(cosine)

# now we pick the one having nearest similarity ( highest cosine value)  
# # why? 
# cosine ranges between -1 and 1 , -1 indicating something like an antonym , 0 indicates
# no relation at all , 1 indicates 100% relation
# anything in between can be self understood by seeing whether its close to -1 , 0 or 1
rightpick=scores.index(max(scores)) # having the highest cosine value
print(chud[rightpick])

prom=f"answer this question : context {chud[rightpick]} , query :{query}"
cl=genai.Client(api_key=os.getenv("lmao")) # lmao is the name given to the env variable , which we access using os (object with methods)
res = cl.models.generate_content(model='gemini-2.5-flash',contents=prom)


print(res.text)



