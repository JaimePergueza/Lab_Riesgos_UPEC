# Descripción técnica del simulador de prevención de riesgos laborales UPEC

**Revisión del proyecto:** 3 de octubre de 2026. Unreal Engine 5.7.

Este documento describe la implementación encontrada en los Blueprints, widgets, instancias del nivel, archivos C++ y configuración del proyecto abierto. La revisión fue de lectura: no se modificaron Blueprints ni se ejecutó una prueba completa de todos los recorridos en Play. Los comportamientos se describen según sus conexiones actuales. La modalidad y el equipo utilizados por los participantes de la tesis quedan por confirmar.

## 1. Organización de la experiencia y transición entre mapas

La experiencia utiliza dos mapas principales. `/Game/FirstPerson/Menus/MenuPrincipal` presenta el lobby o menú de entrada, con video y botones. `/Game/Maps/Lab_Despues` contiene el laboratorio con las medidas de seguridad y las actividades. Otros mapas del proyecto, como la escena base y el laboratorio sin medidas, no deben confundirse con estos dos mapas del recorrido descrito.

La interfaz `WP_MenuPrincipal` abre el recurso de video mediante `MP_VideoPrinci`, reproduce el contenido y coloca el foco en el botón de inicio. El usuario puede utilizar los botones de la interfaz; también existe tratamiento de la tecla Enter para iniciar desde el menú.

Al iniciar, la secuencia observada es: crear `WB_PantallaCarga`, añadirlo a la pantalla, esperar tres segundos y ejecutar `Open Level` hacia `Lab_Despues`. La pantalla incluye el texto «Cargando...» y un indicador circular animado. Después se configura la entrada para el juego y se oculta el cursor.

El usuario explicó que la separación se hizo para facilitar la carga del laboratorio. Técnicamente, el grafo revisado acredita una transición con pantalla de carga. No se identificó un mecanismo explícito de precarga asíncrona, como una llamada independiente a carga asíncrona de recursos o streaming de niveles. El intervalo de tres segundos, por sí solo, no demuestra que el segundo mapa se esté precargando en paralelo. Tampoco existe en ese widget un porcentaje de progreso vinculado al estado real de carga.

**Redacción sugerida:** «La experiencia se organiza en un mapa de presentación y un mapa de simulación. Al seleccionar el inicio se muestra una pantalla de carga antes de abrir el laboratorio, proporcionando una transición visual entre ambos entornos».

```mermaid
flowchart TD
    A[Inicio de la aplicación] --> B[Mapa MenuPrincipal]
    B --> C[Video y botones de inicio y salida]
    C --> D{Seleccionar inicio}
    D --> E[Mostrar WB_PantallaCarga]
    E --> F[Espera configurada de 3 segundos]
    F --> G[Open Level: Lab_Despues]
    G --> H[Bienvenida e instrucciones]
    H --> I[Colocación de EPP]
    I --> J[Preparación de medios y riesgo térmico]
    J --> K[Incidente y limpieza del derrame]
    K --> L[Traslado y selección del contenedor]
    L --> M[Mensaje de finalización]
```

## 2. Blueprints y C++

La lógica de las actividades está implementada principalmente con **Blueprints**. El personaje `BP_FirstPersonCharacter` concentra la detección de objetos, las acciones de recogida y colocación, los estados del recorrido, los contadores y numerosas llamadas a las interfaces. Los actores del entorno contienen lógica específica: puertas, objetos de EPP, estación de derrames, pinza, recipientes, guías y zonas de llegada. Las interfaces están construidas con UMG y Widget Blueprints.

La progresión utiliza variables booleanas y contadores. Por ejemplo, `TieneEPPs` identifica la finalización del equipamiento; `EPP_Contador` comprueba el orden; `bPinzaTomada` permite recoger vidrio; `FragmentosRecogidos` controla los fragmentos depositados; y las variables de transporte indican si se está llevando un matraz, un tacho o un objeto de limpieza. Los nodos de decisión impiden ejecutar acciones antes de cumplir los pasos anteriores.

