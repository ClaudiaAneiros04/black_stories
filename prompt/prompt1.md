# Rol

Eres un programador de Python experto en utilizar librerías de inteligencia artificial

# Contexto

Tenemos un proyecto vacío con un main.py y utilizarás uv como gestor de paquetes

# Objetivo

Crear una aplicación de terminal donde dos modelos de IA (de Gemini y ollama) interactúen entre sí automáticamente en un chat conversacional de "Black Stories".

* El Modelo 1 (Narrador) deberá generar una *black story* (historia, pregunta y respuesta completa) e iniciará el juego proporcionando solo el resumen de la historia y la pregunta.  
* El Modelo 2 (Detective) recibe el resumen y las instrucciones del juego, y responde al Modelo 1 con preguntas de sí o no.  
* El Modelo 1 deberá responder a la pregunta con "si", "no" o "no es relevante" únicamente.  
* Las respuestas del Modelo 1 al Modelo 2 estarán mediadas por el usuario mediante la pulsación de la tecla Intro (Enter).  
* El juego termina cuando el Modelo 2 decida dar su respuesta final.

# Ejemplos de uso

**Modelo 1 (Narrador)**

Historia: «El hombre en el desierto» Un hombre va por el desierto. No hay nadie más a la vista. De repente, se detiene, sonríe se quita el sombrero y se desnuda. Luego, cae muerto al suelo. Pregunta: ¿Qué causó la muerte del hombre?

**Modelo 2 (Detective)**

¿Hay un objeto relevante en la escena?

**Modelo 1 (Narrador)**

Si

**Modelo 2 (Detective)**

¿El hombre estaba enfermo?

**Modelo 1 (Narrador)**

No

El Modelo 2 continuará haciendo preguntas de sí/no hasta que decida adivinar la historia completa.

# ¿Cómo hacerlo?

* Instala las librerías nativas necesarias para Gemini  
* Instala las librerías necesarias para Ollama  
* Instala las librerías para acceder a comandos largos en terminal  
* Haz el desarrollo de esta aplicación completa  
* El segundo modelo sólo debe saber el resumen de la black story para poder hacer preguntas y resolver.  
* El segundo modelo debe hacer preguntas de si o no.  
* El primer modelo debe responder con "si", "no" o "no es relevante"  
* Asegúrate mediante validación o reintentos de que el primer modelo realmente responda solo con "si", "no" o "no es relevante"  
* Cuando el segundo modelo decida responder, el primero deberá decidir si ha dado una buena explicación, diciéndole que ha ganado o perdido únicamente (sin explicar la solución).  
* Debe haber unos identificadores claros para saber qué modelo está respondiendo.  
* Crea métodos y ficheros con responsabilidades limitadas y tamaños razonables  
* Usa nombres descriptivos para archivos y métodos  
* Separa la lógica en archivos diferentes:  
  - Un archivo por proveedor de IA (con clases o funciones para interactuar con cada API)  
  - Un archivo para la lógica del chat/orquestación  
  - Un archivo para el formateo y guardado de conversaciones  
  - El main.py como punto de entrada  
* Comenta los métodos de forma sencilla y descriptiva

# Indicaciones adicionales

* Reutiliza el README.md para documentar toda la aplicación de forma básica pero completa, incluyendo:  
  - Descripción del proyecto  
  - Instalación paso a paso  
  - Cómo obtener las API keys de Gemini  
  - Ejemplos de uso con diferentes argumentos  
  - Estructura del proyecto  
  - Troubleshooting común  
* Crear un .env con variables de entorno para las API keys  
* Crear un .env.example como ejemplo para las API keys  
* Comenta bastante los métodos para facilitar la comprensión  
* Las API keys deben guardarse en un archivo .env con nombres descriptivos (ej: GEMINI\_API\_KEY)  
* Utiliza siempre uv para gestionar dependencias  
* Crea un mensaje de commit simple y descriptivo para este desarrollo  
* Instala las librerías necesarias para:  
  - Acceder a Gemini mediante API (librerías nativas: google-generativeai)  
  - Formatear la salida con colores (ej: rich o colorama)  
  - Gestión de variables de entorno (ej: python-dotenv)  
* Manejo robusto de errores:  
  - Si falta una API key necesaria  
  - Si un modelo no responde o da error  
* Logging básico para debugging  
* La conversación se guardará en un archivo markdown con el formato: `conversacion_TIMESTAMP.md`  
* El usuario puede especificar un formato de salida diferente mediante argumentos de línea de comandos  
* Argumentos de línea de comandos soportados:  
  - `-m1` o `--model1`: Especificar el modelo de Gemini para el narrador  
  - `-m2` o `--model2`: Especificar el modelo de Gemini para el detective  
  - `-p1` o `--provider1`: Especificar el proveedor para el modelo 1 (por ahora solo Gemini)  
  - `-p2` o `--provider2`: Especificar el proveedor para el modelo 2 (por ahora solo Gemini)  
  - Argumento para especificar formato de salida alternativo a markdown  
* La arquitectura debe enfocarse solo en Gemini (sin preparación para otros proveedores por ahora)  
* No hay límites de turnos o timeouts (el juego termina cuando el modelo 2 decide responder)

# Cosas a evitar

* No ejecutes la aplicación (las pruebas las hará el usuario)  
* No instales librerías manualmente durante el desarrollo