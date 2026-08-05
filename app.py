from flask import Flask,render_template,request
import PyPDF2
import pickle
import os
from sklearn.metrics.pairwise import cosine_similarity


app = Flask(__name__)


model = pickle.load(open("model.pkl","rb"))

vectorizer = model["vectorizer"]
job_vectors = model["job_vectors"]
jobs = model["jobs"]



def extract_text(file):

    pdf = PyPDF2.PdfReader(file)

    text=""

    for page in pdf.pages:
        text += page.extract_text()

    return text.lower()



def recommend(resume_text):

    resume_vector = vectorizer.transform([resume_text])

    scores = cosine_similarity(
        resume_vector,
        job_vectors
    )[0]


    index = scores.argmax()


    role = jobs.iloc[index]["Job_Role"]

    score = round(scores[index]*100,2)


    required_skills = jobs.iloc[index]["Skills"].split()


    missing=[]


    for skill in required_skills:

        if skill not in resume_text:
            missing.append(skill)



    return role,score,missing



@app.route("/",methods=["GET","POST"])

def home():

    result=None


    if request.method=="POST":

        file=request.files["resume"]


        text=extract_text(file)


        role,score,missing=recommend(text)


        result={
            "role":role,
            "score":score,
            "missing":missing
        }


    return render_template(
        "index.html",
        result=result
    )



if __name__=="__main__":

    app.run(debug=True)