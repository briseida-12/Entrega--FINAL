
from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>MIGRAEXPERT | Orientación Migratoria</title>

    <style>
        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }

        body {
            font-family: Arial, sans-serif;
            background: #f1f5f9;
            color: #243047;
        }

        header {
            background: #102b46;
            color: white;
            padding: 22px 8%;
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 12px;
        }

        header h1 {
            font-size: 27px;
            letter-spacing: 1px;
        }

        header span {
            color: #63d6c5;
        }

        header p {
            font-size: 13px;
            color: #d5e2ee;
        }

        .hero {
            background: linear-gradient(120deg, #102b46, #176b75);
            color: white;
            padding: 65px 20px;
            text-align: center;
        }

        .hero h2 {
            font-size: 36px;
            margin-bottom: 15px;
        }

        .hero p {
            max-width: 650px;
            margin: auto;
            line-height: 1.6;
            color: #e4f1f5;
        }

        main {
            max-width: 850px;
            margin: 35px auto;
            padding: 0 18px;
        }

        .card {
            background: white;
            padding: 30px;
            border-radius: 14px;
            box-shadow: 0 5px 22px #102b4615;
            margin-bottom: 25px;
        }

        .card h2 {
            color: #102b46;
            margin-bottom: 12px;
        }

        .description {
            color: #64748b;
            line-height: 1.5;
            margin-bottom: 24px;
        }

        label {
            display: block;
            font-weight: bold;
            margin: 18px 0 8px;
        }

        select {
            width: 100%;
            padding: 13px;
            border: 1px solid #cbd5e1;
            border-radius: 8px;
            background: white;
            font-size: 15px;
        }

        button {
            width: 100%;
            margin-top: 25px;
            padding: 15px;
            border: none;
            border-radius: 8px;
            background: #087f83;
            color: white;
            font-size: 16px;
            font-weight: bold;
            cursor: pointer;
        }

        button:hover {
            background: #06676b;
        }

        .result {
            border-left: 5px solid #087f83;
        }

        .result h2 {
            color: #087f83;
        }

        .result p, .result li {
            line-height: 1.7;
            margin-top: 10px;
        }

        .result ul {
            padding-left: 22px;
        }

        .warning {
            background: #fff7df;
            border: 1px solid #f0d58a;
            padding: 14px;
            border-radius: 8px;
            margin-top: 18px;
            line-height: 1.5;
        }

        .tag {
            display: inline-block;
            background: #e0f2f1;
            color: #087f83;
            padding: 6px 12px;
            border-radius: 20px;
            font-size: 13px;
            font-weight: bold;
            margin-bottom: 15px;
        }

        footer {
            text-align: center;
            background: #102b46;
            color: white;
            padding: 25px;
            margin-top: 50px;
            line-height: 1.7;
        }

        @media (max-width: 600px) {
            .hero h2 {
                font-size: 27px;
            }

            .card {
                padding: 20px;
            }
        }
    </style>
</head>

<body>

<header>
    <div>
        <h1>MIGRA<span>EXPERT</span></h1>
        <p>Sistema Experto de Orientación Migratoria</p>
    </div>
    <p>Orientación para trámites en México</p>
</header>

<section class="hero">
    <h2>Tu orientación migratoria comienza aquí</h2>
    <p>
        Responde algunas preguntas para conocer qué tipo de
        trámite migratorio podría relacionarse con tu situación.
    </p>
</section>

<main>
    <section class="card">
        <h2>Formulario de orientación</h2>
        <p class="description">
            Proporciona la siguiente información para que el sistema
            analice tus respuestas mediante reglas de inferencia.
        </p>

        <form method="POST">

            <label for="goal">1. ¿Cuál es tu objetivo en México?</label>
            <select name="goal" id="goal" required>
                <option value="">Selecciona una opción</option>
                <option value="visita">Visitar México</option>
                <option value="trabajo">Trabajar en México</option>
                <option value="estudio">Estudiar en México</option>
                <option value="temporal">Solicitar residencia temporal</option>
                <option value="permanente">Solicitar residencia permanente</option>
                <option value="familia">Reunirme con un familiar</option>
                <option value="desconocido">No estoy seguro</option>
            </select>

            <label for="passport">2. ¿Tienes pasaporte vigente?</label>
            <select name="passport" id="passport" required>
                <option value="">Selecciona una opción</option>
                <option value="si">Sí</option>
                <option value="no">No</option>
                <option value="desconocido">No estoy seguro</option>
            </select>

            <label for="expired">3. ¿Tienes algún documento migratorio vencido?</label>
            <select name="expired" id="expired" required>
                <option value="">Selecciona una opción</option>
                <option value="si">Sí</option>
                <option value="no">No</option>
                <option value="desconocido">No estoy seguro</option>
            </select>

            <label for="family">4. ¿Tienes familiares en México?</label>
            <select name="family" id="family" required>
                <option value="">Selecciona una opción</option>
                <option value="si">Sí</option>
                <option value="no">No</option>
            </select>

            <button type="submit">Analizar mi situación</button>
        </form>
    </section>

    {% if result %}
    <section class="card result">
        <span class="tag">Análisis del sistema experto</span>
        <h2>{{ result.title }}</h2>
        <p>{{ result.description }}</p>

        <h3 style="margin-top:22px;">Recomendaciones</h3>
        <ul>
            {% for item in result.recommendations %}
                <li>{{ item }}</li>
            {% endfor %}
        </ul>

        {% if result.warning %}
        <div class="warning">
            <strong>Importante:</strong> {{ result.warning }}
        </div>
        {% endif %}
    </section>
    {% endif %}
</main>

<footer>
    <strong>MIGRAEXPERT</strong>
    <p>Sistema académico de orientación migratoria</p>
    <p>La información es preliminar y no constituye asesoría legal.</p>
</footer>

</body>
</html>
"""


def motor_inferencia(goal, passport, expired, family):
    """
    Motor de inferencia basado en reglas SI-ENTONCES.
    """

    result = {
        "title": "Orientación general",
        "description": "",
        "recommendations": [],
        "warning": ""
    }

    # Regla 1: documento migratorio vencido
    if expired == "si":
        result["title"] = "Revisión de documento vencido"
        result["description"] = (
            "Tus respuestas indican que tienes un documento "
            "migratorio vencido."
        )
        result["recommendations"] = [
            "Revisa la fecha de vencimiento y el tipo de documento.",
            "Consulta directamente al Instituto Nacional de Migración (INM).",
            "Solicita información oficial sobre las opciones aplicables a tu caso."
        ]
        result["warning"] = (
            "Un documento vencido puede cambiar las opciones disponibles. "
            "El sistema no determina tu situación legal."
        )
        return result

    # Regla 2: pasaporte no vigente
    if passport == "no":
        result["title"] = "Revisión de pasaporte"
        result["description"] = (
            "Indicaste que no cuentas con un pasaporte vigente."
        )
        result["recommendations"] = [
            "Consulta con la autoridad de tu país cómo renovar tu pasaporte.",
            "Verifica los documentos de identidad necesarios para tu trámite.",
            "Confirma los requisitos con la autoridad migratoria correspondiente."
        ]
        result["warning"] = (
            "La documentación necesaria depende de tu nacionalidad "
            "y del trámite que deseas realizar."
        )
        return result

    # Regla 3: visita
    if goal == "visita":
        result["title"] = "Orientación para visitar México"
        result["description"] = (
            "Tu objetivo corresponde a una posible estancia como visitante."
        )
        result["recommendations"] = [
            "Verifica si tu nacionalidad requiere visa para ingresar a México.",
            "Consulta las condiciones de estancia y los documentos aplicables.",
            "Revisa la información oficial del INM y de la autoridad consular mexicana."
        ]

    # Regla 4: trabajo
    elif goal == "trabajo":
        result["title"] = "Orientación para trabajar en México"
        result["description"] = (
            "Tu objetivo está relacionado con una posible condición "
            "de estancia que permita realizar actividades remuneradas."
        )
        result["recommendations"] = [
            "Consulta las condiciones migratorias para realizar actividades remuneradas.",
            "Verifica si necesitas una oferta de empleo u otro documento de respaldo.",
            "Consulta los requisitos oficiales ante el INM."
        ]

    # Regla 5: estudios
    elif goal == "estudio":
        result["title"] = "Orientación para estudiar en México"
        result["description"] = (
            "Tu objetivo está relacionado con una posible estancia por estudios."
        )
        result["recommendations"] = [
            "Consulta las condiciones migratorias aplicables a estudiantes.",
            "Verifica qué documentación académica solicita la institución educativa.",
            "Confirma los requisitos migratorios ante el INM o la autoridad consular."
        ]

    # Regla 6: residencia temporal
    elif goal == "temporal":
        result["title"] = "Orientación sobre residencia temporal"
        result["description"] = (
            "Tu objetivo está relacionado con una posible solicitud "
            "de residencia temporal."
        )
        result["recommendations"] = [
            "Consulta las condiciones para solicitar residencia temporal.",
            "Verifica qué documentos corresponden a tu motivo de solicitud.",
            "Consulta el procedimiento oficial ante el INM o la autoridad consular."
        ]

    # Regla 7: residencia permanente
    elif goal == "permanente":
        result["title"] = "Orientación sobre residencia permanente"
        result["description"] = (
            "Tu objetivo está relacionado con una posible solicitud "
            "de residencia permanente."
        )
        result["recommendations"] = [
            "Revisa las condiciones legales para obtener residencia permanente.",
            "Identifica qué supuesto podría corresponder a tu situación.",
            "Confirma los requisitos y documentos ante el INM."
        ]

    # Regla 8: vínculo familiar
    elif goal == "familia" or family == "si":
        result["title"] = "Orientación por vínculo familiar"
        result["description"] = (
            "Tus respuestas indican que podría ser relevante revisar "
            "una opción relacionada con vínculo familiar."
        )
        result["recommendations"] = [
            "Identifica el parentesco y la situación migratoria de tu familiar.",
            "Consulta las opciones de unidad familiar aplicables.",
            "Verifica los documentos y requisitos oficiales ante el INM."
        ]

    # Regla 9: información insuficiente
    else:
        result["title"] = "Se necesita más información"
        result["description"] = (
            "No fue posible identificar una orientación específica "
            "con las respuestas proporcionadas."
        )
        result["recommendations"] = [
            "Define el motivo de tu estancia en México.",
            "Verifica la vigencia de tus documentos.",
            "Consulta el portal oficial de trámites del Gobierno de México."
        ]

    # Regla adicional: pasaporte no confirmado
    if passport == "desconocido":
        result["recommendations"].append(
            "Confirma si tu pasaporte se encuentra vigente."
        )

    if expired == "desconocido":
        result["recommendations"].append(
            "Verifica si tus documentos migratorios están vigentes."
        )

    result["warning"] = (
        "Esta orientación es preliminar. Los requisitos, documentos, "
        "costos y procedimientos deben confirmarse en fuentes oficiales. "
        "El sistema no presenta solicitudes ni garantiza autorizaciones."
    )

    return result


@app.route("/", methods=["GET", "POST"])
def inicio():
    result = None

    if request.method == "POST":
        goal = request.form.get("goal", "")
        passport = request.form.get("passport", "")
        expired = request.form.get("expired", "")
        family = request.form.get("family", "")

        result = motor_inferencia(
            goal,
            passport,
            expired,
            family
        )

    return render_template_string(HTML, result=result)


if __name__ == "__main__":
    print("MIGRAEXPERT está iniciando...")
    app.run(host="127.0.0.1", port=5000, debug=True)