El proyecto también contiene C++ propio en `Source/Lab_Riesgos_UPEC/LabVRRuntime.h/.cpp` y `LabVRGameViewportClient.h/.cpp`. Estos archivos adaptan la experiencia a un visor: seguimiento de la cabeza, locomoción con mandos, giro por incrementos, traducción de acciones de los controles y presentación/interacción con UMG en VR. La lógica de los ejercicios continúa utilizando los Blueprints existentes.

El modo de juego utiliza `BP_PlayerHybridVR`, que hereda de `BP_FirstPersonCharacter`. Por ello, la respuesta más precisa es: **la lógica educativa y las interacciones se desarrollaron principalmente con Blueprints, complementados con C++ para la adaptación de la experiencia a VR y sus interfaces**. La presencia de una carpeta Source heredada de una plantilla no habría sido prueba suficiente por sí sola; aquí sí existen archivos C++ con esa función concreta.

## 3. Controles e interacción

| Acción | Control de escritorio comprobado | Observación |
|---|---|---|
| Desplazamiento | W, A, S, D; también flechas | Acciones de movimiento de Enhanced Input. |
| Orientación de la vista | Ratón | Acción de mirada mediante Mouse2D. |
| Puertas y apertura de la estación de respuesta | E | Acción `IA_Interactuar`. |
| Tomar, recoger, colocar o depositar objetos | R | Acción `IA_Recoger`, su resultado depende del objeto y del estado de la actividad. |
| Pausa | Escape o P | Acción `IA_Pausa`. |
| Botones de las interfaces | Clic; Enter en interfaces con tratamiento de teclado | No todos los widgets deben suponerse idénticos. |

No se encontró una asignación de Shift ni una lógica activa de carrera que justifique afirmar «Shift para correr». Existe una asignación de salto a espacio en los recursos de entrada, pero no se verificó una conexión activa de esa acción de teclado en el grafo principal del personaje; por ello no se incluye como función de uso confirmada.

En VR, el C++ incorpora movimiento con el joystick izquierdo, orientado respecto a la cabeza, y giro de 30 grados con el joystick derecho. Los controles se traducen a las acciones existentes: el gatillo derecho o el botón A ejecutan la interacción equivalente a E; el agarre derecho ejecuta la acción equivalente a R; y los botones configurados para pausa ejecutan la acción correspondiente. En interfaces modales, los gatillos pueden accionar el puntero de la interfaz. Esto describe la implementación, no acredita que los participantes utilizaran ese equipo ni una manipulación física libre de todos los objetos.

La selección de objetos usa un trazado desde la cámara, en la dirección de la mirada, con alcance de 300 cm. El resultado se combina con el tipo de actor, el componente alcanzado y el estado del ejercicio. Se muestran indicaciones contextuales y se aplica un material de resaltado a los componentes del actor seleccionado. No se determinó aquí el color exacto de ese material.

Los objetos transportados se vinculan a puntos de sujeción del personaje asociados a la cámara, como `VasoCarryPoint`, `ToolCarryPoint`, `PinzaCarryPoint` y `ToallaCarryPoint`. El usuario ve el objeto en posición de transporte mientras el sistema conserva su referencia para colocarlo después.

## 4. Escenario de equipos de protección personal

### Secuencia del usuario

1. Recibe la bienvenida y las instrucciones de la actividad. La interfaz explica que debe colocarse los EPP en el orden indicado antes de ingresar al laboratorio.
2. Dirige la mirada al objeto. La interfaz contextual indica la acción de recogida con **R**.
3. Toma los elementos en este orden actual: **bata, gorro, mascarilla, gafas de protección y guantes de nitrilo**. Sus índices son 0, 1, 2, 3 y 4.
4. Cada elección se compara con el contador de progreso. Si el elemento corresponde al siguiente paso, se reproduce la interacción, aparece la representación visual del objeto y se retira el actor tomado del lugar original.
5. La lista de comprobación marca la colocación y el contador avanza. Los cambios visuales del personaje acompañan el equipamiento.
6. Al completar los cinco elementos, la secuencia activa `TieneEPPs` y muestra la finalización de esta fase. La puerta que exige EPP ya puede autorizar el acceso.

La lista muestra: «Bata colocada ✓», «Gorro colocado ✓», «Mascarilla colocada ✓», «Gafas de protección colocadas ✓» y «Guantes de nitrilo colocados ✓».

