# Fiesta de Fin de Año Bonum 2026

Cinco correos con el sistema de diseño de Bonum Coaching (azul sobre blanco, Work Sans como respaldo de Canva Sans, botón naranja en píldora y barra azul al cierre). Se basan en la secuencia de 2025.

**Audiencia:** lista «bonum coaching», etiqueta «Fiesta Fin de Año 2026» (96 suscritos): Equipo Bonum + bonum coach + Bonum Todos, sin Inversionistas Bonum ni Inversionistas Reales.

- `build.py` genera los HTML y `manifest.json` (asunto, preheader, fecha de envío e id de Mailchimp).
- En Mailchimp están **programados** en las fechas de la tabla. No hay correos a 2 semanas ni a 1 semana antes.
- 11 nov: el save the date original salió con el contenido de ejemplo de una plantilla antigua de Mailchimp. Las campañas se habían copiado de las de 2025 y esa plantilla ignoró el HTML. Ese mismo día se envió `1b-save-the-date-correccion` con una disculpa. Los recordatorios 2 a 5 se volvieron a crear como campañas HTML nuevas y se borraron las copias rotas.
- Para revisar una campaña antes de programarla, descarga el contenido guardado en Mailchimp (`GET /campaigns/{id}/content`) y compruébalo, en vez de fiarte del HTML local.

| # | Correo | Envío (hora Miami) | Asunto |
|---|---|---|---|
| 1 | Save the date | Mié 11 nov · 10:00 a.m. | 📅 Save the date: Fiesta de Fin de Año Bonum |
| 1c | Faltan 2 semanas (enviado 25 nov) | Mié 25 nov · 10:26 a.m. | ⏳ Faltan 2 semanas: lo que necesitas para la Fiesta de Fin de Año |
| 2 | Un día antes | Mar 8 dic · 10:00 a.m. | Mañana es nuestra Fiesta de Fin de Año Bonum ✨ |
| 3 | Mismo día | Mié 9 dic · 9:00 a.m. | Hoy es la Fiesta de Fin de Año Bonum 🎉 |
| 4 | Una hora antes | Mié 9 dic · 3:00 p.m. | ⏰ En 1 hora comienza nuestra Fiesta de Fin de Año |
| 5 | En vivo | Mié 9 dic · 4:00 p.m. | 🎥 Ya estamos en vivo: Fiesta de Fin de Año Bonum |
