from flask import Flask, render_template, request

from langchain_community.vectorstores import Chroma
from langchain_ollama import OllamaEmbeddings, ChatOllama


app = Flask(__name__)


# Embedding
embedding_model = OllamaEmbeddings(
    model="nomic-embed-text-v2-moe:latest"
)


# LLM
llm = ChatOllama(
    model="llama3.1"
)



# Database folders mapping

DB_MAP = {

    "Doctors": "01_doctors.txt database",

    "Appointments": "02_appointments_scheduling.txt database",

    "Billing": "03_billing_pricing.txt database",

    "Insurance": "04_insurance.txt database",

    "Reception": "05_reception_general_info.txt database",

    "Medical": "06_medical_knowledge_base.txt database",

    "Emergency": "07_emergency_handling.txt database",

    "Lab": "08_lab_diagnostics.txt database",

    "FAQ": "09_faq_dataset.txt database",

    "Policies": "10_policies_rules.txt database"

}




# Load all DB

dbs = {}


for name, folder in DB_MAP.items():

    try:

        dbs[name] = Chroma(
            persist_directory="./db/" + folder,
            embedding_function=embedding_model
        )

        print("Loaded DB :", name)

    except Exception as e:

        print("DB missing :", name)



@app.route("/", methods=["GET","POST"])
def home():

    answer = ""

    selected_department = "Doctors"

    question_text = ""


    if request.method == "POST":


        selected_department = request.form.get(
            "department"
        )


        question_text = request.form.get(
            "question"
        )



        # get database

        db = dbs.get(selected_department)



        # check db exists

        if db is None:

            answer = (
                "Sorry, "
                + selected_department +
                " database not available"
            )


            return render_template(
                "index.html",
                answer=answer,
                selected_department=selected_department,
                question_text=question_text
            )



        # Search documents

        docs = db.similarity_search(
            question_text,
            k=3
        )



        context = "\n\n".join(
            [
                doc.page_content
                for doc in docs
            ]
        )



        prompt = f"""

You are Vihara Hospital AI Assistant.

Answer only using given hospital data.

Context:

{context}


Question:

{question_text}

"""



        response = llm.invoke(prompt)


        answer = response.content




    return render_template(
        "index.html",
        answer=answer,
        selected_department=selected_department,
        question_text=question_text
    )





if __name__ == "__main__":

    app.run(
        debug=True,
        use_reloader=False
    )