### Respuesta ante un error

Si se elige un EPP fuera del orden esperado, no avanza la secuencia. Se muestra «Orden Incorrecto» con el recurso de fondo rojo `CuadroTextoRojo` y se reproduce un sonido de error. La función de rechazo activa el estado de la representación visual de la mano; su duración configurada es 1,44 segundos. Esto coincide con la animación de la mano que hace «NO», indicada por el usuario.

La recogida correcta utiliza un sonido de toma de objetos. El rechazo reutiliza el recurso sonoro denominado `ErrorDeTacho`; su nombre interno no limita su uso a la escena de residuos.

```mermaid
flowchart TD
    A[Leer instrucciones de EPP] --> B[Mirar un elemento y pulsar R]
    B --> C{Índice del elemento igual al contador}
    C -- No --> D[Mensaje rojo: Orden Incorrecto]
    D --> E[Sonido de error y gesto de rechazo]
    E --> B
    C -- Sí --> F[Representación de recogida y actualización visual]
    F --> G[Marcar elemento y aumentar contador]
    G --> H{Cinco EPP completados}
    H -- No --> B
    H -- Sí --> I[TieneEPPs verdadero]
    I --> J[Finalizar fase y permitir acceso condicionado]
```

## 5. Puertas: acceso condicionado y acceso normal

Existen **dos modalidades funcionales**: una exige EPP y la otra permite abrir sin esa verificación. Esto no significa que el proyecto tenga solamente dos actores o dos assets de puerta. La clase `BP_PuertaInteriorAuto` utiliza `RequiereEPPs` para configurar el comportamiento por instancia; también existen la puerta principal y una clase derivada para la puerta final.

En las instancias revisadas de `Lab_Despues`, una de las puertas interiores tenía `RequiereEPPs=true`; las otras instancias revisadas no exigían esa condición.

### Funcionamiento compartido

Cuando el usuario entra en el volumen de interacción, se habilita la entrada de la puerta y aparece el mensaje `Abrir puerta "E"`. Al pulsar E, se realiza la decisión de acceso. Si se autoriza, se retira el mensaje y se ejecuta el gesto de interacción de la mano izquierda. Existe una espera de 0,33 segundos antes de activar la apertura, para coordinarla con la animación.

La apertura utiliza la Timeline `AnimacionPuerta`. Su salida alimenta un `Lerp` que modifica el giro de un componente de la puerta. En la clase auditada, los valores de referencia eran aproximadamente 1 grado para cerrado y −100 grados para abierto. La espera de 0,33 segundos **no es** la duración completa de la apertura; esa duración no se determinó en esta revisión.

El cierre es automático al salir del volumen denominado `Texto`: el estado abierto se desactiva y la Timeline se reproduce en sentido inverso. No se encontró un temporizador de permanencia abierta que permita afirmar «se cierra después de X segundos». El disparador observado es la salida del volumen.

### Puerta que exige EPP

Después de pulsar E, comprueba `RequiereEPPs`; cuando es verdadero, consulta `TieneEPPs` en el personaje. Si falta completar el equipamiento, muestra `WB_AlertaEPP`, conserva el acceso bloqueado y espera un nuevo intento.

La alerta tiene un fondo rojo, el título «Alerta» y el mensaje «Primero debe colocarse el equipo de EPP». Se añade por encima de otras interfaces y se retira después de tres segundos. Cuando el personaje ya tiene los EPP completos, se ejecuta la apertura normal.

```mermaid
flowchart TD
    A[Usuario entra en zona de interacción] --> B[Habilitar entrada y mostrar Abrir puerta E]
    B --> C[Usuario pulsa E]
    C --> D{TieneEPPs}
    D -- No --> E[Mantener puerta cerrada]
    E --> F[Mostrar alerta roja durante 3 segundos]
    F --> G[Completar EPP y volver a intentar]
    G --> C
    D -- Sí --> H[Quitar mensaje y ejecutar gesto de apertura]
    H --> I[Esperar 0,33 segundos]
    I --> J[Timeline hacia delante y Lerp de rotación]
    J --> K[Puerta abierta]
    K --> L[Salida del volumen Texto]
    L --> M[Timeline en reversa]
    M --> N[Puerta cerrada]
```

