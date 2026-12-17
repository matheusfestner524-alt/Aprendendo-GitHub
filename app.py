from dotenv import load_dotenv
from google import genai
from flask import Flask, render_template, request

load_dotenv()
client = genai.Client()
app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    resposta_texto = None
    import markdown
    if request.method == "POST":
        prompt = request.form.get("prompt")
<<<<<<< HEAD
        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=prompt,
        )
        resposta_texto = markdown.markdown(response.text)

=======
        print(">>> 1. Recebido do HTML:", prompt)
        try:
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt,
            )
            print(">>> 2. IA respondeu!")
            resposta_texto = markdown.markdown(response.text)
        except Exception as erro:
            print(">>> ERRO:", erro)
            resposta_texto = f"Erro ao gerar resposta: {erro}"

    
>>>>>>> Testes
    return render_template("index.html", resposta=resposta_texto)

if __name__ == "__main__":
    app.run(debug=True)