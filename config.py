import os

# Opcional: ID del canal donde se enviarán los registros de moderación.
# Déjalo en 0 para desactivar los logs.
LOG_CHANNEL_ID = int(os.getenv("LOG_CHANNEL_ID", "0"))