### Puerta sin verificación

Con `RequiereEPPs=false`, la acción E conduce directamente a la secuencia de apertura. Comparte la animación y el cierre por salida del volumen.

```mermaid
flowchart TD
    A[Usuario entra en zona de interacción] --> B[Mostrar Abrir puerta E]
    B --> C[Usuario pulsa E]
    C --> D[Quitar mensaje y ejecutar gesto de apertura]
    D --> E[Esperar 0,33 segundos]
    E --> F[Timeline hacia delante y Lerp de rotación]
    F --> G[Puerta abierta]
    G --> H[Salida del volumen Texto]
    H --> I[Timeline en reversa]
    I --> J[Puerta cerrada]
```

Un detalle de interpretación: en el grafo interior, el sonido de la puerta se activa antes de la comprobación de EPP. Por tanto, oír ese sonido no basta para identificar una apertura autorizada; debe observarse el movimiento y la respuesta visual.

## 6. Escenario de riesgo térmico y preparación de medios

La actividad se sitúa en el área de preparación de medios. La introducción presenta un matraz sobre la cocineta y solicita trasladarlo al autoclave. Al comenzar se activa el estado de líquido hirviendo y su sonido ambiental en bucle.

### Secuencia del usuario

1. Lee o escucha las instrucciones del área.
2. Toma los **guantes térmicos con R**. Estos pertenecen a la tarea térmica y son distintos de los guantes de nitrilo de la fase de EPP.
3. Apaga la cocineta o fuente de calor mediante la interacción correspondiente con **R**. Se registra el apagado y se detiene el efecto sonoro de ebullición.
4. Toma el matraz con **R**, una vez cumplidas las condiciones. El matraz se vincula al punto de transporte del personaje y se desactiva su simulación física durante el traslado.
5. Lo lleva hasta el autoclave.
6. Mirando el destino, pulsa **R** para colocarlo. El actor se separa del punto de transporte y se ubica en la posición configurada del autoclave.

La lista marca «Guantes colocados ✓», «Cocineta apagada ✓», «Matraz tomado ✓» y «Matraz colocado correctamente ✓».

Si se intenta manipular el matraz sin los guantes térmicos, aparece «Antes de manipular el matraz, colócate los guantes térmicos». Si no se ha apagado la fuente, aparece «Primero debes apagar la fuente de calor». La colocación del matraz queda condicionada a estas variables; los mensajes de estas comprobaciones se retiran tras cinco segundos.

Al terminar, la experiencia utiliza un sonido de vidrio roto y un video del incidente para enlazar con la limpieza. El video se reproduce mediante un Media Player; al finalizar se retira la interfaz y se muestra la continuación hacia el incidente. Esta es una transición controlada por la secuencia, por lo que no debe describirse como una rotura física espontánea provocada necesariamente por el traslado del usuario.

```mermaid
flowchart TD
    A[Instrucciones y sonido de ebullición] --> B[Tomar guantes térmicos con R]
    B --> C[Apagar cocineta con R]
    C --> D[Intentar tomar matraz con R]
    D --> E{Guantes y fuente apagada}
    E -- No --> F[Mostrar requisito pendiente]
    F --> D
    E -- Sí --> G[Transportar matraz]
    G --> H[Colocar en autoclave con R]
    H --> I[Completar lista de comprobación]
    I --> J[Sonido y video del incidente]
    J --> K[Orientación hacia la limpieza]
```

## 7. Escenario de derrame y limpieza

La introducción indica que se encontró un matraz roto con líquido derramado. El ejercicio impone una secuencia de preparación, recogida de vidrio y tratamiento del líquido.

### Delimitación y preparación

1. El usuario recibe las instrucciones al llegar a la zona del incidente.
2. Abre la estación de respuesta a derrames con **E**.
3. Toma y coloca los letreros con **R** en los puntos previstos. El contador exige **dos letreros** para completar la delimitación.
4. Toma el tacho para cortopunzantes y lo coloca junto a la zona en el destino previsto, usando **R**.
5. La colocación del tacho habilita la pinza. El usuario la toma con **R**.

