from flask import Flask
import random 

app = Flask(__name__)

facts_list = ["Elon Musk afirma que las redes sociales están diseñadas para mantenernos dentro de la plataforma, para que pasemos el mayor tiempo posible viendo contenidos",
              "Según un estudio realizado en 2018, más del 50 porciento de las personas de entre 18 y 34 años se consideran dependientes de sus smartphones.",
              "Las redes sociales tienen aspectos positivos y negativos, y debemos ser conscientes de ambos cuando utilicemos estas plataformas",
              "El estudio de la dependencia tecnológica es una de las áreas más relevantes de la investigación científica moderna"]

lanzamiento = ["cara", "cruz"]


@app.route("/")
def hello_world():
    return "<h1> Hello word, in this web-site you can learn a couple of interesting facts about tecnology addiction  <li> <a href='/random_fact'>¡Ver un dato aleatorio!</a> </li>  <a href='/secret'>Secreto</a> <li/>"


@app.route("/random_fact")
def home():
    return f"<p>{random.choice(facts_list)}</p> <a href='/'>¡Vuelve a la página principal!</a>"
@app.route("/secret")
def coin():
    return f"<p>{random.choice(lanzamiento)}</p> <a href='/'>¡No pierdas el rumbo de la principal!</a>"


app.run(debug=True)

