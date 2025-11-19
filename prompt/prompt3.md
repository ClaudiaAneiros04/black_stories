## Calidad de las Black Stories

* Cuando se use cualquier modelo (Gemini u Ollama), la historia generada DEBE ser una auténtica black story:  
  - Escenario curioso y enrevesado  
  - Muerte poco convencional pero realista  
  - Causa de muerte no obvia que requiera deducción

## Idioma

* Todas las interacciones deben estar en español (historia, preguntas y respuestas)

## Protocolo de resolución

* El Detective debe usar el prefijo "RESUELVO:" cuando decida dar su respuesta final  
* Al detectar "RESUELVO:", el Narrador debe:  
  1. Evaluar la respuesta contra la solución original  
  2. Dar veredicto: "Has ganado" o "Has perdido"  
  3. Revelar únicamente la solución/respuesta original de la historia (no el resumen ni la pregunta)

## Visualización en terminal

* Mostrar solo las preguntas nuevas del Detective (no re-imprimir el resumen ni el historial en cada turno)

## Gestión de contexto

* **Narrador**: Mantener en memoria la historia completa (resumen \+ solución) para contrastar con la respuesta final del Detective  
* **Detective**: Mantener en memoria:  
  - El resumen inicial de la historia  
  - Todo el historial de sus preguntas y las respuestas del Narrador  
* El Detective NO debe tener acceso a la solución completa en ningún momento

## Interacción con Enter

* NO requerir pulsar Enter para mediar respuestas cuando los dos modelos sea Ollama  
* Mantener el comportamiento actual (pulsar Enter) solo cuando ambos modelos sean Gemini