Estos pasos utilizan variables y referencias del personaje y del administrador `BP_EscenaLimpiezaManager`. La interfaz `BPI_LimpiezaCallbacks` comunica la colocación del tacho mediante `OnTachoColocado`. Las condiciones de la fase regulan qué objetos pueden recogerse y cuándo aparecen las ayudas.

### Recogida de vidrio

La implementación actual exige **tres fragmentos depositados**. Aunque el actor del matraz contiene componentes llamados `Pieza1` a `Pieza6`, los objetivos activos de recogida revisados son `Pieza1`, `Pieza2` y `Pieza3`; el contador configurado es `FragmentosTotal=3`. Los otros componentes no equivalen a tres objetivos adicionales.

Cada fragmento requiere dos acciones:

1. Mirar el fragmento y pulsar **R** con la pinza tomada. Se oculta y se desactiva la colisión de la pieza original. Una representación de la pieza aparece en la pinza y se activa el estado de fragmento transportado.
2. Mirar el tacho para cortopunzantes y pulsar **R** para depositarla. Desaparece la representación de la pinza, se reproduce `VidrioTacho` y aumenta el contador.

El contador avanza al **depositar**, no simplemente al recoger del suelo. Al llegar a tres depósitos se marca «Fragmentos depositados ✓» y se habilita la siguiente fase.

### Absorción y finalización de la limpieza

1. La interfaz solicita buscar las toallas absorbentes. El usuario toma el paquete con **R**. La pinza se deja a un lado mediante la secuencia si todavía está sostenida.
2. Realiza **tres aplicaciones** sobre el derrame con **R**. Se muestran progresivamente las hojas `HojaRollo01`, `HojaRollo02` y `HojaRollo03`.
3. Al completar las tres, se registra que la mancha está cubierta, se oculta la representación del líquido y también un componente visual restante del matraz.
4. Recoge las toallas contaminadas con **R**. Se retiran las hojas extendidas y aparece la representación del papel usado en la mano.
5. Deposita ese papel con **R** en el actor previsto por el ejercicio, `BP_BasureroResiduos`. El texto actual del simulador lo denomina «tacho de desperdicios común».
6. Se marca «Área limpiada ✓» y se presenta la instrucción de tomar el tacho de cortopunzantes y llevarlo al cuarto de desechos, manteniéndolo cerrado.

La descripción anterior registra lo programado; no constituye una validación independiente del protocolo institucional de gestión de residuos. Para la tesis, conviene identificar los recipientes tal como se presentan en la actividad y verificar la correspondencia del contenido con el protocolo que sustenta el diseño.

La lista de limpieza comprende: «Área delimitada ✓», «Tacho colocado ✓», «Pinza tomada ✓», «Fragmentos depositados ✓» y «Área limpiada ✓». Las flechas, puntos de destino y mensajes contextuales orientan al usuario entre pasos.

```mermaid
flowchart TD
    A[Instrucciones del incidente] --> B[Abrir estación con E]
    B --> C[Tomar y colocar dos letreros con R]
    C --> D[Colocar tacho de cortopunzantes con R]
    D --> E[Tomar pinza con R]
    E --> F[Recoger un fragmento con R]
    F --> G[Depositar en tacho con R]
    G --> H{Tres fragmentos depositados}
    H -- No --> F
    H -- Sí --> I[Tomar toallas absorbentes]
    I --> J[Aplicar tres hojas con R]
    J --> K[Recoger papel utilizado con R]
    K --> L[Depositar papel en recipiente previsto]
    L --> M[Marcar área limpiada]
    M --> N[Tomar tacho y trasladarlo al cuarto de desechos]
```

## 8. Escenario de residuos

Esta fase continúa el incidente. El objeto que se traslada es el tacho utilizado para recibir los fragmentos del matraz. La revisión no identificó una actividad general de clasificación libre de múltiples residuos independientes.

