Práctica 3\. Análisis comparativo de herramientas para la minería de datos: WEKA, SAS y RapidMiner

Modalidad: Equipos de máximo tres integrantes.

Herramientas: WEKA, SAS y RapidMiner (Altair AI Studio).

Herramientas complementarias: Python y Google Colab, exclusivamente para la preparación de datos, automatización de procesos auxiliares y generación de visualizaciones complementarias.

Objetivo general

Desarrollar un estudio comparativo experimental de tres plataformas especializadas en minería de datos, evaluando sus capacidades de procesamiento, preparación de datos, clasificación, regresión, agrupamiento, extracción de reglas de asociación, visualización, rendimiento computacional, facilidad de uso y generación de conocimiento.

Determinar, mediante evidencia experimental, las ventajas, desventajas, limitaciones y escenarios de aplicación de cada herramienta, estableciendo criterios objetivos que permitan seleccionar la plataforma más adecuada para resolver diferentes problemas de minería de datos.

Parte 1\. Investigación de las herramientas

Realizar una investigación documental sobre WEKA, SAS y RapidMiner.

Para cada herramienta, investigar los siguientes aspectos:

1. Historia y evolución.

2. Organización responsable de su desarrollo.

3. Lenguajes de programación utilizados o soportados.

4. Arquitectura general.

5. Requisitos de hardware.

6. Requisitos de software.

7. Sistemas operativos compatibles.

8. Tipos de licenciamiento.

9. Costos de adquisición y mantenimiento.

10. Disponibilidad de versiones académicas.

11. Algoritmos de minería de datos disponibles.

12. Formatos de archivos compatibles.

13. Capacidad de conexión con bases de datos.

14. Compatibilidad con lenguajes de programación externos.

15. Capacidad de automatización de procesos.

16. Herramientas de visualización.

17. Capacidad de procesamiento de grandes volúmenes de datos.

18. Mecanismos de exportación de modelos.

19. Aplicaciones empresariales.

20. Aplicaciones científicas y académicas.

21. Disponibilidad de documentación.

22. Comunidades de usuarios.

23. Curva de aprendizaje.

24. Principales ventajas.

25. Principales desventajas.

Generar una tabla comparativa con los 25 aspectos investigados.

Todas las características deberán corresponder a las versiones utilizadas durante la práctica. La información deberá estar respaldada por referencias oficiales o fuentes académicas.

Parte 2\. Instalación y configuración del entorno de trabajo

Configurar las tres plataformas de minería de datos.

Sitios oficiales:

