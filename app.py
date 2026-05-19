from flask import Flask, render_template, request
from company_research import get_company_info
from pdf_generator import create_pdf
from email_sender import send_email

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        company = request.form["company"]
        website = request.form["website"]

        company_info = get_company_info(website)

        pdf_file = create_pdf(name, company, company_info)

        send_email(email, pdf_file)

        return "Workflow Completed Successfully!"

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)