1. El usuario toma el tacho y sigue la orientación al cuarto de desechos.
2. Al aproximarse al destino se presenta `WB_InicioCuartoDesechos`. La comprobación de llegada utiliza una distancia de 300 cm, revisada mediante un temporizador de medio segundo.
3. La instrucción solicita revisar la descripción en la tapa de cada tacho antes de elegir.
4. Mientras transporta el objeto, mira el contenedor y utiliza **R** para intentar depositarlo.
5. La rama correspondiente a `BP_TachoAmarillo` acepta el depósito: oculta el objeto transportado, desactiva su colisión, reproduce el sonido de disposición, limpia las referencias del transporte y conduce a la finalización.
6. La rama de `BP_TachoRojo` lo rechaza con «Estos residuos no pertenecen a este contenedor» y sonido de error. El grafo también contiene una rama para `BP_TachoNegro` con ese mensaje, pero sin un sonido de error conectado en esa rama.

**Límite de la comprobación:** la lista de instancias de `Lab_Despues` revisada no mostró un actor de clase `BP_TachoNegro`. `BP_BasureroResiduos` es otra clase y no hereda de él. Por ello, la rama del tacho negro no debe describirse como un rechazo demostrado durante el recorrido actual sin revisar qué actor está colocado o probarlo en Play. Sí está comprobada su existencia en la lógica.

La interfaz final indica «Simulador completado» y resume las actividades de EPP, atención al incidente y clasificación de residuos. Esa frase describe el cierre narrativo del software. La evaluación mediante TAM/SUS estudia aceptación y usabilidad; por sí sola no acredita una mejora del aprendizaje.

```mermaid
flowchart TD
    A[Transportar tacho del incidente] --> B[Llegar al cuarto de desechos]
    B --> C[Leer instrucciones y descripciones de tapas]
    C --> D[Mirar contenedor y pulsar R]
    D --> E{Contenedor aceptado por la lógica}
    E -- No --> F[Mensaje de selección incorrecta]
    F --> D
    E -- Sí: amarillo --> G[Depositar y retirar objeto transportado]
    G --> H[Sonido y limpieza del estado de transporte]
    H --> I[Interfaz de simulador completado]
```

## 9. Retroalimentación al usuario

| Recurso | Aplicación observada | Qué comunica |
|---|---|---|
| Instrucciones y voz | Interfaces de EPP, medios, incidente, residuos y cierre | Objetivo y siguiente actividad. |
| Texto progresivo | Temporizador de aproximadamente 0,04 s por carácter en widgets revisados | Presentación gradual de instrucciones. |
| Bloqueo de movimiento y mirada | Interfaces de instrucciones modales | Mantener la atención hasta continuar/cerrar. |
| Indicaciones contextuales | Acción disponible con E o R | Cómo interactuar con el objeto actual. |
| Resaltado de actores | Material de superposición | Qué objeto está seleccionado por la mirada. |
| Listas con marcas de comprobación | EPP, medios y limpieza | Paso completado. |
| Alerta roja | Puerta condicionada a EPP | Requisito de acceso pendiente. |
| Mensaje rojo y gesto de mano | EPP seleccionado fuera de orden | Elección rechazada. |
| Sonidos de toma, vidrio, papel y depósito | Interacciones de objetos | Ejecución de la acción correspondiente. |
| Sonidos ambientales | Líquido hirviendo y apagado de cocineta | Estado de la fuente de calor. |
| Objetos en mano y cambios de posición | Transporte y colocación | Objeto tomado y destino alcanzado. |
| Desaparición de piezas y líquido | Limpieza del incidente | Avance visible del ejercicio. |
| Flechas y zonas de destino | Recorrido entre actividades | Ubicación del siguiente objetivo. |

No todas las acciones incorrectas usan exactamente el mismo conjunto de recursos. Por ejemplo, el bloqueo de la puerta tiene una alerta roja; la manipulación prematura del matraz presenta el requisito faltante; y los contenedores tienen ramas de rechazo con diferencias de sonido.

## 10. Configuración gráfica y rendimiento

### Estado comprobado

