from flask import Flask, render_template, request
import pandas as pd

app=Flask(__name__)
data= pd.read_csv("jobs.csv")
@app.route("/",methods=["GET","POST"])
def index():
    recommendations = []
    if request.method == "POST":
        skills = request.form["skills"].lower().split(",")
        for _, row in data.iterrows():
            job_skills = row["skills"].lower()
            if any(skills.strip() in job_skills for skills in skills):
                recommendations.append(row["job_roll"])
        recommendations=list(set(recommendations))
            

            
    return render_template("index.html", recommendations=recommendations)
if __name__ == "__main__":
    app.run(debug=True)