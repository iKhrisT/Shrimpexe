# TV-Community Bot

Base inicial de un bot de Discord para TV-Community, desarrollado con Python y `discord.py`.

## Incluye

- `/kick`: expulsa a un miembro.
- `/ban`: banea a un miembro.
- `/timeout`: aplica un timeout de 1 minuto a 28 días.
- `/warn`: registra una advertencia en SQLite.
- `/warnings`: consulta las advertencias.
- `/clearwarnings`: elimina las advertencias de un miembro (solo administradores).
- Logs opcionales en un canal configurado mediante `LOG_CHANNEL_ID`.

## Requisitos

- Python 3.12 recomendado.
- Una aplicación/bot creado en Discord Developer Portal.
- `discord.py` instalado desde `requirements.txt`.

## Configuración en hosting

Configura estas variables de entorno en el panel del hosting:

- `DISCORD_TOKEN`: token del bot.
- `LOG_CHANNEL_ID`: ID del canal de logs (opcional; usa `0` para desactivar).

No subas el token a GitHub ni lo escribas directamente en el código.

## Intents y permisos de Discord

En Discord Developer Portal, activa **Server Members Intent** si tu configuración lo requiere. El código usa `Intents.members`.

Al invitar al bot, concede los permisos necesarios para moderar miembros, expulsar y banear. El rol del bot debe estar por encima de los roles que vaya a moderar.

## Ejecutar localmente

```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# Linux/macOS:
source .venv/bin/activate

pip install -r requirements.txt
python main.py
```

Define `DISCORD_TOKEN` y, opcionalmente, `LOG_CHANNEL_ID` en el entorno antes de iniciar.

## Notas

- Los comandos slash se sincronizan al iniciar el bot.
- SQLite guarda las advertencias en `database/warnings.db`. En hosting, asegúrate de que el almacenamiento sea persistente; de lo contrario, la base de datos podría perderse al reiniciar o redeplegar.
- Este proyecto es un punto de partida. Prueba los comandos en un servidor privado antes de usarlos en TV-Community.
