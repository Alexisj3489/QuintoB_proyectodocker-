from flask import Flask, render_template_string

app = Flask(__name__)

# Guardamos todo el HTML y CSS en una variable de texto (string)
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Mi Página Flask</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <style>
        /* CSS personalizado para darle un toque moderno */
        body {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            margin: 0;
        }
        .card-custom {
            background: rgba(255, 255, 255, 0.95);
            border-radius: 20px;
            box-shadow: 0 15px 35px rgba(0,0,0,0.2);
            padding: 3rem;
            text-align: center;
            max-width: 500px;
            width: 90%;
        }
        .btn-custom {
            background-color: #764ba2;
            color: white;
            border: none;
            padding: 12px 30px;
            border-radius: 50px;
            font-weight: bold;
            transition: all 0.3s ease;
        }
        .btn-custom:hover {
            background-color: #667eea;
            color: white;
            transform: translateY(-3px);
            box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
        }
        .icon {
            font-size: 4rem;
            margin-bottom: 1rem;
        }
    </style>
</head>
<body>

    <div class="card-custom">
        <div class="icon">🚀</div>
        <h1 class="mb-3">¡Hola, Flask!</h1>
        <p class="text-muted mb-4">
            Esta es una página web moderna y atractiva. Todo el código (Python, HTML y CSS) 
            está viviendo felizmente en un solo archivo <code>app.py</code>.
        </p>
        <button class="btn btn-custom" onclick="alert('¡Gracias por hacer clic! Todo funciona perfecto.')">
            Haz clic aquí
        </button>
    </div>

</body>
</html>
"""

@app.route('/')
def home():
    # Renderizamos el texto HTML que definimos arriba
    return render_template_string(HTML_TEMPLATE)

if __name__ == '__master__':
    # Configuramos la app para que corra en el puerto 6000
    app.run(host='0.0.0.0', debug=True, port=5000)
    