| Parámetro | Valor observado | Interpretación |
|---|---|---|
| `r.Nanite.ProjectEnabled` | 0 | Nanite desactivado en la configuración actual. |
| `r.RayTracing` | 0 | Trazado de rayos desactivado. |
| `r.Lumen.HardwareRayTracing` | 0 | Lumen no utiliza el modo de trazado por hardware. |
| `r.DynamicGlobalIlluminationMethod` | 1 | Iluminación global Lumen configurada. |
| `r.ReflectionMethod` | 2 | Reflexiones en espacio de pantalla, no reflexiones Lumen. |
| `r.Shadow.Virtual.Enable` | 0 | Virtual Shadow Maps desactivadas. |
| `vr.InstancedStereo` | 1 | Renderizado estéreo por instancias habilitado. |
| `r.TextureStreaming` | 1 | Streaming de texturas habilitado. |
| `r.Streaming.PoolSize` | 2048 | Presupuesto de streaming observado: 2048 MB. |
| `r.ScreenPercentage` | 50 | Escala de render de la sesión del editor consultada. |
| `sg.ShadowQuality` | 0 | Calidad de sombras de la sesión consultada. |
| `sg.TextureQuality` | 0 | Calidad de texturas de la sesión consultada. |

Estos últimos valores de consola son una fotografía de la sesión del editor. No demuestran que todas las versiones empaquetadas o las pruebas de participantes utilizaran exactamente la misma calidad.

La interfaz `WB_Ajustes` ofrece resoluciones de 720p, 1080p, 1440p y 2160p; niveles de texturas bajo, medio, alto y épico; y sombras desactivadas, bajas, medias o altas. Utiliza `GameUserSettings` para aplicar y guardar los cambios. Esta es evidencia de adaptación configurable de calidad, además de las opciones del proyecto.

Existen perfiles Android con otras reducciones de resolución, distancia, sombras y presupuesto de texturas. Son específicos de esa plataforma y no deben atribuirse automáticamente a la ejecución en PC.

La opción `bThrottleCPUWhenNotForeground=False` evita que el editor reduzca su actividad al perder foco. Es una configuración de trabajo durante el desarrollo y no una optimización de la aplicación del participante.

### Cómo describirlo en la tesis

Puede afirmarse que se ajustaron opciones de renderizado y calidad para controlar la demanda de recursos: desactivación de ray tracing y Virtual Shadow Maps, selección de reflexiones en espacio de pantalla, streaming de texturas, opciones de calidad y estéreo por instancias para VR.

No corresponde afirmar «se desactivó Lumen por completo»: su iluminación global permanece configurada. Tampoco debe darse por demostrado que desactivar Nanite mejoró el rendimiento en una cantidad determinada. La revisión no dispone de comparaciones de FPS, tiempos por fotograma, consumo de memoria o pruebas antes/después. Una medición de esos resultados sería necesaria para cuantificar la mejora.

## 11. Precisiones para evitar inconsistencias en el texto de tesis

- La acción actual de recogida de EPP es **R**, aunque algunos nombres internos de objetos conservan un texto antiguo con E.
- El orden actual es **bata → gorro → mascarilla → gafas → guantes de nitrilo**.
- La limpieza cuenta **tres fragmentos depositados**, no seis recogidas.
- La limpieza aplica **tres hojas absorbentes**.
- Las puertas usan **Timeline y Lerp**; el cierre está conectado a la salida del volumen.
- La espera previa a abrir es **0,33 s**; la alerta de EPP permanece **3 s**. Son temporizaciones diferentes.
- La pantalla de carga demuestra una transición antes de `Open Level`; no demuestra por sí sola precarga asíncrona.
- `r.ReflectionMethod=2` corresponde a **Screen Space**, mientras que la iluminación global sigue configurada como Lumen.
- La lógica principal es Blueprint y la adaptación a VR incluye C++ propio.
- La modalidad de uso y el visor de la evaluación deben describirse según la prueba efectivamente realizada.

## 12. Evidencia conservada de la revisión

Los archivos `Saved/ThesisAudit/character.json`, `actors.json`, `widgets.json`, `widget_properties.json`, `lab_instances.json` y `export_details.json` conservan los resultados de la lectura. Los datos incluyen conexiones, variables, propiedades y actores colocados. Los archivos C++ y `Config/` complementan esa evidencia.

Las exportaciones de diagnóstico a `D:/BP_Audit_Export/` se utilizaron únicamente para leer valores de pines no expuestos por la consulta de grafos. No se importaron como edición de Blueprints. El editor quedó en `Lab_Despues`; la revisión no requirió compilar ni guardar cambios de contenido.