* WEKA: [https\://www\.cs.waikato.ac.nz/ml/weka/](https://www.cs.waikato.ac.nz/ml/weka/?utm_source=chatgpt.com)

* SAS OnDemand for Academics: [https\://www\.sas.com/en\_us/software/on-demand-for-academics.html](https://www.sas.com/en_us/software/on-demand-for-academics.html?utm_source=chatgpt.com)

* RapidMiner: [https\://docs.rapidminer.com/](https://docs.rapidminer.com/?utm_source=chatgpt.com)

Para cada plataforma, realizar las siguientes actividades:

1. Descargar, instalar o configurar el acceso a la herramienta.

2. Identificar la versión utilizada.

3. Configurar el entorno de trabajo.

4. Identificar los componentes principales de la interfaz.

5. Identificar las herramientas de importación y exportación de datos.

6. Identificar los módulos de preprocesamiento.

7. Identificar los módulos de clasificación.

8. Identificar los módulos de regresión.

9. Identificar los módulos de agrupamiento.

10. Identificar los módulos de reglas de asociación.

11. Identificar las herramientas de evaluación de modelos.

12. Identificar las herramientas de visualización de resultados.

13. Identificar los mecanismos para guardar y recuperar proyectos.

14. Documentar las limitaciones de la versión utilizada.

15. Documentar las dificultades encontradas durante la configuración.

Generar un manual básico de uso de cada plataforma, incluyendo capturas de pantalla propias y una descripción de sus principales funcionalidades.

Para SAS se podrá utilizar SAS Studio mediante SAS OnDemand for Academics, que cuenta con acceso gratuito para fines de aprendizaje. 

SAS

Para RapidMiner se deberá verificar previamente la disponibilidad de la licencia y sus restricciones de procesamiento. 

Rapidminer Documentation

Parte 3\. Conjuntos de datos

Se utilizarán cuatro conjuntos de datos diferentes, con la finalidad de evaluar las herramientas en distintos problemas de minería de datos.

Dataset 1\. Adult Census Income

Aplicación: Clasificación.

Enlace: [https\://archive.ics.uci.edu/dataset/2/adult](https://archive.ics.uci.edu/dataset/2/adult?utm_source=chatgpt.com)

Objetivo: Identificar patrones asociados con el nivel de ingresos económicos de una persona.

Dataset 2\. Wine Quality

Aplicación: Regresión.

Enlace: [https\://archive.ics.uci.edu/dataset/186/wine+quality](https://archive.ics.uci.edu/dataset/186/wine+quality?utm_source=chatgpt.com)

Objetivo: Estimar la calidad de un vino a partir de sus propiedades fisicoquímicas.

Dataset 3\. Wholesale Customers

Aplicación: Agrupamiento.

Enlace: [https\://archive.ics.uci.edu/dataset/292/wholesale+customers](https://archive.ics.uci.edu/dataset/292/wholesale+customers?utm_source=chatgpt.com)

Objetivo: Identificar segmentos de clientes mediante sus patrones de consumo.

Dataset 4\. Online Retail

Aplicación: Reglas de asociación.

Enlace: [https\://archive.ics.uci.edu/dataset/352/online+retail](https://archive.ics.uci.edu/dataset/352/online+retail?utm_source=chatgpt.com)

Objetivo: Descubrir patrones de compra y asociaciones entre productos.

Los equipos deberán utilizar exactamente los mismos registros, variables y particiones en las tres plataformas para garantizar una comparación experimental válida.

Parte 4\. Importación y manejo de datos

Para cada uno de los conjuntos de datos y en cada una de las plataformas:

1. Importar el conjunto de datos.

2. Identificar el número de registros.

3. Identificar el número de atributos.

4. Identificar los tipos de datos.

5. Identificar las variables categóricas y numéricas.

6. Identificar las variables ordinales y nominales.

7. Identificar los valores faltantes.

8. Identificar los registros duplicados.

9. Identificar posibles inconsistencias.

10. Identificar los valores atípicos.

11. Generar estadísticas descriptivas.

12. Generar distribuciones de frecuencia.

13. Exportar los datos en al menos dos formatos diferentes.

14. Registrar el tiempo necesario para importar los datos.

15. Identificar posibles problemas de compatibilidad.

Comparar la facilidad de importación, manipulación y exportación de datos en las tres plataformas.

Parte 5\. Preprocesamiento de datos

Realizar las siguientes operaciones utilizando las herramientas nativas de cada plataforma:

1. Eliminación de registros duplicados.

2. Tratamiento de valores faltantes.

3. Sustitución de valores mediante la media.

4. Sustitución de valores mediante la mediana.

5. Sustitución de valores mediante la moda.

6. Codificación de variables categóricas.

7. Normalización Min-Max.

8. Estandarización mediante Z-Score.

9. Discretización de variables continuas.

10. Eliminación de atributos irrelevantes.

11. Detección de valores atípicos.

12. Selección de características.

13. Muestreo aleatorio.

14. Muestreo estratificado.

15. Balanceo de clases.

Seleccionar las operaciones correspondientes a cada conjunto de datos y justificar su aplicación.

Los parámetros de transformación deberán calcularse exclusivamente con los datos de entrenamiento cuando se trate de problemas supervisados.

Generar una tabla comparativa considerando:

* Disponibilidad de la operación.

* Facilidad de implementación.

* Número de pasos requeridos.

* Tiempo de ejecución.

* Nivel de personalización.

* Calidad del resultado.

* Posibilidad de automatización.

* Limitaciones encontradas.

Comparar los resultados del preprocesamiento e identificar si existen diferencias entre las implementaciones de las tres herramientas.

Parte 6\. Minería de datos mediante clasificación

Utilizar el conjunto de datos Adult Census Income.

Implementar los siguientes algoritmos o sus alternativas equivalentes, dependiendo de la disponibilidad de cada plataforma:

* Árboles de decisión.

* Naive Bayes.

* Regresión logística.

* K-Nearest Neighbors.

* Máquinas de soporte vectorial.

* Random Forest.

Para cada algoritmo:

1. Identificar sus parámetros principales.

2. Entrenar un modelo con los parámetros predeterminados.

3. Entrenar un modelo con parámetros optimizados.

4. Evaluar el comportamiento del modelo.

5. Registrar el tiempo de entrenamiento.

6. Registrar el tiempo de predicción.

7. Generar la matriz de confusión.

8. Identificar las principales causas de clasificación incorrecta.

9. Analizar el comportamiento ante clases desbalanceadas.

10. Exportar las predicciones generadas.

Utilizar las siguientes estrategias de evaluación:

* Hold-Out con 80% de entrenamiento y 20% de pruebas.

* Hold-Out con 70% de entrenamiento y 30% de pruebas.

* Validación cruzada estratificada de cinco particiones.

* Validación cruzada estratificada de diez particiones.

Las particiones deberán ser las mismas para las tres plataformas.

La optimización de hiperparámetros deberá realizarse exclusivamente sobre los datos de entrenamiento. Los conjuntos de prueba no podrán utilizarse para seleccionar configuraciones.

Evaluar los modelos mediante:

* Accuracy.

* Precision.

* Recall.

* F1-Score.

* Especificidad.

* Balanced Accuracy.

* AUC-ROC.

* Tiempo de entrenamiento.

* Tiempo de predicción.

Generar una tabla general que permita comparar los algoritmos, configuraciones, estrategias de evaluación y plataformas utilizadas.

Responder:

1. ¿Qué plataforma obtuvo los mejores resultados de clasificación?

2. ¿Qué algoritmo presentó mayor estabilidad?

3. ¿Qué algoritmo presentó mayor sensibilidad al desbalance de clases?

4. ¿Existen diferencias entre las implementaciones de un mismo algoritmo?

5. ¿Qué plataforma permitió configurar una mayor cantidad de parámetros?

6. ¿Qué herramienta facilitó la interpretación de los resultados?

7. ¿Las diferencias observadas corresponden al algoritmo, a su implementación o a la plataforma?

Parte 7\. Minería de datos mediante regresión

Utilizar el conjunto de datos Wine Quality.

La variable objetivo será la calidad del vino.

Implementar los siguientes algoritmos o sus alternativas equivalentes:

* Regresión lineal.

* Regresión mediante árboles de decisión.

* Random Forest para regresión.

* Regresión mediante máquinas de soporte vectorial.

Para cada algoritmo:

1. Entrenar un modelo con parámetros predeterminados.

2. Identificar los parámetros que pueden modificarse.

3. Realizar una optimización de hiperparámetros.

4. Generar las predicciones correspondientes.

5. Comparar los valores reales y estimados.

6. Identificar las predicciones con mayor error.

7. Analizar la distribución de los residuos.

8. Identificar posibles problemas de sobreajuste.

9. Identificar las variables más relevantes, cuando el modelo lo permita.

10. Registrar los tiempos de entrenamiento y predicción.

Evaluar mediante las siguientes métricas:

* MAE.

* MSE.

* RMSE.

* Coeficiente de determinación R².

* Error absoluto máximo.

* Tiempo de entrenamiento.

* Tiempo de predicción.

Generar las siguientes visualizaciones:

* Valores reales contra valores predichos.

* Distribución de errores.

* Gráfica de residuos.

* Comparación del error entre algoritmos.

* Comparación del error entre plataformas.

Responder:

1. ¿Qué plataforma presentó el menor error de predicción?

2. ¿Qué algoritmo presentó mejores resultados?

3. ¿Qué variables están más relacionadas con la calidad del vino?

4. ¿La optimización de parámetros produjo mejoras significativas?

5. ¿Qué plataforma facilitó el análisis de los residuos?

6. ¿Qué diferencias existen entre las capacidades de regresión de las tres herramientas?

Parte 8\. Minería de datos mediante agrupamiento

Utilizar el conjunto de datos Wholesale Customers.

Implementar los siguientes algoritmos:

* K-Means.

* Agrupamiento jerárquico.

* DBSCAN.

Cuando algún algoritmo no se encuentre disponible, documentar la limitación e implementar una alternativa nativa, sin presentarla como si fuera el mismo algoritmo.

Para K-Means, experimentar con los siguientes valores de K:

* K \= 2\.

* K \= 3\.

* K \= 4\.

* K \= 5\.

* K \= 6\.

* K \= 8\.

* K \= 10\.

Para el agrupamiento jerárquico, experimentar con diferentes criterios de enlace disponibles.

Para DBSCAN, experimentar con al menos cinco configuraciones diferentes de sus parámetros.

Realizar los experimentos con datos originales y datos estandarizados.

Evaluar los agrupamientos mediante:

* Coeficiente de Silhouette.

* Índice de Davies-Bouldin.

* Índice de Calinski-Harabasz.

* Número de grupos identificados.

* Número de elementos por grupo.

* Número de elementos considerados ruido.

* Tiempo de ejecución.

* Estabilidad de los agrupamientos.

Cuando existan puntos identificados como ruido, especificar cómo fueron tratados en el cálculo de las métricas.

Generar las siguientes visualizaciones:

* Método del codo.

* Coeficiente de Silhouette.

* Dendrogramas.

* Representación bidimensional de los agrupamientos.

* Distribución de elementos por grupo.

* Comparación estadística entre grupos.

* Representación de centroides cuando corresponda.

Identificar la mejor configuración de agrupamiento para cada plataforma.

Para los grupos obtenidos:

1. Identificar sus características principales.

2. Identificar las variables que permiten diferenciarlos.

3. Generar perfiles representativos de clientes.

4. Identificar comportamientos de consumo.

5. Detectar grupos minoritarios.

6. Identificar patrones inesperados.

7. Proponer estrategias comerciales para cada segmento.

Responder:

1. ¿Qué plataforma permitió obtener agrupamientos más definidos?

2. ¿Qué algoritmo presentó mayor estabilidad?

3. ¿Cómo influyó la estandarización?

4. ¿Las tres plataformas generaron agrupamientos equivalentes?

5. ¿Qué diferencias existen en la configuración de los algoritmos?

6. ¿Qué herramienta facilitó la interpretación de los grupos?

Parte 9\. Minería de reglas de asociación

Utilizar el conjunto de datos Online Retail.

Realizar una preparación común de las transacciones:

1. Identificar las compras canceladas.

2. Identificar las devoluciones.

3. Eliminar transacciones inválidas.

4. Identificar los productos únicos.

5. Identificar las transacciones únicas.

6. Agrupar los productos por transacción.

7. Generar una representación de presencia o ausencia de productos.

8. Identificar los 20 productos más comprados.

9. Identificar los 20 productos menos comprados.

10. Analizar la cantidad de productos por transacción.

Implementar, cuando estén disponibles:

* Apriori.

* FP-Growth.

Para las herramientas que no dispongan directamente de estos algoritmos, utilizar sus procedimientos nativos de minería de asociaciones y documentar las diferencias.

Experimentar con los siguientes valores de soporte mínimo:

* 0.01.

* 0.03.

* 0.05.

* 0.10.

Experimentar con los siguientes valores de confianza mínima:

* 0.30.

* 0.50.

* 0.70.

* 0.90.

Realizar las 16 combinaciones de soporte y confianza para cada implementación disponible.

Evaluar los resultados considerando:

* Número de conjuntos frecuentes.

* Número de reglas generadas.

* Soporte.

* Confianza.

* Lift.

* Conviction.

* Leverage.

* Longitud del antecedente.

* Longitud del consecuente.

* Tiempo de procesamiento.

Seleccionar las 20 reglas más relevantes de cada plataforma.

Comparar las reglas obtenidas considerando:

1. Reglas idénticas entre plataformas.

2. Reglas exclusivas de cada plataforma.

3. Diferencias en los valores de soporte.

4. Diferencias en los valores de confianza.

5. Diferencias en los valores de Lift.

6. Reglas redundantes.

7. Reglas con utilidad comercial.

8. Reglas aparentemente relevantes pero con poca utilidad práctica.

Generar un grafo de relaciones entre productos a partir de las reglas descubiertas.

Proponer un sistema conceptual de recomendaciones de productos basado en las reglas de asociación obtenidas.

Parte 10\. Selección y reducción de características

Evaluar las capacidades de selección y reducción de dimensionalidad disponibles en las tres plataformas.

Implementar al menos tres de los siguientes métodos, según su disponibilidad:

* Information Gain.

* Chi-cuadrada.

* Selección basada en correlación.

* Selección mediante importancia de variables.

* Análisis de componentes principales.

* Selección hacia adelante.

* Eliminación hacia atrás.

Para el conjunto de datos de clasificación, generar los siguientes escenarios:

* Utilización del 100% de las características.

* Utilización del 75% de las características.

* Utilización del 50% de las características.

* Utilización del 25% de las características.

Cuando el número de atributos no permita obtener cantidades exactas, redondear al entero más cercano y documentarlo.

Entrenar nuevamente los dos mejores algoritmos de clasificación obtenidos en la parte correspondiente.

Comparar:

* Rendimiento predictivo.

* Tiempo de entrenamiento.

* Tiempo de predicción.

* Complejidad del modelo.

* Número de características utilizadas.

* Interpretabilidad.

Para el análisis de componentes principales, evaluar diferentes cantidades de componentes y analizar la varianza explicada.

Determinar si es posible reducir la dimensionalidad sin afectar considerablemente la calidad de los resultados.

Parte 11\. Evaluación del rendimiento computacional

Diseñar un experimento que permita analizar el comportamiento de las tres plataformas conforme aumenta el volumen de datos.

Utilizar subconjuntos de los conjuntos de datos disponibles con los siguientes tamaños:

* 1,000 registros.

* 5,000 registros.

* 10,000 registros.

* 25,000 registros.

* 50,000 registros.

* 100,000 registros.

* 250,000 registros.

Utilizar únicamente tamaños compatibles con el conjunto de datos seleccionado.

Para alcanzar los tamaños superiores, utilizar los registros de Online Retail o generar conjuntos de datos sintéticos independientes, conservando una estructura de variables común.

Los datos sintéticos empleados para evaluar escalabilidad no deberán mezclarse con los utilizados para evaluar la calidad predictiva.

Evaluar el rendimiento de:

1. Importación de datos.

2. Estadística descriptiva.

3. Normalización.

4. Selección de características.

5. Entrenamiento de modelos.

6. Generación de predicciones.

7. Agrupamiento.

8. Minería de reglas de asociación.

9. Exportación de resultados.

Registrar:

* Tiempo de ejecución.

* Consumo de memoria RAM, cuando sea medible.

* Utilización del procesador, cuando sea medible.

* Tamaño de los archivos generados.

* Tiempo de respuesta de la interfaz.

* Errores durante la ejecución.

* Interrupciones de procesos.

* Restricciones de licenciamiento.

* Capacidad máxima observada.

Cada experimento deberá ejecutarse al menos tres veces, reportando la media, mediana y desviación estándar de los tiempos.

Generar gráficas que permitan observar la relación entre el volumen de datos y el tiempo de procesamiento.

Para las herramientas instaladas localmente, utilizar el mismo equipo de cómputo.

En caso de utilizar SAS mediante servicios en la nube, registrar por separado el tiempo de carga de datos y el tiempo de procesamiento reportado por la plataforma.

No comparar directamente el consumo local de memoria RAM o procesador con el consumo de servidores remotos, salvo que se disponga de mediciones equivalentes.

Parte 12\. Evaluación de la reproducibilidad

Seleccionar el mejor modelo de clasificación de cada plataforma.

Realizar los siguientes experimentos:

1. Ejecutar cinco veces el modelo utilizando la misma semilla aleatoria.

2. Ejecutar cinco veces el modelo utilizando diferentes semillas aleatorias.

3. Comparar los resultados obtenidos.

4. Identificar diferencias en las predicciones.

5. Calcular la media y desviación estándar de las métricas.

6. Identificar los parámetros que afectan la reproducibilidad.

7. Guardar el proyecto correspondiente.

8. Cerrar completamente la herramienta.

9. Recuperar el proyecto y ejecutar nuevamente el proceso.

10. Verificar si los resultados pueden reproducirse.

Cuando una herramienta no permita configurar directamente la semilla aleatoria, documentar esta limitación.

Determinar qué plataforma ofrece mejores mecanismos para reproducir experimentos de minería de datos.

Parte 13\. Evaluación de robustez

Seleccionar el mejor algoritmo de clasificación que se encuentre disponible en las tres plataformas.

Generar escenarios controlados mediante modificaciones al conjunto de entrenamiento.

Escenario 1\. Valores faltantes.

Introducir aleatoriamente valores faltantes en el 5%, 10%, 20% y 30% de las celdas correspondientes a las variables predictoras.

Escenario 2\. Ruido.

Introducir ruido controlado en variables numéricas utilizando diferentes niveles de intensidad.

Escenario 3\. Desbalance de clases.

Generar conjuntos de entrenamiento con las siguientes proporciones:

* 50:50.

* 70:30.

* 90:10.

* 95:5.

Escenario 4\. Reducción de registros.

Utilizar las siguientes proporciones del conjunto de entrenamiento:

* 100%.

* 75%.

* 50%.

* 25%.

* 10%.

Escenario 5\. Variables irrelevantes.

Agregar variables aleatorias que no tengan una relación intencional con la variable objetivo.

Generar escenarios con:

* 5 variables irrelevantes.

* 10 variables irrelevantes.

* 20 variables irrelevantes.

Los conjuntos modificados deberán ser exactamente iguales para las tres plataformas.

El conjunto de pruebas deberá permanecer fijo y sin alteraciones.

Evaluar el impacto de cada escenario sobre:

* Accuracy.

* Precision.

* Recall.

* F1-Score.

* Balanced Accuracy.

* Tiempo de entrenamiento.

* Estabilidad de los resultados.

Determinar qué herramienta y qué implementación presentan mayor resistencia ante problemas de calidad de datos.

Parte 14\. Comparación de visualizaciones

Evaluar las capacidades de visualización de las tres plataformas.

Intentar generar de manera nativa los siguientes tipos de gráficas:

1. Histograma.

2. Diagrama de caja.

3. Gráfica de dispersión.

4. Gráfica de barras.

5. Gráfica de densidad.

6. Matriz de correlación.

7. Mapa de calor.

8. Matriz de confusión.

9. Curva ROC.

10. Curva Precision-Recall.

11. Árbol de decisión.

12. Dendrograma.

13. Representación de agrupamientos.

14. Importancia de variables.

15. Distribución de residuos.

16. Gráfica de valores reales contra predichos.

17. Gráfica de reglas de asociación.

18. Grafo de relaciones entre productos.

Para cada visualización, evaluar:

* Disponibilidad.

* Facilidad de generación.

* Calidad visual.

* Capacidad de personalización.

* Interactividad.

* Claridad de los resultados.

* Facilidad de interpretación.

* Formatos de exportación.

Clasificar cada visualización como:

* Disponible de forma nativa.

* Disponible mediante extensiones.

* Disponible mediante programación adicional.

* No disponible.

Las visualizaciones externas generadas con Python podrán utilizarse como complemento, pero no deberán contabilizarse como funcionalidades propias de las plataformas.

Parte 15\. Evaluación de automatización

Construir un flujo de trabajo completo en cada herramienta.

El flujo deberá incluir:

1. Importación de datos.

2. Validación de datos.

3. Limpieza.

4. Tratamiento de valores faltantes.

5. Transformación de variables.

6. Selección de características.

7. División de datos.

8. Entrenamiento del modelo.

9. Evaluación.

10. Generación de predicciones.

11. Exportación de resultados.

El objetivo será ejecutar nuevamente el proceso completo utilizando un conjunto de datos compatible, sin necesidad de configurar manualmente cada etapa.

Comparar:

* Número de pasos requeridos.

* Cantidad de código necesario.

* Facilidad de modificación.

* Facilidad de reutilización.

* Capacidad de parametrización.

* Detección y manejo de errores.

* Facilidad de mantenimiento.

* Documentación del flujo.

* Posibilidad de compartir el proceso.

* Capacidad de ejecución automatizada.

Entregar los flujos de trabajo y archivos necesarios para reproducir los procesos.

Parte 16\. Evaluación de usabilidad

Cada integrante del equipo deberá utilizar las tres plataformas.

Realizar una evaluación individual considerando los siguientes criterios:

1. Facilidad de instalación.

2. Facilidad de configuración.

3. Facilidad de aprendizaje.

4. Facilidad de importación de datos.

5. Claridad de la interfaz.

6. Organización de funcionalidades.

7. Facilidad de preprocesamiento.

8. Facilidad de entrenamiento.

9. Facilidad de evaluación.

10. Facilidad de visualización.

11. Facilidad de interpretación.

12. Calidad de la documentación.

13. Facilidad de resolución de errores.

14. Capacidad de personalización.

15. Facilidad de automatización.

16. Facilidad de exportación.

17. Facilidad de compartir proyectos.

18. Flexibilidad de la herramienta.

19. Productividad.

20. Satisfacción general.

Utilizar una escala del 1 al 5:

* 1: Muy deficiente.

* 2: Deficiente.

* 3: Aceptable.

* 4: Bueno.

* 5: Excelente.

Calcular el promedio y la desviación estándar de las evaluaciones realizadas por los integrantes.

Complementar la evaluación subjetiva con mediciones objetivas, tales como el tiempo requerido para completar una tarea, el número de errores cometidos y la cantidad de pasos necesarios.

Parte 17\. Comparación estadística de resultados

Utilizar los resultados experimentales obtenidos para determinar si las diferencias entre las plataformas son relevantes.

Realizar:

1. Cálculo de medias.

2. Cálculo de medianas.

3. Cálculo de desviaciones estándar.

4. Cálculo de coeficientes de variación.

5. Construcción de intervalos de confianza.

6. Análisis de distribuciones.

7. Identificación de valores atípicos.

8. Comparación de tiempos de ejecución.

9. Comparación de métricas predictivas.

10. Comparación de estabilidad.

Aplicar métodos estadísticos apropiados, considerando:

* Pruebas de normalidad.

* Pruebas para muestras relacionadas.

* Prueba de Friedman, cuando se disponga de bloques experimentales independientes y comparables.

* Pruebas de Wilcoxon para comparaciones por pares.

* Corrección por comparaciones múltiples.

* Cálculo del tamaño del efecto.

Justificar la selección de los métodos estadísticos.

No considerar las particiones de una misma validación cruzada como observaciones completamente independientes.

Cuando no exista una cantidad suficiente de observaciones independientes, presentar el análisis como descriptivo y explicar sus limitaciones.

Determinar si las diferencias observadas entre las herramientas son estadísticamente significativas y si presentan relevancia práctica.

Parte 18\. Evaluación mediante casos desconocidos

El profesor proporcionará un conjunto de registros desconocidos para evaluar los modelos generados.

Los casos corresponderán a problemas de:

* Clasificación.

* Regresión.

* Agrupamiento.

* Recomendación de productos.

Cada equipo deberá procesar los casos utilizando las tres plataformas.

Para cada caso, entregar:

1. Resultado obtenido mediante WEKA.

2. Resultado obtenido mediante SAS.

3. Resultado obtenido mediante RapidMiner.

4. Algoritmo utilizado.

5. Configuración del modelo.

6. Tiempo de procesamiento.

7. Nivel de confianza, cuando corresponda.

8. Explicación del resultado.

9. Diferencias entre plataformas.

10. Justificación de cuál resultado consideran más adecuado.

En los casos de agrupamiento, los registros deberán asignarse mediante el modelo previamente entrenado, cuando el algoritmo disponga de un mecanismo de asignación de nuevos registros.

En los casos de reglas de asociación, deberán generar recomendaciones empleando exclusivamente las reglas previamente descubiertas.

Los modelos no podrán entrenarse nuevamente utilizando los casos proporcionados por el profesor.

Parte 19\. Matriz de decisión multicriterio

Construir una matriz de evaluación que permita determinar qué plataforma resulta más conveniente considerando diferentes necesidades.

Utilizar los siguientes criterios y ponderaciones:

| Criterio | Ponderación |
| ----- | ----- |
| Rendimiento en clasificación | 10% |
| Rendimiento en regresión | 10% |
| Calidad de agrupamiento | 10% |
| Minería de reglas de asociación | 10% |
| Rendimiento computacional | 10% |
| Preprocesamiento de datos | 8% |
| Visualización | 8% |
| Facilidad de uso | 8% |
| Automatización | 6% |
| Escalabilidad | 6% |
| Reproducibilidad | 5% |
| Costos y licenciamiento | 5% |
| Documentación y soporte | 4% |
| Total | 100% |

Normalizar los resultados utilizando una escala común de 0 a 100\.

Justificar el procedimiento de normalización utilizado.

Considerar que algunos criterios deben maximizarse, mientras que otros, como el tiempo de ejecución y los costos, deben minimizarse.

Calcular una puntuación global para cada plataforma.

Generar adicionalmente matrices de decisión para los siguientes escenarios:

* Estudiante universitario.

* Investigador científico.

* Científico de datos.

* Analista de negocios.

* Pequeña empresa.

* Institución financiera.

* Empresa con grandes volúmenes de información.

* Organización con presupuesto limitado.

* Usuario sin conocimientos de programación.

* Organización que requiere automatización de procesos.

Modificar las ponderaciones según las necesidades de cada escenario y justificar los cambios.

Realizar un análisis de sensibilidad para determinar si pequeñas modificaciones en las ponderaciones cambian la herramienta seleccionada.

Parte 20\. Extracción de conocimiento

Independientemente de la plataforma que obtenga los mejores resultados, el equipo deberá demostrar su capacidad para descubrir conocimiento mediante las técnicas implementadas.

Presentar como mínimo:

1. Diez patrones relevantes de clasificación.

2. Diez hallazgos relacionados con la regresión.

3. Cinco perfiles o segmentos de clientes.

4. Veinte reglas de asociación relevantes.

5. Cinco variables con alta relevancia predictiva.

6. Cinco patrones inesperados.

7. Cinco limitaciones encontradas en los modelos.

8. Diez propuestas de aplicación del conocimiento obtenido.

Cada hallazgo deberá incluir:

* Conjunto de datos utilizado.

* Plataforma utilizada.

* Algoritmo utilizado.

* Descripción del hallazgo.

* Evidencia experimental.

* Interpretación.

* Posible aplicación.

* Limitaciones.

Identificar qué plataforma facilitó en mayor medida la transformación de los datos en conocimiento útil.

Parte 21\. Elaboración de un sistema de apoyo para la selección de herramientas

Diseñar e implementar un sistema sencillo que recomiende una plataforma de minería de datos dependiendo de las necesidades del usuario.

El sistema deberá considerar como entradas:

1. Tipo de problema de minería de datos.

2. Cantidad de registros.

3. Cantidad de atributos.

4. Tipo de variables.

5. Presupuesto disponible.

6. Nivel de experiencia del usuario.

7. Conocimientos de programación.

8. Necesidad de visualizaciones.

9. Necesidad de automatización.

10. Recursos computacionales disponibles.

11. Necesidad de interpretar los modelos.

12. Necesidad de reproducir experimentos.

13. Necesidad de exportar modelos.

14. Tiempo disponible para desarrollar el proyecto.

15. Importancia de la escalabilidad.

El sistema deberá generar:

* Plataforma recomendada.

* Puntuación de cada plataforma.

* Justificación de la recomendación.

* Ventajas de la plataforma seleccionada.

* Posibles limitaciones.

* Segunda mejor alternativa.

El sistema podrá implementarse mediante Python, una aplicación web, una hoja de cálculo interactiva o alguna de las plataformas estudiadas.

La recomendación deberá estar sustentada en los resultados de la matriz multicriterio y en la evidencia experimental obtenida durante la práctica.

Evaluar el sistema mediante al menos 10 escenarios diferentes.

Parte 22\. Conclusiones generales

Responder las siguientes preguntas:

1. ¿Cuál es la plataforma más completa para realizar minería de datos?

2. ¿Cuál es la más adecuada para estudiantes?

3. ¿Cuál presenta mayores capacidades empresariales?

4. ¿Cuál presenta mayor facilidad de aprendizaje?

5. ¿Cuál ofrece mejores herramientas de visualización?

6. ¿Cuál presenta mejores mecanismos de automatización?

7. ¿Cuál permite configurar una mayor cantidad de parámetros?

8. ¿Cuál presentó mejores tiempos de procesamiento?

9. ¿Cuál presentó mayor estabilidad experimental?

10. ¿Cuál ofrece mejores capacidades de preprocesamiento?

11. ¿Cuál presenta mejores mecanismos de reproducibilidad?

12. ¿Existen diferencias relevantes entre las implementaciones de los algoritmos?

13. ¿Qué importancia tiene la configuración de hiperparámetros?

14. ¿Qué impacto tiene la calidad de los datos sobre las herramientas?

15. ¿Una herramienta comercial necesariamente ofrece mejores resultados que una herramienta de código abierto?

16. ¿Es posible determinar una plataforma universalmente superior?

17. ¿Qué factores deben considerarse antes de seleccionar una herramienta?

18. ¿Qué ventajas presenta utilizar plataformas especializadas frente a desarrollar soluciones directamente en Python?

19. ¿En qué escenarios sería preferible utilizar Python?

20. ¿Qué plataforma utilizarían para desarrollar un proyecto profesional y por qué?

21. ¿Qué plataforma facilitó más la extracción de conocimiento?

22. ¿Qué limitaciones presenta el estudio experimental realizado?

23. ¿Cómo podría mejorarse la metodología de comparación?

24. ¿Qué funcionalidades les gustaría incorporar a cada plataforma?

25. ¿Qué conocimientos adquirieron durante el desarrollo de la práctica?

Parte 23\. Presentación y defensa de resultados

Cada equipo deberá realizar una presentación de máximo 25 minutos, seguida de una sesión de preguntas.

La presentación deberá incluir:

1. Descripción general de las herramientas.

2. Metodología experimental.

3. Conjuntos de datos utilizados.

4. Configuración del entorno de trabajo.

5. Resultados de clasificación.

6. Resultados de regresión.

7. Resultados de agrupamiento.

8. Resultados de reglas de asociación.

9. Resultados de rendimiento computacional.

10. Resultados de robustez.

11. Comparación estadística.

12. Evaluación de usabilidad.

13. Matriz de decisión multicriterio.

14. Principales hallazgos.

15. Demostración del sistema de recomendación.

16. Conclusiones.

Todos los integrantes deberán participar en la presentación y demostrar conocimiento de las tres plataformas.

El profesor podrá solicitar la ejecución en tiempo real de cualquiera de los experimentos realizados.

Entregables

1. Reporte técnico en formato PDF.

2. Manual de instalación y configuración de las tres plataformas.

3. Manual básico de operación de las tres plataformas.

4. Archivos de los proyectos desarrollados en WEKA.

5. Programas y archivos desarrollados en SAS.

6. Procesos desarrollados en RapidMiner.

7. Conjuntos de datos originales.

8. Conjuntos de datos preprocesados.

9. Archivos correspondientes a las particiones experimentales.

10. Resultados de las configuraciones experimentales.

11. Tablas comparativas de clasificación.

12. Tablas comparativas de regresión.

13. Tablas comparativas de agrupamiento.

14. Tablas comparativas de reglas de asociación.

15. Resultados de selección de características.

16. Resultados de rendimiento computacional.

17. Resultados de los experimentos de robustez.

18. Resultados del análisis estadístico.

19. Matriz de evaluación de usabilidad.

20. Matriz de decisión multicriterio.

21. Visualizaciones generadas.

22. Evidencias de ejecución.

23. Sistema de recomendación de plataformas.

24. Código fuente complementario.

25. Resultados de los casos desconocidos.

26. Presentación para la exposición.

27. Conclusiones individuales.

28. Conclusiones generales del equipo.

29. Bitácora de actividades por integrante.

30. Archivo README con las instrucciones para reproducir los experimentos.

Estructura del reporte técnico

1. Portada.

2. Índice.

3. Resumen.

4. Introducción.

5. Planteamiento del problema.

6. Objetivo general.

7. Objetivos específicos.

8. Marco teórico.

9. Descripción de las plataformas.

10. Metodología experimental.

11. Descripción de los conjuntos de datos.

12. Preprocesamiento.

13. Experimentos de clasificación.

14. Experimentos de regresión.

15. Experimentos de agrupamiento.

16. Experimentos de reglas de asociación.

17. Selección de características.

18. Evaluación computacional.

19. Evaluación de robustez.

20. Evaluación de reproducibilidad.

21. Evaluación de usabilidad.

22. Comparación estadística.

23. Matriz de decisión multicriterio.

24. Sistema de recomendación.

25. Extracción de conocimiento.

26. Discusión de resultados.

27. Limitaciones.

28. Conclusiones.

29. Referencias bibliográficas.

30. Anexos.

Rúbrica de evaluación

| Criterio | Valor |
| ----- | ----- |
| Investigación y configuración de plataformas | 4% |
| Importación y preprocesamiento | 6% |
| Experimentación con clasificación | 10% |
| Experimentación con regresión | 8% |
| Experimentación con agrupamiento | 8% |
| Minería de reglas de asociación | 8% |
| Selección de características | 4% |
| Rendimiento computacional | 6% |
| Reproducibilidad y robustez | 6% |
| Visualización y automatización | 4% |
| Evaluación de usabilidad | 3% |
| Comparación estadística | 5% |
| Evaluación con casos desconocidos | 5% |
| Matriz de decisión multicriterio | 5% |
| Extracción de conocimiento | 8% |
| Sistema de recomendación de plataformas | 5% |
| Documentación y presentación | 5% |
| Total | 100% |

Consideraciones adicionales

* Es obligatorio utilizar las tres plataformas.

* No se permitirá que cada integrante trabaje exclusivamente con una plataforma.

* Todos los integrantes deberán demostrar conocimientos sobre WEKA, SAS y RapidMiner.

* Los resultados deberán obtenerse mediante experimentación real.

* No se aceptarán resultados inventados o copiados de investigaciones externas.

* Las capturas de pantalla deberán corresponder a las ejecuciones realizadas por el equipo.

* Los conjuntos de datos deberán ser equivalentes en las tres plataformas.

* Las configuraciones experimentales deberán estar documentadas.

* Las semillas aleatorias deberán registrarse cuando las plataformas lo permitan.

* Las diferencias entre implementaciones deberán justificarse.

* No se permitirá sustituir completamente una plataforma por Python.

* Las funcionalidades no disponibles deberán documentarse mediante evidencia y podrán abordarse con alternativas nativas previamente justificadas.

* Las restricciones de licenciamiento no deberán confundirse con deficiencias de los algoritmos.

* Las diferencias de infraestructura deberán considerarse al interpretar el rendimiento computacional.

* No se evaluará exclusivamente la cantidad de experimentos realizados, sino también su calidad, reproducibilidad, interpretación y utilidad.

* La selección de la mejor plataforma deberá sustentarse en evidencia experimental y no únicamente en las preferencias personales de los integrantes.

* No será obligatorio adquirir licencias comerciales. Los equipos deberán verificar el acceso a las funcionalidades antes de iniciar la experimentación.

El propósito principal de esta práctica será demostrar que la selección de una herramienta de minería de datos constituye un problema de toma de decisiones que debe considerar múltiples factores técnicos, económicos, computacionales y humanos.

La práctica deberá permitir que los estudiantes no solamente aprendan a utilizar diferentes plataformas, sino que desarrollen la capacidad de evaluar tecnologías, diseñar experimentos comparativos, interpretar resultados y seleccionar soluciones adecuadas para problemas reales de minería de datos.

