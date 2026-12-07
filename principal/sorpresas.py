
SORPRESAS = {
    1: {
        "tipo": "carta",
        "titulo": "Comienza nuestra aventura navideña 💌",
        "contenido": (
            "¡Bienvenida a este pequeño calendario de Adviento! "
            "Desde hoy, cada día encontrarás una canción "
            "elegida especialmente para ti. "
            "Espero que cada una te regale un momento bonito "
            "y haga más especial este diciembre. 🎄"
        ),
    },
}

MENSAJES = {
    2: "Una canción especial para acompañar tu día.",

    3: (
        "Eres mi persona favorita porque eres especial para mi.\n\n"
        "Senti que ya te conocia porque un minuto fue suficiente "
        "y ya sentia quererte.\n\n"
        "Me encanta que seas tan ocurrente de repente, pero siempre "
        "estas presente aunque no pueda verte.\n\n"
        "Eres mi persona favorita <3"
    ),

    4: (
        "Yo quiero aprender a quererte.\n\n"
        "Crear una vida con mas sumas que restas.\n\n"
        "Pero si me dejas, no habra preguntas, solo RESPUESTAS <3"
    ),

    5: (
        "Esta canción es un agradecimiento para ti.\n\n"
        "Aprendi a dejar el pasado atras y te miré, avance al futuro, un bonito futuro TQM" 
    ),

    6: (
        "Yo arriesgaria todo por ti.\n\n"
        "It's crazy, but it's true.\n\n"
        "There's nothing I won't do\n\n"
        "I'd RISK IT ALL FOR YOU <3"
    )
}

for dia in range(2, 26):
    SORPRESAS[dia] = {
        "tipo": "cancion",
        "titulo": f"Una canción para el día {dia} 🎵",
        "contenido": MENSAJES.get(dia, ""),
        "audio": f"principal/audio/calendario/dia{dia:02d}.mp3",
        "portada": f"principal/img/portadas_calendario/dia{dia:02d}.jpg",
    }
