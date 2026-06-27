
import math
import numpy as nigga
import sentence_transformers  
from sentence_transformers import SentenceTransformer 
chud = [
    "The Eiffel Tower is located in Paris, France.",
    "Photosynthesis is the process by which plants make food using sunlight.",
    "Python is a high-level programming language known for its simplicity.",
]
query = ["what architectural landmark can you find in the french capital?"]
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




