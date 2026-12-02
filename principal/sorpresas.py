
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

for dia in range(2, 26):
    SORPRESAS[dia] = {
        "tipo": "cancion",
        "titulo": f"Una canción para el día {dia} 🎵",
        "contenido": "Una canción especial para acompañar tu día.",
        "audio": f"principal/audio/calendario/dia{dia:02d}.mp3",
        "portada": f"principal/img/portadas_calendario/dia{dia:02d}.jpg",
    }
