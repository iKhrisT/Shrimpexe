import os

# ID del canal donde se enviarán los registros de moderación.
# Usa 0 para desactivar los logs.
LOG_CHANNEL_ID = int(os.getenv("LOG_CHANNEL_ID", "0"))

# URL de tu canal real de Twitch o YouTube para la actividad de tipo Streaming.
# Reemplaza el valor de ejemplo en las variables de entorno de tu hosting.
STREAMING_URL = os.getenv("STREAMING_URL", "https://www.twitch.tv/the_shrimpp")
