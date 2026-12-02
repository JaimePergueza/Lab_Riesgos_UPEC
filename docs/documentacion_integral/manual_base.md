# Documentación técnica del simulador de riesgos laborales UPEC

## Guía de lectura para la presentación

Este manual explica la elaboración y el funcionamiento del simulador de prevención de riesgos laborales del laboratorio de microbiología y biotecnología de la Universidad Politécnica Estatal del Carchi. Describe la arquitectura del software, la organización de los recursos, las interacciones y la secuencia de actividades. Su propósito es permitir que el responsable del proyecto explique cómo está construido, por qué responde de determinada manera y dónde se encuentra cada parte de la implementación.

La evaluación realizada con 32 participantes utilizó teclado y ratón, en una experiencia de realidad virtual no inmersiva. El proyecto incluye además componentes de adaptación a un visor mediante OpenXR y C++, que deben presentarse como una capacidad técnica distinta de la modalidad utilizada en esa evaluación. La existencia de código para un visor no cambia el equipo con el que participaron las personas.

Para preparar la exposición, estudiar primero la arquitectura, el recorrido completo y las condiciones de avance. Después revisar los capítulos de modelos, texturas y materiales. Los anexos permiten responder preguntas que requieran el nombre exacto de un Blueprint, una variable, un archivo de origen o una ruta. Las respuestas breves al final sirven para practicar; deben explicarse con los ejemplos del simulador.

### Explicación del proyecto en un minuto

El proyecto representa un laboratorio en un entorno tridimensional interactivo construido con Unreal Engine 5.7. El usuario recorre actividades relacionadas con el equipamiento personal, el riesgo térmico, la atención de un derrame y la disposición de residuos. La lógica se implementa principalmente mediante Blueprints: detecta lo que el usuario mira, comprueba requisitos y actualiza estados, objetos e interfaces. Los modelos, materiales, texturas, sonidos y videos conforman el entorno y su retroalimentación. La experiencia evaluada fue no inmersiva, mediante teclado y ratón, con 32 participantes. El código C++ complementa la adaptación a VR y la presentación de interfaces cuando existe un visor conectado.

### Datos que conviene recordar

| Aspecto | Dato para explicar |
|---|---|
| Motor del proyecto | Unreal Engine 5.7; sesión consultada 5.7.4 |
| Mapa de entrada | /Game/FirstPerson/Menus/MenuPrincipal |
| Mapa del recorrido principal | /Game/Maps/Lab_Despues |
| Modalidad evaluada | No inmersiva, teclado y ratón, 32 participantes |
| Programación de las actividades | Blueprints, con estados booleanos, contadores y referencias |
| Interfaces | UMG y Widget Blueprints |
| Interacción contextual | Mirada desde cámara y trazado de línea |
| Controles principales | E para interacción con puertas y estación; R para tomar, colocar y depositar |
| Orden vigente de EPP | Bata, gorro, mascarilla, gafas y guantes de nitrilo |
| Limpieza del vidrio | Tres depósitos; se transporta una pieza por vez |
| Absorción del derrame | Tres aplicaciones de papel absorbente |
| Formato interno de recursos | .uasset; los mapas se guardan como .umap |

## Alcance técnico y fuentes del proyecto

El manual distingue tres niveles de información. La implementación actual corresponde a los grafos consultados y a los archivos de configuración y código del proyecto. La evidencia de revisión anterior conserva detalles de instancias y propiedades de la escena. Las explicaciones conceptuales aclaran qué significa cada mecanismo y permiten defender su uso. Las observaciones sobre rendimiento describen configuración y mediciones diferentes: una opción desactivada es un hecho verificable, mientras que una mejora de FPS requiere una comparación experimental.

La documentación de una aplicación de Unreal incluye más que el archivo .uproject. El contenido binario contiene modelos, texturas, materiales y lógica visual; Config contiene opciones de arranque, entrada y renderizado; Source contiene módulos C++; los archivos externos de actores forman parte de determinados mapas. Las carpetas generadas por el motor y las copias históricas deben identificarse para evitar confundirlas con funciones activas.

Los diagramas de este documento representan el comportamiento de cada proceso a nivel funcional. Los anexos de grafos conservan nodos, conexiones y valores de pines para consulta técnica. Un diagrama funcional reduce la cantidad de nodos auxiliares, conversiones y referencias que aparecen en un Blueprint, pero conserva los requisitos, acciones y resultados necesarios para entender el proceso.

### Cómo interpretar la evidencia

| Evidencia | Qué permite afirmar | Qué debe comprobarse aparte |
|---|---|---|
| .uproject y Config | Motor asociado, plugins declarados, mapas y opciones persistentes | Rendimiento y funcionamiento en otro equipo |
| Grafo Blueprint y conexiones | Condiciones, llamadas y rutas programadas | Resultado de todas las rutas durante una sesión completa |
| Instancia colocada en un mapa | Clase utilizada, posición y valores de esa instancia | Que todas las copias y mapas tengan los mismos valores |
| Metadatos de importación | Nombre y extensión del archivo usado para importar un recurso | Autoría, licencia y existencia actual del archivo original |
| Código C++ | Adaptación técnica, componentes y tratamiento de entrada | Que el equipo de los participantes haya utilizado esa capacidad |
| Declaración del responsable | Modalidad y número de participantes de la evaluación | Resultados numéricos en los instrumentos y el informe académico |

## Objetivo funcional y organización de la experiencia

El objetivo del software es ofrecer una práctica guiada sobre situaciones de prevención de riesgos laborales en un laboratorio. El usuario identifica objetos, sigue una secuencia y recibe retroalimentación cuando cumple un paso o intenta avanzar sin un requisito. El entorno evita exponer al participante a vidrio roto, fuentes de calor o sustancias reales durante la práctica simulada.

Las actividades se relacionan mediante estados. Completar los EPP habilita el acceso condicionado y la siguiente guía. Terminar el traslado del matraz conduce a una representación audiovisual del incidente. Delimitar el área y preparar el recipiente permite la recogida del vidrio. El depósito de los fragmentos habilita la absorción y, posteriormente, el traslado de residuos. La progresión responde a una secuencia educativa programada.

El escenario es interactivo y tridimensional. En la modalidad evaluada, la pantalla muestra la cámara del personaje y el teclado y ratón controlan sus acciones. El usuario no necesita un visor para ejecutar ese recorrido. Conviene explicar esta modalidad al inicio de la presentación para que el público interprete correctamente las capturas y los resultados de usabilidad.

[[DIAGRAMA:recorrido]]

### Actividades y criterio de terminación

| Actividad | Acción principal | Requisito o criterio de salida |
|---|---|---|
| Entrada y bienvenida | Iniciar y leer o escuchar indicaciones | Abrir el laboratorio y continuar |
| EPP | Tomar cinco elementos en el orden del ejercicio | EPP_Contador alcanza cinco y TieneEPPs se activa |
| Acceso | Interactuar con la puerta | Cumplir EPP cuando RequiereEPPs es verdadero |
| Riesgo térmico | Tomar guantes, apagar fuente y transportar matraz | Colocar matraz en el autoclave |
| Incidente | Observar transición y acercarse al área | Iniciar instrucciones de limpieza |
| Delimitación | Colocar dos letreros | Completar la fase de señalización |
| Preparación | Colocar tacho y tomar pinza | Activar la recogida de fragmentos |
| Vidrio | Tomar y depositar una pieza cada vez | Completar tres depósitos |
| Líquido | Aplicar tres hojas y recoger papel utilizado | Depositar el papel y marcar área limpiada |
| Residuos | Llevar tacho y seleccionar contenedor | Depósito aceptado y pantalla final |

## Arquitectura del software

La arquitectura distribuye las responsabilidades entre el mundo, el personaje, los actores interactivos, la interfaz y los recursos audiovisuales. El personaje coordina gran parte del recorrido porque conoce lo que se está mirando, lo que se transporta y el progreso de las actividades. Los actores del mundo representan objetos con comportamiento particular; los widgets comunican las instrucciones y resultados; la configuración determina cómo se inicia y renderiza la aplicación.

No existe evidencia de que la experiencia principal dependa de un servidor web o de una base de datos remota para completar las actividades. La arquitectura del recorrido es local y se ejecuta dentro de Unreal. Las carpetas auxiliares de Pixel Streaming y las herramientas de desarrollo tienen una finalidad diferente de la lógica educativa del laboratorio.

[[DIAGRAMA:arquitectura]]

### Responsabilidad de los objetos principales

| Elemento | Responsabilidad | Relación con otros elementos |
|---|---|---|
| World y Level | Escenario, actores y configuración específica del mapa | Contienen los objetos con los que interactúa el usuario |
| GameMode | Selección de clases de juego | Define personaje y controlador de la experiencia |
| BP_FirstPersonCharacter | Detección, acciones, transporte, progreso e interfaces de fase | Consulta actores y actualiza variables |
| BP_PlayerHybridVR | Extensión del personaje para adaptación híbrida | Hereda lógica del personaje principal |
| PlayerController | Relación entre entrada, foco, cursor y personaje | Cambia los modos de entrada durante interfaces |
| BP_Instancia | GameInstance configurada | Conserva su vida entre cambios de mapa |
| Actores de interacción | Puertas, EPP, pinza, tacho, matraz y destinos | Exponen propiedades y responden a la secuencia |
| BP_EscenaLimpiezaManager | Coordinación de elementos de la limpieza | Recibe avisos y regula disponibilidad |
| Widget Blueprints | Instrucciones, avisos, listas, pausa y ajustes | Se crean, muestran y retiran desde la lógica |
| Media Framework | Reproducción de videos y relación con texturas de video | Conecta MediaSource, MediaPlayer, MediaTexture y UMG |
| C++ de VR | Seguimiento, mandos y alojamiento de UMG en VR | Reutiliza la lógica existente |

### Actor frente a componente

Un Actor es una entidad colocada o creada en el mundo. Un componente añade una capacidad al Actor: una malla lo hace visible, una cámara define la vista, un volumen detecta contactos y un componente de audio reproduce sonido. Por ejemplo, el matraz roto es un Actor con varios StaticMeshComponent; al recoger vidrio se actúa sobre un componente alcanzado por el trazado. Por ello, ocultar una pieza no exige destruir todo el matraz.

El mismo modelo de datos permite que un tacho tenga malla, colisión y lógica, mientras que una pieza decorativa solo requiere una malla. Dos instancias de una clase comparten su Blueprint, pero pueden tener posiciones, referencias y opciones distintas. El parámetro RequiereEPPs de una puerta ilustra esta configuración por instancia.

### Herencia y reutilización

La herencia permite especializar una clase sin reconstruir toda su lógica. BP_PlayerHybridVR deriva del personaje principal, de modo que el equipamiento, los contadores y las interacciones pueden conservarse. Existen clases especializadas de puertas y recipientes. La presencia de una subclase debe explicarse junto con la responsabilidad adicional que aporta; su nombre por sí solo no prueba que esté utilizada en todos los mapas.

Las interfaces Blueprint permiten comunicar una acción sin acoplar cada emisor a todos los detalles internos del receptor. En la limpieza, BPI_LimpiezaCallbacks contiene OnTachoColocado. Ese aviso representa un acontecimiento del ejercicio: el recipiente ya fue colocado y puede habilitarse el paso correspondiente.

### Estados y condiciones de avance

La progresión funciona como una máquina de estados distribuida mediante variables booleanas, enteros y referencias, con decisiones en los grafos. Esta descripción expresa el patrón de comportamiento; no implica que exista una máquina de estados central formal o que GameplayStateTree esté habilitado. En el descriptor actual ese plugin está deshabilitado.

Los booleanos representan condiciones como tener una pinza o transportar un tacho. Los enteros cuentan EPP, letreros, depósitos y hojas. Las referencias conservan el Actor o componente específico que se manipula. Las ramas de decisión combinan estas variables para impedir acciones prematuras y escoger el mensaje adecuado.

[[DIAGRAMA:estados]]

## Estructura de archivos y recursos

### Carpetas de trabajo

| Carpeta o archivo | Contenido y función |
|---|---|
| Lab_Riesgos_UPEC.uproject | Descriptor del proyecto, asociación de motor, módulos y plugins |
| Content | Recursos nativos del proyecto organizados por colecciones y sistemas |
| Config | Configuración portable del motor, juego, editor, entrada y plataformas |
| Source | Código C++, cabeceras y reglas de compilación |
| Plugins | Plugins locales y sus descriptores, fuentes y recursos |
| SourceAssets | Fuentes conservadas de determinados recursos, como imágenes de pausa |
| MobileAssets | Recursos originales para interfaces táctiles del prototipo móvil |
| Build/Android | Personalizaciones Android conservadas, como recursos y fuentes Java |
| docs | Documentación del proyecto y este manual |
| scripts y tools | Automatizaciones y herramientas auxiliares de desarrollo |
| Patches y migration | Correcciones y ejemplos para reproducir la instalación |
| Saved | Registros, configuraciones locales, auditorías y archivos generados |
| Intermediate y Binaries | Resultados intermedios y binarios de compilación |
| DerivedDataCache | Datos derivados para acelerar la preparación de recursos |
| Packaged | Versiones empaquetadas disponibles en el equipo |
| Backups y assets con BAK | Copias históricas que no deben confundirse con la versión principal |

### Organización de Content

FirstPerson reúne personaje, controlador, menú y recursos asociados. EPP contiene el objeto reutilizable del equipo de protección y representaciones visuales. Tour agrupa flechas y zonas del recorrido. Lab contiene Blueprints de coordinación y objetos del laboratorio. Fab, Importados y RUChemistryCR contienen colecciones del entorno, equipos, mobiliario y materiales. Input contiene acciones y contextos de entrada. VR y XRFramework conservan recursos para modalidades y plantillas relacionadas con VR.

El nombre Fab en una ruta orienta sobre cómo se organizó el recurso, pero no sustituye una ficha de licencia ni acredita quién modeló cada objeto. La autoría debe sustentarse con los archivos de producción y las licencias de adquisición. Del mismo modo, un nombre Meshy_AI es indicativo de una colección de importación y debe contrastarse con su procedencia antes de atribuir un modelo.

### Rutas virtuales y rutas del disco

/Game corresponde al contenido del proyecto. Por ejemplo, /Game/EPP/BP_ItemEPP se resuelve dentro de Content/EPP/BP_ItemEPP.uasset. Una referencia de objeto puede incluir el nombre después de un punto; una clase generada suele terminar en _C. /Engine identifica recursos proporcionados por el motor y /Script identifica clases de módulos compilados.

Las rutas de importación pueden conservar ubicaciones de otra computadora. Eso indica dónde estaba el archivo cuando se importó; el recurso nativo ya importado puede funcionar aunque el origen no exista en la misma ruta. Para reimportar con control, conviene conservar el archivo original y actualizar su ubicación. Copiar únicamente un FBX no traslada los grafos, las interfaces ni las referencias de todo el proyecto.

### Mapas y actores externos

El menú de inicio y el laboratorio son mapas diferentes. La configuración de empaquetado incluye expresamente MenuPrincipal y Lab_Despues. También existen mapas de demostración, plantillas y respaldos. Su existencia en el catálogo no significa que formen parte del recorrido que ve el participante.

Los directorios __ExternalActors__ y __ExternalObjects__ contienen objetos que pertenecen a mapas con almacenamiento externo de actores. Deben conservarse junto con los mapas. Esos paquetes producen numerosas entradas en el registro de recursos: el número de entradas del registro no debe presentarse como si fuera el número de modelos 3D únicos o de objetos de una sola escena.

## Elaboración y flujo de trabajo del proyecto

El flujo técnico comprende definición de actividades, obtención y preparación de recursos, ensamblaje del escenario, creación de interacciones, desarrollo de interfaces, configuración y empaquetado. Esta secuencia describe las tareas necesarias para mantener y reproducir el proyecto. Las fechas y el orden histórico exacto de cada decisión deben establecerse con el historial de versiones y los archivos de trabajo.

### Definición de actividades

Cada actividad se transforma en un objetivo verificable: completar el equipo de protección, apagar una fuente de calor antes de manipular un recipiente o depositar los fragmentos utilizando pinza. Se identifican los objetos que necesita el usuario, las acciones disponibles y las condiciones que definen el éxito. Estas condiciones pasan a las variables y decisiones de los Blueprints.

La secuencia debe describirse como el procedimiento representado por el simulador. La validez institucional de ese procedimiento se sustenta en los protocolos y la revisión del contenido, no en que la aplicación permita ejecutarlo. La programación verifica el cumplimiento de sus reglas; la validación del contenido verifica que esas reglas sean adecuadas para la práctica de referencia.

### Preparación e importación

El recurso de origen se prepara con escala, orientación, geometría y materiales coherentes. Después se importa a Unreal, que crea los assets nativos necesarios. Un archivo puede originar varios recursos: una malla, varias texturas, materiales y, si corresponde, esqueleto y animaciones. Por eso, contar archivos de origen y contar assets importados produce cifras diferentes.

Para un objeto interactivo se revisan también el pivote, la colisión y los componentes. El pivote de una puerta determina sobre qué eje gira. La colisión determina si el trazado puede detectar un objeto y si el personaje puede atravesarlo. Los puntos de transporte y colocación definen cómo se muestra un objeto tomado y dónde se ubica cuando se deposita.

[[DIAGRAMA:produccion]]

### Ensamblaje y programación visual

Los recursos se colocan en el mapa para conformar espacios reconocibles: acceso y EPP, preparación de medios, incidente, estación de respuesta y cuarto de desechos. Se crean volúmenes y referencias para guiar el recorrido. Los Blueprints añaden la lógica que convierte una escena visual en una experiencia interactiva.

La programación visual conecta eventos con decisiones y acciones. BeginPlay inicializa; Tick actualiza comportamientos continuos; los eventos de entrada reaccionan a teclas; los eventos de overlap detectan entrada o salida de volúmenes. Las funciones organizan operaciones reutilizables. Un nodo de condición selecciona la rama según el estado; las conexiones de ejecución determinan el orden.

### Integración y comprobación

La integración comprueba que los objetos colocados tengan las referencias correctas, que los estados avancen una sola vez y que las interfaces se retiren al continuar. También se revisa que los videos estén disponibles en el empaquetado y que la configuración de calidad sea adecuada para el equipo de destino. La prueba de una actividad aislada debe complementarse con el recorrido desde el menú hasta el final.

## Entrada y detección de objetos

### Enhanced Input y entrada heredada

El proyecto utiliza Enhanced Input con InputAction e InputMappingContext. Una InputAction representa una intención, como moverse o recoger. El contexto asocia esa acción con teclas o controles. Los modificadores transforman el valor y los disparadores determinan cuándo se considera activa. También se conserva configuración de entrada heredada, como AbrirPuerta.

La coexistencia exige revisar la conexión efectiva del grafo y el contexto añadido al jugador. Una acción presente en una carpeta no prueba que esté conectada. En particular, no corresponde anunciar una función de correr con Shift únicamente por ser habitual en otros juegos de primera persona.

### Controles de la experiencia evaluada

| Entrada | Función |
|---|---|
| W A S D y entradas de movimiento configuradas | Desplazar el personaje |
| Ratón | Orientar la vista |
| E | Interactuar con puertas y abrir la estación de respuesta |
| R | Tomar, recoger, colocar o depositar según objetivo y estado |
| Escape o P | Pausa según la acción configurada |
| Clic | Accionar botones de las interfaces |
| Enter | Iniciar o continuar en interfaces que implementan su tratamiento |

### Trazado desde la cámara

La selección contextual parte de la cámara y proyecta un trazado hacia delante. En la revisión de la lógica del personaje se documenta un alcance de 300 cm. El resultado contiene el Actor y el componente alcanzado. El sistema comprueba el tipo de objeto, el estado del ejercicio y la disponibilidad de la acción antes de mostrar el prompt.

El trazado evita que la tecla R ejecute indiscriminadamente todas las acciones. La misma tecla puede recoger una pinza, depositar vidrio o colocar una hoja porque la rama activa depende de lo observado y del progreso. El componente es especialmente importante en el matraz roto: varias piezas pertenecen al mismo Actor.

[[DIAGRAMA:trazado]]

### Prompts y resaltado

WidgetInteractPrompt conserva la interfaz de ayuda. ActorMiradoActual, ActorInteractuable y FragmentoMiradoActual diferencian el objetivo seleccionado. Las funciones de resaltado cambian la superposición visual del objeto y limpian la selección anterior cuando cambia el objetivo.

Mostrar el texto de una acción y ejecutarla son dos operaciones relacionadas. Para diagnosticar un objeto que muestra un prompt pero no responde, se revisan la rama de entrada, el objetivo guardado y los requisitos. Si no aparece ningún prompt, se revisan la colisión del objeto, el canal del trazado, la distancia y las condiciones de disponibilidad.

### Transporte y colocación

El personaje tiene puntos de sujeción como VasoCarryPoint, ToolCarryPoint, PinzaCarryPoint y ToallaCarryPoint. Se vincula el objeto al punto correspondiente, se conserva su referencia y se ajusta su física o colisión según la actividad. Al colocar, se separa de su soporte y se utiliza la transformación del destino previsto.

Esta interacción es un transporte guiado mediante una tecla y una ubicación de sujeción. No debe confundirse con una simulación universal de agarre libre ni con una manipulación física de cada superficie del objeto. El procedimiento permite controlar la acción y mantener visible el objeto mientras el usuario se desplaza.

[[DIAGRAMA:transporte]]

## Menú de inicio y cambio de mapa

MenuPrincipal es el mapa de arranque tanto para el editor como para el juego según DefaultEngine.ini. WP_MenuPrincipal integra el video y las acciones de entrada. Su evento Construct abre la fuente del MediaPlayer y reproduce el contenido; las acciones del menú permiten iniciar o salir y existe una ruta de teclado para iniciar con Enter.

Al iniciar se crea WB_PantallaCarga, se añade a la pantalla, se ejecuta una espera de tres segundos y se abre Lab_Despues. La secuencia incluye operaciones de modo de entrada y cursor para entregar el control al juego. El diseño separa la presentación del escenario de actividades y ofrece una transición visual reconocible.

La espera de tres segundos no equivale a una medición del porcentaje de carga. Tampoco acredita por sí misma que se estén precargando recursos de forma asíncrona. La explicación técnica defendible es que se muestra una pantalla de transición antes de ejecutar la apertura del mapa.

[[DIAGRAMA:menu]]

### Entrada y salida del proceso

| Campo | Definición |
|---|---|
| Entrada | Aplicación iniciada y menú visible |
| Disparador | Botón de inicio o ruta de Enter |
| Operaciones | Crear pantalla de carga, mostrar, esperar y abrir nivel |
| Salida | Laboratorio abierto y entrada de juego habilitada |
| Recursos | WP_MenuPrincipal, WB_PantallaCarga, MediaPlayer y fuente del video |
| Diagnóstico | Verificar mapa destino, referencia del video, foco y disponibilidad del archivo |

## Bienvenida y orientación del recorrido

BP_Bienvenida utiliza una zona de detección para presentar voz y subtítulos. Las interfaces explican el objetivo inicial y la secuencia de equipamiento. Al terminar o continuar, se retiran los widgets correspondientes. El objetivo es introducir al usuario antes de exigir una acción contextual sobre los objetos.

Las flechas y zonas de destino orientan entre actividades. BP_TourArrow dispone de variables como TargetLocation, HeightOffset y ArrivalRadius. Una zona puede mantener una referencia a ProximaFlecha, mostrarla al activarse y retirarse para evitar repetir la transición. El estado de una flecha depende tanto de su clase como de las propiedades de la instancia colocada.

En las notas antiguas se registró una flecha visible antes del momento previsto. Al explicar el sistema, distinguir la regla de diseño —mostrar la guía cuando corresponde— del estado concreto de cada copia del mapa. Hidden In Game y el Tick controlan aspectos diferentes: ocultar el Actor no garantiza que deje de ejecutar actualizaciones.

[[DIAGRAMA:bienvenida]]

## Equipos de protección personal

### Objetivo y recursos

La actividad exige completar cinco elementos en el orden definido para el ejercicio: bata, gorro, mascarilla, gafas de protección y guantes de nitrilo. BP_ItemEPP representa cada elemento mediante propiedades como NombreItem e IndiceOrden. El personaje conserva EPP_Contador, TieneEPPs y la referencia del objeto mirado.

El orden vigente debe consultarse en las instancias de la escena y en los textos del checklist. Las notas iniciales del proyecto conservaron otro orden; la documentación reciente y los elementos de la interfaz distinguen la secuencia actual. Un nombre heredado en un Actor no sustituye su índice real.

### Recogida correcta

El usuario mira el elemento y pulsa R. La lógica compara el índice del elemento con el contador de avance. Si coincide, se reproduce la acción, se presenta el objeto o la mano correspondiente y se actualiza la representación visual del personaje. El elemento del lugar original deja de estar disponible y la lista marca el paso completado.

AgregarEPP aumenta EPP_Contador. La función utiliza comparaciones para determinar cuándo se completa el equipamiento y llama a las funciones de checklist y fin de fase. TieneEPPs autoriza los accesos que consultan ese estado. La activación de una guía hacia la siguiente actividad enlaza el resultado con el recorrido espacial.

### Selección incorrecta

Si el índice no corresponde al paso esperado, el contador no debe avanzar. El simulador muestra Orden Incorrecto, reproduce el recurso de error y activa un gesto visual de rechazo. ReproducirRechazoEPP y las variables visuales controlan esta retroalimentación. La revisión anterior documenta una duración configurada de 1,44 segundos para la representación de rechazo.

El error tiene una función pedagógica concreta: indica que la elección no satisface la secuencia. No se debe presentar como un sistema general de puntuación o evaluación de aprendizaje si la implementación solo ofrece bloqueo, mensaje y continuación del intento.

[[DIAGRAMA:epp]]

### Variables y resultados

| Variable o función | Papel en la actividad |
|---|---|
| IndiceOrden | Posición esperada del elemento dentro de la secuencia |
| EPP_Contador | Número de elementos aceptados y siguiente índice esperado |
| TieneEPPs | Condición global de equipamiento completo |
| ActorMiradoActual | Referencia del objeto EPP seleccionado |
| PuedeInteractuarEPPs | Control de disponibilidad de la interacción |
| MostrarEPPEnMano | Representación de la toma del elemento |
| ActualizarVisualEPP | Actualización de la representación visual durante su duración |
| MostrarChecklistEPP | Retroalimentación de elementos completados |
| MostrarFinEPPs | Cierre de la fase y orientación siguiente |

### Comprobaciones para demostrarla

Probar primero una elección fuera del orden y observar que el contador no progresa. Después seleccionar los cinco elementos correctamente y revisar que cada marca aparezca una vez. Intentar acceder antes y después de completar el equipo permite demostrar que el estado del personaje está relacionado con la autorización de la puerta.

## Puertas y control de acceso

BP_PuertaInteriorAuto concentra la puerta configurable por instancia. RequiereEPPs decide si debe consultar TieneEPPs. También existen la puerta principal y una puerta de finalización. La diferencia funcional no exige crear una clase nueva para cada puerta: varias instancias comparten el mismo comportamiento y cambian sus parámetros.

### Secuencia de apertura y cierre

Al entrar en el volumen de interacción, se habilita la entrada y se crea el prompt de la puerta. Al pulsar E se evalúa el acceso. Si corresponde abrir, se retira el aviso, se reproduce el gesto y se ejecuta una espera de 0,33 segundos para coordinarlo con el movimiento.

El grafo actual de la puerta interior contiene un nodo Timeline y una interpolación Lerp, conectados al cambio de rotación del componente. La Timeline entrega la evolución temporal y el Lerp calcula el valor intermedio entre la referencia cerrada y la abierta. Por tanto, la descripción actual es Timeline más Lerp. Las notas antiguas que indicaban ausencia de Timeline no representan ese grafo.

El cierre se relaciona con la salida del volumen de interacción. La reproducción inversa de la Timeline vuelve a la orientación cerrada. Los valores de la puerta deben interpretarse según el tipo de variable y el eje aplicado; no conviene confundir una coordenada de rotación con una duración.

### Bloqueo por equipamiento

Si RequiereEPPs es verdadero y TieneEPPs es falso, se muestra WB_AlertaEPP y se conserva el bloqueo. La revisión de la interfaz documenta una alerta de tres segundos. Cuando el requisito se cumple, la rama permite la apertura normal. Con RequiereEPPs falso se utiliza directamente la apertura sin exigir ese estado.

[[DIAGRAMA:puertas]]

### Puntos de diagnóstico

Una puerta que no abre puede carecer de entrada habilitada, no estar recibiendo la acción, tener un requisito pendiente o mantener un estado de apertura incoherente. Una puerta que gira incorrectamente exige revisar el pivote del modelo, el componente que rota y los valores de apertura y cierre. El sonido, por sí solo, no demuestra que la autorización haya sido concedida: hay que observar la rama y el movimiento.

## Preparación de medios y riesgo térmico

### Objetivo y condiciones

La actividad sitúa un matraz en una fuente de calor y pide trasladarlo al autoclave. Los guantes térmicos pertenecen a este proceso y son diferentes de los guantes de nitrilo utilizados en la fase inicial. La lógica obliga a cumplir las condiciones del ejercicio antes de permitir la manipulación del matraz.

IniciarAreaMedios y MostrarAreaMedios presentan la situación. Se activa el estado de líquido hirviendo y su audio. El usuario toma guantes térmicos con R y apaga la fuente de calor mediante la interacción prevista. ApagarEstufaAreaMedios actualiza el estado y detiene el sonido de ebullición.

### Transporte al autoclave

La acción sobre el matraz comprueba los guantes y el apagado. Si falta una condición, aparece el mensaje del requisito pendiente y el proceso permanece en espera. Si se cumplen, se guarda la referencia del matraz, se vincula al punto de transporte y se ajusta la simulación física para mantenerlo en la posición guiada.

En el destino, R permite colocarlo. La referencia de BP_Autoclave y los puntos configurados determinan la ubicación final. Se actualizan las variables de transporte y el checklist de medios. Los pasos visibles son guantes colocados, cocineta apagada, matraz tomado y matraz colocado correctamente.

[[DIAGRAMA:termico]]

### Variables relacionadas

| Dato | Función |
|---|---|
| bTieneGuantesTermicos y TieneGuantesTermicos | Estados asociados a la protección térmica; revisar qué rama utiliza cada nombre |
| bFuenteCalorApagada y bFuenteApagada | Condiciones de apagado conservadas en la lógica |
| bEstufaAreaMediosApagada | Estado específico del área de medios |
| bMatrazTransportandose | Control del traslado |
| MatrazTransportado | Referencia del Actor del matraz |
| AudioLiquidoHirviendoRef | Componente sonoro que debe detenerse al apagar |
| ObjetivoCalorActual | Indicador de la progresión del proceso térmico |

La coexistencia de nombres similares refleja la evolución de la implementación. Para modificar la lógica no basta con cambiar cualquier booleano de nombre parecido: deben seguirse sus conexiones y usos. En una futura refactorización se podrían unificar responsabilidades, conservando las pruebas del recorrido.

## Transición audiovisual hacia el incidente

El cierre de la actividad térmica enlaza con un sonido y un video del incidente. El MediaPlayer abre la fuente correspondiente y la interfaz muestra la reproducción. La lógica responde a los eventos de apertura o finalización y retira el widget cuando termina, dando paso a las instrucciones de limpieza.

La representación audiovisual es una transición programada. No debe afirmarse que el usuario provoca una rotura física libre o que el software calcula una fractura realista por impacto, salvo que una versión específica lo implemente y se demuestre. La actividad de limpieza trabaja con el escenario y las piezas preparadas para la secuencia.

[[DIAGRAMA:video]]

### Cadena de recursos de video

FileMediaSource contiene la referencia al archivo. MediaPlayer controla su apertura y reproducción. MediaTexture recibe los fotogramas. Un material o elemento de UMG presenta esa textura. El sonido puede reproducirse mediante componentes o recursos asociados. La presencia de un .mp4 en el disco no sustituye las referencias entre estos recursos.

El empaquetado conserva Movies mediante DirectoriesToAlwaysStageAsNonUFS. Esta decisión importa porque un video accesible en el editor puede faltar en otra computadora si su ruta apunta fuera del proyecto o si el archivo no fue incluido en la distribución.

## Señalización del área del derrame

### Objetivo y preparación

La fase de limpieza comienza con la identificación del incidente y las instrucciones. BP_ZonaGuiaIncidente regula el inicio de la situación. La estación de respuesta a derrames contiene los elementos necesarios. La acción E abre la estación; R toma y coloca los letreros en los destinos previstos.

### Colocación de los dos letreros

El personaje conserva bLetreroTransportandose, LetreroTransportado y LetrerosColocados. Las referencias a letreros abiertos y puntos de colocación permiten cambiar entre representación transportada y representación colocada. Las flechas de guía orientan a los puntos correspondientes.

El ejercicio exige dos colocaciones para completar la delimitación. Después se activa bFaseLetreroCompleta y se muestra la marca del área delimitada. Esta condición se utiliza para habilitar los objetos posteriores y evitar que el usuario salte directamente a la recogida del vidrio.

[[DIAGRAMA:letreros]]

### Casos que debe cubrir la demostración

Intentar tomar elementos posteriores antes de delimitar permite explicar el control secuencial. Colocar el primer letrero demuestra el progreso parcial; colocar el segundo demuestra el cambio de fase. Verificar que un punto ya utilizado no incremente de nuevo el contador evita un avance artificial por repetir la misma acción.

## Preparación del tacho y la pinza

El usuario toma el tacho de cortopunzantes y lo coloca cerca del incidente en el destino indicado. bTachoTransportandose y TachoTransportado describen el traslado; bTachoColocado identifica que el recipiente ya está disponible para los depósitos. El aviso OnTachoColocado comunica el cumplimiento al sistema de limpieza.

La colocación del tacho habilita la pinza. El personaje conserva bPinzaTomada y PinzaTransportada. La pinza se presenta en su punto de sujeción y permite iniciar las acciones sobre los componentes del vidrio. Las funciones SetPinzaTraceEnabled y SetTachoCortVisibilityTraceEnabled participan en la disponibilidad para la detección contextual.

[[DIAGRAMA:preparacion]]

### Diferencia entre guía visual y autorización

Una guía puede hacerse visible para señalar el próximo objeto, mientras que una condición controla si puede recogerse. Ambas deben mantenerse coordinadas. Una flecha visible no prueba por sí sola que la acción esté autorizada; una variable de autorización activa tampoco garantiza que el usuario comprenda dónde ir. El diseño combina señalización espacial, prompt y comprobación del estado.

## Recogida y depósito de fragmentos de vidrio

### Actor compuesto y selección

BP_MatrazRota contiene componentes llamados Pieza1 a Pieza6. El nombre de un componente detectado se analiza para reconocer una pieza de vidrio. La existencia de seis componentes no obliga a tener seis objetivos activos. La revisión reciente documenta tres objetivos de recogida y FragmentosTotal igual a tres.

### Primera acción sobre el suelo

Con la pinza tomada y un objetivo válido, R oculta el componente original y desactiva su colisión. FragmentoOriginalOculto conserva la referencia de esa pieza y bFragmentoEnPinza indica que hay un fragmento transportado. FragmentoEnPinzaMesh presenta una representación visible en el extremo de la herramienta.

### Segunda acción sobre el recipiente

El usuario debe mirar el tacho y pulsar R. La representación transportada desaparece, el recurso de sonido comunica el depósito y FragmentosRecogidos aumenta. Aunque el nombre de la variable dice recogidos, su función en la secuencia reciente corresponde al número de depósitos confirmados.

El contador se compara con FragmentosTotal. Si falta vidrio, el usuario repite la pareja recoger y depositar. Al llegar a tres depósitos se completa la marca y se habilitan las toallas. Distinguir el momento del incremento es esencial para explicar por qué tomar una pieza no termina por sí mismo el paso.

[[DIAGRAMA:vidrio]]

### Invariantes del proceso

| Regla | Motivo técnico |
|---|---|
| Requerir pinza tomada | Relacionar la herramienta con la acción disponible |
| Mantener un fragmento por vez | Coordinar representación en pinza y referencia original |
| Ocultar y desactivar colisión de la pieza retirada | Evitar que vuelva a seleccionarse |
| Incrementar al depositar | Acreditar que el fragmento llegó al recipiente |
| Comparar con el objetivo configurado | Autorizar el paso a la absorción |
| Limpiar referencias al terminar cada depósito | Evitar actuar sobre una pieza que ya no se transporta |

## Absorción del líquido y recogida del papel

### Aplicación de hojas

Cuando termina el depósito de vidrio, se activan las toallas absorbentes. R permite tomar el paquete y pasar a su punto de transporte. La secuencia retira o deja la pinza según el estado para mantener una representación coherente de la herramienta en uso.

La acción sobre el derrame presenta progresivamente tres hojas. HojasColocadas registra el avance y HojasNecesarias representa el objetivo de la fase. Al completar las aplicaciones se activa bManchaCubierta y desaparece la representación del líquido. La modificación visual expresa que se ha completado el paso programado.

### Recogida y depósito del papel

El usuario recoge el papel utilizado con R. Las hojas extendidas se retiran y aparece su representación transportada. bPapelContaminadoTomado y PapelContaminadoTransportado permiten identificar qué se lleva. Al mirar el recipiente previsto y depositar con R se limpia el transporte, se actualiza el checklist y se presenta el cierre del incidente.

El texto actual del ejercicio denomina el destino del papel tacho de desperdicios común y la lógica lo relaciona con BP_BasureroResiduos. Al defender el proyecto, describir esa regla como contenido programado y sustentar su correspondencia con el protocolo utilizado en el diseño. La programación de una aceptación no constituye por sí misma validación de un protocolo sanitario.

[[DIAGRAMA:absorcion]]

### Resultado de la fase

El checklist de limpieza integra área delimitada, tacho colocado, pinza tomada, fragmentos depositados y área limpiada. El resultado visual combina desaparición del vidrio y líquido con la retirada del papel. La interfaz de fin del incidente indica que debe tomarse el tacho y trasladarse al cuarto de desechos.

## Traslado al cuarto de desechos y finalización

La actividad final reutiliza el tacho empleado en el incidente. Se toma, se transporta y se sigue la guía. ChequearArriboCuartoDesechos evalúa la proximidad al destino; la revisión documenta comprobación mediante temporizador de medio segundo y distancia de 300 cm para mostrar las instrucciones del cuarto.

El usuario revisa las descripciones de las tapas y selecciona con la mirada el recipiente. La rama de BP_TachoAmarillo acepta el depósito; retira la representación transportada, desactiva su colisión y limpia los estados. La selección de BP_TachoRojo activa el rechazo. Existe además lógica para BP_TachoNegro, cuya disponibilidad depende de que exista una instancia accesible de esa clase.

Una clase presente en el Content Browser y una rama de cast en el personaje no garantizan que esa clase esté colocada en Lab_Despues. Para describir una interacción demostrable se debe relacionar código, instancia y prueba. BP_BasureroResiduos es una clase distinta y no debe sustituirse por BP_TachoNegro solo por el color aparente de una malla.

[[DIAGRAMA:residuos]]

### Cierre narrativo

WB_FinCuartoDesechos presenta la finalización del simulador. Completar la secuencia acredita que el usuario llegó al estado final de las actividades. Los resultados de TAM y SUS se analizan por separado: el primero se relaciona con aceptación tecnológica y el segundo con usabilidad percibida. Un estado final dentro del software no es, por sí solo, una medida de aprendizaje o reducción de accidentes.

## Interfaces y retroalimentación

### Tipos de interfaz

La interfaz de entrada contiene menú y pantalla de transición. Las interfaces de instrucciones presentan objetivos y pueden detener temporalmente movimiento o mirada. Los prompts contextuales muestran la acción disponible. Los checklists comunican pasos completados. Las alertas indican requisitos pendientes o selecciones incorrectas. Las interfaces de pausa y ajustes permiten interrumpir o configurar la experiencia.

UMG organiza los elementos visuales dentro de Widget Blueprints. La lógica crea instancias con CreateWidget, las añade a la pantalla y conserva referencias para actualizarlas o retirarlas. RemoveFromParent elimina la presentación de esa instancia. Mantener referencias claras evita duplicaciones y facilita controlar el foco.

[[DIAGRAMA:interfaces]]

### Foco y modo de entrada

El modo GameOnly entrega las acciones al juego. UIOnly concentra la interacción en una interfaz. GameAndUI permite combinar comportamientos según el contexto. El cursor visible, el foco de usuario y la habilitación de movimiento deben corresponder al widget mostrado. Una interfaz que desaparece pero deja la entrada bloqueada produce la sensación de que el personaje dejó de responder.

En las interfaces de texto progresivo revisadas se utiliza un temporizador cercano a 0,04 segundos por carácter. La presentación gradual acompaña a la voz. La instrucción final debe permanecer legible hasta que se permita continuar. Las duraciones de mensajes de error, animaciones e instrucciones son decisiones distintas y no deben mezclarse al describir el flujo.

### Retroalimentación multimodal

| Medio | Ejemplo | Función |
|---|---|---|
| Texto | Requisito de guantes térmicos | Explicar por qué una acción no se autoriza |
| Checklist | Fragmentos depositados | Mostrar progreso confirmado |
| Gesto | Rechazo de EPP fuera de orden | Representar la selección incorrecta |
| Resaltado | Objeto bajo la mirada | Identificar el objetivo contextual |
| Flecha | Guía a la siguiente estación | Orientar espacialmente |
| Audio puntual | Vidrio en recipiente | Confirmar una acción |
| Audio continuo | Ebullición | Comunicar el estado de la fuente de calor |
| Video | Representación del incidente | Enlazar actividades con un evento narrativo |
| Transformación visual | Objeto en mano o desaparición de piezas | Hacer visible la consecuencia de la interacción |

## Pausa y configuración de calidad

WD_Pausa agrupa las acciones de interrupción y acceso a ajustes. WB_Ajustes utiliza GameUserSettings para aplicar y guardar opciones. El grafo incluye operaciones de navegación por teclado y selección visual, útiles para una experiencia que se maneja con teclado y ratón.

La revisión de la interfaz documenta resoluciones de 720p, 1080p, 1440p y 2160p, niveles de texturas y varias opciones de sombras. Guardar una selección en GameUserSettings es diferente de modificar permanentemente DefaultEngine.ini. La primera es una preferencia del usuario y del equipo; la segunda establece valores del proyecto.

[[DIAGRAMA:pausa]]

### Aspectos que revisar al presentar

Pausar y reanudar debe devolver el control al juego. Abrir y cerrar ajustes debe mantener el foco en el lugar adecuado. Al cambiar resolución o calidad se debe verificar el resultado en el equipo de demostración. Una opción disponible no acredita que todas las calidades mantengan el mismo rendimiento.

## Modelos tridimensionales

### Mallas estáticas y esqueléticas

StaticMesh representa geometría que no necesita deformarse mediante huesos, como mobiliario, recipientes, equipos y elementos constructivos. Puede moverse o rotar como conjunto dentro de un Actor. SkeletalMesh utiliza un esqueleto para deformación y animación, como personajes y manos. Una puerta puede ser una malla estática animada por rotación sin necesitar un esqueleto.

Las mallas tienen vértices, triángulos, coordenadas UV y ranuras de material. La forma visible depende de la geometría; las UV relacionan sus superficies con las texturas; las ranuras asignan el aspecto a partes del modelo. Un modelo puede utilizar varias ranuras y un mismo material puede reutilizarse en varias mallas.

### Formatos de origen y formato interno

Los metadatos consultados identifican importaciones FBX y GLB, entre otras fuentes registradas en el catálogo. FBX se utiliza para transferir mallas, esqueletos y animaciones. GLB es la variante binaria de glTF y puede concentrar geometría y recursos de una escena. La importación convierte el contenido en recursos de Unreal guardados como .uasset; la aplicación usa esos recursos nativos.

La versión de formato de origen no puede deducirse solamente de su extensión. La documentación oficial del importador FBX de Unreal describe una canalización basada en FBX 2020.2, pero eso no acredita que todos los archivos particulares del proyecto se exportaran con esa versión. El catálogo conserva las extensiones y rutas efectivamente registradas. [E1] [E2]

### Escala orientación y pivote

El proyecto opera en el sistema de coordenadas de Unreal, donde el uso habitual es centímetros. Un recurso importado con escala incoherente afecta su tamaño en el laboratorio, su colisión y su posición de transporte. El pivote determina el centro de transformación: resulta decisivo para una puerta con bisagra y para un objeto que debe colocarse con precisión.

Las posiciones de actores se expresan mediante transformaciones con ubicación, rotación y escala. Un punto de sujeción establece una transformación relativa al personaje; un destino puede establecer una transformación en el mundo. Mezclar espacios relativos y globales produce desplazamientos inesperados.

### Colisiones y detección

La malla visible y la geometría de colisión son representaciones diferentes. La colisión simple utiliza formas simplificadas; la compleja puede emplear la geometría del modelo según su configuración. Los canales y perfiles determinan qué bloquea, qué solapa y qué puede alcanzar un trazado.

Al retirar vidrio, desactivar la colisión impide seleccionarlo de nuevo. En un objeto transportado se revisa la colisión para evitar interferencias con el personaje. Los volúmenes de las puertas y zonas utilizan overlaps para detectar presencia sin actuar necesariamente como una pared física.

### LOD y coste geométrico

Un nivel de detalle permite reducir complejidad cuando el objeto ocupa menos espacio en pantalla. El número de triángulos de LOD0 sirve para comparar geometría, pero no equivale por sí solo al coste final del fotograma. También influyen instancias visibles, materiales, sombras, transparencias y resolución.

Nanite está deshabilitado a nivel de proyecto en la configuración actual. Algunos recursos pueden conservar opciones o datos Nanite en sus propios ajustes. Esas dos condiciones son distintas: una malla preparada con datos Nanite no demuestra que el renderizador del proyecto lo esté utilizando durante la ejecución.

## Texturas y materiales

### Textura frente a material

Una textura es un recurso de imagen o datos muestreados. Un material define cómo se calcula la apariencia de una superficie y puede utilizar varias texturas y parámetros. Una instancia de material reutiliza un material padre y cambia los parámetros expuestos. En Unreal, los tres se guardan como assets; su función no se deduce solo de la extensión .uasset.

[[DIAGRAMA:materiales]]

### Canales y uso visual

| Recurso o canal | Información que representa | Precisión para defenderlo |
|---|---|---|
| Base Color | Color superficial | Evitar confundirlo con una fotografía final con toda la iluminación |
| Normal | Variación de normales para detalle aparente | No añade necesariamente la geometría real de ese relieve |
| Roughness | Rugosidad y distribución del reflejo | Un valor bajo produce una superficie más pulida |
| Metallic | Comportamiento metálico | Se relaciona con la naturaleza de la superficie |
| Ambient Occlusion | Oclusión localizada | Complementa la representación de contactos y cavidades |
| Opacity o máscara | Transparencia o recorte según el material | Depende del modo de mezcla |
| Emissive | Emisión visual de la superficie | Su contribución a iluminación depende del sistema de render |
| Textura de interfaz | Icono, panel o instrucción gráfica | Prioriza legibilidad y tratamiento del canal alfa |

Los atributos PBR principales incluyen Base Color, Roughness, Metallic y Specular. Describen una aproximación de la respuesta de la superficie a la luz. Su presencia no significa que todos los materiales utilicen exactamente la misma estructura de nodos ni que cada modelo tenga una textura separada para cada canal. [E3]

### Formatos y resolución

Los metadatos de origen incluyen imágenes PNG, JPG o JPEG, TGA, BMP y EXR en los recursos consultados. El inventario completo separa la extensión de origen del tipo nativo Texture2D. Una imagen PNG importada deja de ser un archivo que el juego deba abrir desde su ubicación original; Unreal prepara su representación para la plataforma.

Algunas texturas registran un archivo GLB como origen porque fueron extraídas del contenedor del modelo durante la importación. Esa referencia describe la procedencia del recurso; no significa que GLB sea el formato de píxeles de la textura nativa. El catálogo distingue la fuente de importación, el tipo Texture2D y la etiqueta de formato guardada por Unreal.

La resolución describe ancho y alto en píxeles. Más resolución puede conservar detalle, pero aumenta el almacenamiento y la demanda de memoria. El tamaño del PNG o JPG de origen no es igual a la memoria que ocupa la textura preparada. La compresión, los mipmaps, los canales y el formato de plataforma influyen en ese resultado.

### Color y compresión

sRGB identifica el tratamiento de color apropiado para ciertos recursos visuales; mapas de datos como normales o máscaras requieren interpretar sus valores según su función. CompressionSettings define la familia de compresión. LODGroup, LODBias y MaxTextureSize permiten organizar límites y calidad. Los valores reales de cada textura están en el catálogo cuando fueron expuestos por la consulta de propiedades.

El formato exacto utilizado en GPU debe verificarse en el recurso preparado para la plataforma o en la versión cocinada. No se debe afirmar que todas las texturas son BC7, DXT o ASTC solo por encontrar un PNG de origen. La configuración móvil y de escritorio puede producir resultados distintos.

### Mipmaps y streaming

Los mipmaps son representaciones de menor resolución para objetos vistos a menor tamaño. El streaming decide qué niveles mantener según la necesidad y el presupuesto. El proyecto tiene r.TextureStreaming habilitado y un presupuesto persistente de 2048 MB para escritorio. Ese presupuesto limita la reserva del sistema de streaming; no equivale a la memoria total del juego.

Una textura con NeverStream o propiedades específicas puede seguir un tratamiento diferente. Para diagnosticar texturas borrosas se revisan la resolución original, el máximo permitido, el LODBias y la presión del pool. Para evaluar un problema de rendimiento se necesitan datos del fotograma y del consumo de memoria, además de la configuración.

## Personajes animaciones y elementos ambientales

Los recursos de animación incluyen secuencias, montajes, esqueletos, Blueprints de animación y activos auxiliares. AnimSequence representa una animación; AnimMontage organiza su reproducción, secciones y relación con la lógica; el esqueleto establece la estructura compartida por mallas y animaciones compatibles.

El personaje dispone de componentes de manos y representaciones visuales de EPP. La toma correcta, el rechazo y la apertura de puertas utilizan gestos que se coordinan con acciones lógicas. Un retraso para iniciar la puerta puede sincronizar la mano con el movimiento, sin representar la duración total de toda la animación.

Los NPC del laboratorio aportan presencia ambiental y pueden patrullar entre PuntoA y PuntoB mediante actualización continua. La lógica observada en las clases relacionadas debe distinguirse de una simulación de agentes autónomos complejos. No corresponde atribuir navegación inteligente, planificación o aprendizaje si la ruta implementada es una alternancia entre puntos.

[[DIAGRAMA:npc]]

La centrífuga dispone de lógica de construcción para apariencia y colocación de tubos. La consulta actual no mostró un EventGraph operativo de actividad comparable a las fases educativas. Debe presentarse según su función efectiva en el escenario; la existencia del modelo no acredita un ejercicio funcional de centrifugación.

## Sonido y recursos multimedia

SoundWave contiene un recurso sonoro importado. SoundCue permite organizar reproducción y comportamiento sonoro. AudioComponent permite controlar una instancia, por ejemplo detener la ebullición al apagar la fuente. Los sonidos puntuales de toma y depósito confirman acciones, mientras que la voz explica objetivos y los ambientes comunican el estado de la escena.

Los metadatos consultados incluyen archivos MP3 y WAV como fuentes. Los recursos nativos no deben describirse simplemente como una carpeta de MP3 reproducidos desde rutas externas. Los canales, duración y calidad de compresión disponibles por asset se conservan en el catálogo. La configuración de Windows establece una frecuencia de dispositivo de audio de 48000 Hz; esa cifra no implica que todas las grabaciones de origen tengan la misma frecuencia.

Los audios cargados durante la ejecución pueden necesitar inclusión explícita en el cocinado. DefaultGame.ini añade /Game/Fab/Audios y /Game/FirstPerson/Textos a las carpetas que deben cocinarse siempre. Esta decisión ayuda a conservar recursos que podrían no quedar descubiertos solo por referencias de los mapas.

## Renderizado y configuración por plataforma

### Configuración de escritorio

La configuración actual utiliza DX12 como RHI de Windows y SM6 en los formatos objetivo de D3D12. Nanite y ray tracing están desactivados a nivel de proyecto. La iluminación global permanece configurada con Lumen, mientras que r.ReflectionMethod igual a dos corresponde a reflexiones en espacio de pantalla. Desactivar ray tracing no equivale a desactivar toda iluminación dinámica.

| Parámetro | Valor persistente y consulta de sesión | Significado |
|---|---|---|
| r.Nanite.ProjectEnabled | 0 | Nanite deshabilitado a nivel del proyecto |
| r.RayTracing | 0 | Trazado de rayos deshabilitado |
| r.Lumen.HardwareRayTracing | 0 | Sin trazado Lumen por hardware |
| r.DynamicGlobalIlluminationMethod | 1 | Iluminación global Lumen configurada |
| r.ReflectionMethod | 2 | Reflexiones en espacio de pantalla |
| r.Shadow.Virtual.Enable | 0 | Virtual Shadow Maps deshabilitadas |
| r.Substrate | 1 en Config | Sistema de materiales Substrate habilitado en escritorio |
| r.TextureStreaming | 1 | Streaming de texturas habilitado |
| r.Streaming.PoolSize | 2048 | Presupuesto de streaming de texturas en MB |
| vr.InstancedStereo | 1 | Estéreo por instancias configurado |
| r.AllowStaticLighting | 0 en Config | Iluminación estática deshabilitada |

Las opciones de proyecto, las preferencias guardadas y los valores de una sesión pueden tener prioridades diferentes. Por ello, explicar una cifra de configuración no acredita que todas las versiones distribuidas se ejecutaran con esa misma calidad. Para presentar un rendimiento medido se debe indicar equipo, mapa, resolución, calidad, modalidad y método de medición.

### Prototipo Android

Config/Android contiene una configuración diferenciada: ARM64, orientación horizontal, identificador com.UPEC.LabRiesgosUPEC y nombre de versión 1.0-mobile-prototype. Se configuran OpenGL ES y Vulkan deshabilitado, con iluminación global y reflexiones desactivadas en el perfil móvil y Substrate deshabilitado. El presupuesto de texturas se reduce a 512 MB y se establece un límite de 30 FPS.

Los perfiles reducen escala de contenido, distancia, sombras y ciertos efectos. Esos ajustes describen un objetivo móvil específico y no deben atribuirse a la evaluación de escritorio. El límite de 30 FPS es un valor solicitado por configuración, no una medición que garantice que todos los dispositivos lo alcanzan.

### Rendimiento y decisiones defendibles

Las opciones actuales muestran que se controló la demanda de recursos mediante calidad configurable, streaming y reducción de características de renderizado. Para atribuir una ganancia concreta a una decisión se necesita comparar una versión anterior y posterior con la misma escena y equipo. También deben revisarse modelos con mucha geometría y texturas de alta resolución, cuya carga puede exigir preparación de datos derivados.

bThrottleCPUWhenNotForeground falso es una preferencia del editor para mantener su actividad al perder foco. Facilita tareas de desarrollo y automatización; no es una característica de la experiencia que se evalúa con participantes ni una medida de FPS del ejecutable.

## Adaptación opcional a VR mediante C++

### Relación con la modalidad evaluada

La experiencia evaluada con 32 personas utilizó pantalla, teclado y ratón. La adaptación de VR descrita en este capítulo pertenece a la arquitectura técnica disponible. Debe explicarse como implementación para un visor conectado, sin trasladar sus características a las condiciones de la evaluación no inmersiva.

### ALabVRRuntime y subsistema de mundo

ULabVRWorldSubsystem se crea para mundos de juego o PIE y genera un Actor ALabVRRuntime al iniciar. El Actor contiene origen de seguimiento, cámaras, controladores de movimiento, punteros y un panel de interfaz. Comprueba que el visor esté habilitado y conectado y que no se haya indicado nohmd.

ConfigurePawn adapta la cámara y el movimiento del personaje. El código utiliza una velocidad de desplazamiento de 150 cm por segundo para ese modo, origen de seguimiento LocalFloor y giro por incrementos de 30 grados. El joystick izquierdo mueve según la orientación horizontal de la cabeza; el derecho controla el giro. Los umbrales de activación y liberación evitan repeticiones involuntarias de determinados controles.

### Traducción de acciones

Los controles configurados con nombres OculusTouch se traducen a las acciones existentes. El gatillo derecho o A producen la interacción equivalente a E; el agarre derecho corresponde a R; Y izquierdo o B derecho se relacionan con pausa mediante P. En una interfaz modal, los gatillos pasan a accionar punteros sobre los botones. La revisión del mapeo concreto es necesaria antes de afirmar compatibilidad idéntica con cualquier mando OpenXR.

### ULabVRGameViewportClient

El cliente de viewport intercepta la incorporación y retirada de widgets cuando VR está activo y los conserva en un SOverlay. El runtime presenta ese mismo conjunto en un WidgetComponent del mundo, evitando reconstruir la lógica educativa de cada interfaz. Detecta controles interactivos para distinguir una interfaz modal de un HUD informativo.

El panel se configura a 1920 por 1080 y los punteros tienen una distancia de interacción de 500 cm. La actualización de interfaz se programa aproximadamente cada 0,1 segundos y sigue funcionando en pausa. Aunque existe un StereoLayerComponent, UpdateInterface mantiene esa capa oculta para evitar dibujar dos veces la misma interfaz. La presencia de ese componente no implica que sea la ruta visible utilizada en la implementación actual.

[[DIAGRAMA:vr]]

### Dependencias del módulo

Lab_Riesgos_UPEC.Build.cs declara Core, CoreUObject, Engine, InputCore, EnhancedInput, HeadMountedDisplay, XRBase, UMG, Slate y SlateCore. Los archivos de módulo y Target permiten compilar la parte nativa. La lógica principal de actividades continúa en Blueprints; C++ aporta la adaptación y el tratamiento de presentación e input relacionados con VR.

## Plugins y herramientas de desarrollo

El descriptor declara UnrealMCP, ModelingToolsEditorMode, WMFCodecs, OpenXR, XRBase, OpenXREyeTracker, OpenXRHandTracking, meshy, BlueprintCommentTools y PixelStreaming habilitados según sus restricciones de plataforma o editor. GameplayStateTree, NNEDenoiser y Aura aparecen deshabilitados. Esa lista debe leerse como declaración del proyecto; un plugin habilitado no demuestra que todas sus funciones se utilicen en el recorrido.

VibeUE proporciona las consultas y herramientas utilizadas para trabajar con el editor. Su servidor local en el puerto 8088 es distinto del puente heredado UnrealMCP en el puerto 55557. El manual no contiene tokens ni claves de conexión. Estas herramientas son parte del entorno de desarrollo y no de los controles que necesita aprender un participante.

Las reglas del proyecto exigen editar Blueprints mediante BlueprintService y utilizar WidgetService para UMG. Después de una modificación se compila y se guarda el asset. Las exportaciones T3D se reservan para lectura y diagnóstico; no forman parte de un procedimiento autorizado para escribir grafos. El flujo de documentación consulta recursos y no necesita alterar la lógica de las actividades.

## Empaquetado distribución y reproducción

### Diferencia entre editar cocinar y empaquetar

Editar mantiene recursos y lógica en formatos de desarrollo. Compilar convierte el código o prepara el Blueprint para ejecución. Cocinar transforma recursos para una plataforma y determina qué contenido necesita la distribución. Empaquetar reúne el ejecutable, bibliotecas, contenido y archivos necesarios para ejecutarlo fuera del editor.

DefaultGame.ini configura Development, reconstrucción completa, Pak e IoStore y compresión Oodle con método Kraken. Incluye explícitamente los mapas MenuPrincipal y Lab_Despues, las carpetas de audio y textos que deben cocinarse y Movies para su distribución. Una configuración Development no debe presentarse como si fuera automáticamente una publicación Shipping.

[[DIAGRAMA:empaquetado]]

### Archivos y configuración que deben conservarse

Para reproducir el proyecto se necesitan Content, Config, Source, descriptores y fuentes de plugins pertinentes, el .uproject y recursos externos requeridos. Los actores externos forman parte de Content. Las carpetas de caché e intermedios se regeneran; los originales de producción conviene conservarlos para futuras reimportaciones.

MIGRACION.md documenta la instalación con Unreal 5.7, Git LFS y herramientas de C++ de Visual Studio. Los SDK de Android corresponden a esa plataforma; el runtime y los controladores OpenXR corresponden al uso con visor. Una computadora destinada solo a ejecutar una distribución no necesita necesariamente el mismo conjunto de herramientas de desarrollo.

### Git y archivos binarios

.gitattributes asigna a Git LFS los .uasset, .umap, .ubulk, .uexp, recursos multimedia y varias extensiones de origen. Git almacena referencias LFS en lugar de introducir todo el binario en su historial habitual. Después de clonar, deben descargarse los objetos LFS; un archivo puntero pequeño no es el recurso completo que Unreal necesita abrir.

Las copias BAK ayudan a conservar estados de trabajo, pero aumentan el catálogo y pueden dificultar localizar la clase activa. El control de versiones debe identificar cambios de lógica y configuración. La limpieza de copias exige revisar referencias antes de eliminar recursos, para no romper el mapa ni una carga dinámica.

## Comprobación funcional y diagnóstico

### Matriz para comprobar el recorrido

La siguiente matriz organiza pruebas de mantenimiento y preparación de la demostración. Cada caso debe ejecutarse en la versión que se presentará; la existencia del caso no significa que se haya realizado una medición de rendimiento o una prueba con participantes durante esta documentación.

| Caso | Acción | Resultado esperado |
|---|---|---|
| Inicio | Abrir distribución y seleccionar inicio | Video, transición y mapa correcto |
| EPP incorrecto | Tomar un elemento fuera del orden | Rechazo y contador sin avance |
| EPP correcto | Completar los cinco elementos | Checklist y TieneEPPs verdadero |
| Puerta bloqueada | Intentar abrir sin requisito | Alerta y bloqueo |
| Puerta autorizada | Abrir con EPP completos | Gesto, movimiento y cierre por salida |
| Riesgo térmico | Intentar tomar sin guantes | Mensaje del requisito pendiente |
| Fuente activa | Intentar tomar antes de apagar | Bloqueo y mensaje correspondiente |
| Matraz | Cumplir condiciones y colocar | Transporte, ubicación y checklist |
| Video | Dejar finalizar la transición | Retirada del widget e inicio siguiente |
| Señalización | Colocar dos letreros | Delimitación completada una sola vez |
| Tacho | Colocarlo en el destino | Pinza disponible y estado actualizado |
| Vidrio | Recoger una pieza sin depositar | Pieza en pinza y contador pendiente |
| Depósito de vidrio | Depositar tres piezas | Contador completo y toallas disponibles |
| Papel | Aplicar tres hojas y recoger | Mancha cubierta y papel transportado |
| Limpieza | Depositar el papel | Área limpiada y guía a residuos |
| Contenedor erróneo | Intentar depósito en rama de rechazo | Mensaje y conservación del objeto |
| Contenedor correcto | Depositar en destino aceptado | Limpieza del transporte y finalización |
| Pausa | Pausar, ajustar y reanudar | Foco e input recuperados |
| Distribución | Ejecutar sin acceso a carpetas del autor | Videos y audios disponibles |

### Diagnóstico por síntoma

Si un objeto no puede seleccionarse, revisar colisión, distancia, trazado y estado de fase. Si puede seleccionarse pero no ejecuta la acción, seguir la conexión de input y las ramas de requisitos. Si un objeto se recoge dos veces, revisar si la colisión se desactivó y si las referencias se limpiaron. Si una fase no avanza, observar el punto exacto donde aumenta el contador.

Si un widget permanece visible o el personaje queda bloqueado, revisar la referencia de instancia, RemoveFromParent, el modo de entrada, el cursor y los bloqueos de movimiento o mirada. Si falta un audio o video en una distribución, revisar referencia, ruta de origen, cocinado y archivos incluidos. Si la carga es lenta, diferenciar compilación de datos del editor de la carga de una versión ya preparada.

### Límites y trabajo posterior

La concentración de muchas responsabilidades en BP_FirstPersonCharacter facilita compartir el estado, pero incrementa el tamaño del grafo y el esfuerzo de mantenimiento. Una posible mejora es separar la interacción y las fases en componentes o coordinadores con contratos claros. Cualquier refactorización debe conservar la secuencia, los mensajes, las referencias y los criterios de avance mediante pruebas de regresión.

También pueden unificarse variables de nombres parecidos, estandarizar interfaces entre objetos y documentar licencias junto a cada recurso de origen. La optimización requiere medir y priorizar los recursos realmente costosos. La existencia de configuraciones de calidad es una base de adaptación, no una garantía universal de desempeño.

## Preguntas técnicas para practicar la defensa

### Arquitectura y elaboración

**Cómo está construido el proyecto**

Está construido con Unreal Engine 5.7. Los mapas contienen el entorno y los actores; Blueprints implementa las actividades y UMG las interfaces. El personaje concentra detección, estados y transporte. Los actores aportan comportamientos particulares. El código C++ adapta seguimiento, controles y presentación de UMG cuando se utiliza un visor.

**Qué parte desarrollaste y qué parte corresponde a recursos incorporados**

La respuesta debe separar integración del laboratorio, diseño del recorrido, programación y configuración de la procedencia de modelos, sonidos e imágenes. El catálogo identifica rutas y archivos de origen cuando están registrados. No se debe atribuir modelado original a todos los objetos únicamente porque estén dentro del proyecto.

**Por qué elegiste Unreal Engine**

Permite integrar un escenario 3D, programación visual, interfaces, audio y video dentro de una misma aplicación, con opciones de distribución por plataforma. En este proyecto Blueprints facilitó expresar las condiciones de las actividades y conectar la retroalimentación con los objetos. Presentar estas capacidades como razones técnicas; las razones históricas personales deben responderse según el proceso real del autor.

**Es una aplicación hecha solo con Blueprints**

Las actividades están implementadas principalmente con Blueprints. También existe C++ propio para la adaptación a VR y sus interfaces. Por ello, la descripción completa es una implementación con predominio de Blueprints complementada con código nativo.

**Cuál es la función de GameMode y GameInstance**

GameMode determina las clases de juego de un mundo. GameInstance tiene una vida que atraviesa cambios de mapa. En este proyecto la clase configurada de GameInstance es BP_Instancia, por lo que no debe confundirse con otro recurso llamado BP_GameInstance.

**Por qué usar actores con componentes**

Permite combinar representación, colisión y comportamiento. El matraz roto usa componentes para sus piezas y el personaje puede ocultar una pieza concreta sin destruir el Actor completo. La puerta utiliza componentes para el volumen de interacción y la parte que gira.

**Cómo se organiza el desarrollo**

Se definen actividades y requisitos, se preparan e importan recursos, se monta el escenario, se programan interacciones y estados, se integran las interfaces y se configura la distribución. Para reproducir cambios históricos se consulta el repositorio y las copias de trabajo.

### Interacción y flujo

**Cómo sabe el sistema qué objeto quiero utilizar**

Realiza un trazado desde la cámara hacia la dirección de la mirada. El resultado indica Actor y componente. La lógica comprueba su tipo, la distancia y el estado del ejercicio antes de mostrar el prompt y permitir la acción.

**Por qué la misma tecla R sirve para varias cosas**

Porque la acción es contextual. Se evalúan el objetivo mirado y las variables de transporte y progreso. La rama correspondiente decide si R toma una herramienta, coloca un objeto o deposita un fragmento.

**Cómo impide saltarse etapas**

Mediante condiciones booleanas y contadores. Por ejemplo, exige el índice de EPP correcto, verifica guantes y apagado para manipular el matraz y habilita toallas después de los depósitos de vidrio. Las ramas de decisión autorizan o rechazan la acción.

**Cuál es el orden de EPP**

Bata, gorro, mascarilla, gafas y guantes de nitrilo en la secuencia actual. Cada objeto tiene un índice y el personaje lo compara con el contador. Una selección fuera del orden produce rechazo sin avanzar.

**Cómo se abren las puertas**

La entrada al volumen habilita el prompt y la interacción. E comprueba el requisito de EPP cuando corresponde. La apertura usa una Timeline y Lerp sobre rotación; la salida del volumen inicia el cierre inverso. La espera de 0,33 segundos coordina el gesto y el inicio de apertura.

**Se rompe el matraz por una simulación física del usuario**

La transición al incidente está programada con recursos audiovisuales y la escena preparada. Esa implementación no debe describirse como una fractura libre calculada por el impacto del usuario.

**Son seis o tres fragmentos**

El Actor conserva componentes con nombres Pieza1 a Pieza6, pero la revisión reciente del ejercicio trabaja con tres fragmentos depositados. El número de componentes visuales y el objetivo de la actividad son datos diferentes.

**Cuándo aumenta el contador del vidrio**

Al depositar la pieza en el tacho. Recogerla del suelo solo activa el estado de fragmento en pinza. Por eso se necesitan dos acciones por pieza y tres depósitos para completar la fase.

**Cómo se representa que un objeto se lleva en la mano**

Se vincula a un punto de sujeción asociado al personaje o cámara y se guarda la referencia. Al colocarlo se separa y se aplica la transformación de destino. La física y colisión se ajustan según la actividad.

**Cómo se detecta el final del ejercicio**

Cada fase modifica sus estados y la última disposición aceptada limpia el transporte y presenta la interfaz de finalización. Es un criterio de terminación del recorrido programado.

### Modelos texturas y materiales

**En qué formato están los modelos**

Dentro de Unreal se guardan como .uasset de tipo StaticMesh o SkeletalMesh. Los metadatos consultados identifican fuentes como FBX y GLB. La extensión original se responde por recurso utilizando el catálogo.

**Qué diferencia hay entre FBX y GLB**

Son formatos de intercambio. FBX permite transportar mallas, esqueletos y animaciones; GLB es la representación binaria de glTF y puede reunir la escena y sus datos. Unreal importa su contenido y crea assets nativos.

**En qué formato están las texturas**

Como recursos nativos Texture2D guardados en .uasset, con fuentes de imagen registradas como PNG, JPG, TGA y otras extensiones según el asset. El formato de origen no equivale al formato final comprimido para GPU.

**Una textura y un material son lo mismo**

Una textura aporta una imagen o datos; el material determina cómo se representa la superficie y puede combinar varias texturas. Una instancia permite cambiar parámetros de un material padre sin crear toda la lógica de nuevo.

**Para qué sirve un mapa normal**

Modifica las normales utilizadas al sombrear para sugerir detalle superficial. No convierte automáticamente ese detalle en geometría real ni en una nueva colisión.

**Qué son las UV**

Coordenadas que relacionan los puntos de la superficie del modelo con posiciones en una textura. Una distribución inadecuada puede estirar o desalinear la imagen.

**Por qué no usar siempre texturas más grandes**

Porque aumenta la demanda de memoria y almacenamiento. Debe conservarse el detalle necesario según distancia y tamaño en pantalla, aprovechando mipmaps y streaming.

**Qué es LOD y qué es Nanite**

LOD cambia la representación geométrica según el nivel de detalle necesario. Nanite es otro sistema de geometría de Unreal. En la configuración actual del proyecto Nanite está deshabilitado, aunque algunos assets puedan conservar ajustes propios relacionados.

**Todos los modelos fueron creados desde cero**

La respuesta debe basarse en la procedencia de cada colección y sus archivos de producción. La integración y programación del simulador se distinguen de la autoría de los recursos incorporados. El nombre de una carpeta no demuestra una licencia o autoría.

### Renderizado distribución y evaluación

**Se utiliza ray tracing**

La configuración y la consulta de sesión muestran r.RayTracing igual a cero. La iluminación global sigue configurada con Lumen y las reflexiones se configuran en espacio de pantalla. No debe confundirse ray tracing desactivado con ausencia de iluminación global.

**Cómo se optimizó**

Se configuraron límites de calidad, streaming de texturas y opciones de renderizado. Android tiene reducciones específicas. Para afirmar un porcentaje de mejora o FPS garantizados se necesitan mediciones comparables en el equipo de destino.

**La pantalla de carga mide el avance real**

La secuencia documentada muestra una pantalla, espera tres segundos y abre el nivel. Esa espera proporciona transición visual; no acredita un porcentaje real ni una precarga asíncrona por sí sola.

**Cómo se distribuye fuera del editor**

Se compilan módulos, se cocinan recursos para la plataforma y se empaqueta el ejecutable con el contenido necesario. Se incluyen los mapas principales y se conservan explícitamente las carpetas de audio, textos y videos requeridos.

**Por qué un recurso funciona en el editor y falla empaquetado**

Puede depender de una ruta local del autor o de un recurso que no quedó incluido durante el cocinado o staging. Deben comprobarse referencias, rutas y contenido de la distribución.

**Para qué sirve Git LFS**

Permite versionar recursos binarios grandes. Al clonar se descargan sus objetos además del repositorio. Los punteros LFS sin su binario no constituyen los recursos completos para Unreal.

**La evaluación se realizó con visor**

No. La evaluación indicada por el responsable utilizó teclado y ratón, en modalidad no inmersiva, con 32 participantes. La adaptación OpenXR y C++ pertenece a las capacidades técnicas del proyecto.

**Qué demuestran TAM y SUS**

TAM estudia aspectos de aceptación como utilidad y facilidad percibidas; SUS resume usabilidad percibida. Los resultados concretos se explican con los datos del estudio. Estos instrumentos no prueban por sí solos reducción de accidentes ni aprendizaje efectivo. [E4] [E5]

**Cuál es una limitación técnica y cómo la mejorarías**

El personaje reúne numerosas responsabilidades, lo que aumenta la complejidad de mantenimiento. Una mejora sería separar interacción, transporte y fases con interfaces claras, conservando pruebas del recorrido. También conviene mantener una ficha de procedencia de recursos y medir el coste de los assets más pesados.

## Guion de exposición y demostración

### Exposición técnica de diez minutos

| Tiempo orientativo | Contenido | Evidencia que mostrar |
|---|---|---|
| 0 a 1 minuto | Problema, objetivo y modalidad no inmersiva | Vista general del laboratorio |
| 1 a 3 minutos | Arquitectura y responsabilidades | Diagrama de arquitectura y personaje |
| 3 a 5 minutos | Entrada contextual y estados | Trazado, orden de EPP y puerta |
| 5 a 7 minutos | Riesgo térmico y limpieza | Diagramas de requisitos y depósitos |
| 7 a 8 minutos | Modelos, texturas y materiales | Un recurso y su ficha de origen |
| 8 a 9 minutos | Configuración y empaquetado | Mapas incluidos y configuración gráfica |
| 9 a 10 minutos | Alcance, evaluación y mejoras | Modalidad con 32 participantes y limitaciones |

### Demostración de una condición y su resultado

Conviene mostrar una selección incorrecta de EPP y explicar la comparación del índice, completar el equipamiento y abrir una puerta condicionada. En limpieza, recoger una pieza sin depositarla permite explicar el estado de transporte; depositarla permite mostrar el punto donde avanza el contador. Estas acciones vinculan lo que el público observa con las variables y decisiones del software.

### Si aparece una pregunta inesperada

Identificar primero si trata de una regla del ejercicio, una decisión de arquitectura, un recurso o un resultado de evaluación. Para reglas, explicar entrada, condición y salida. Para arquitectura, nombrar la clase responsable y su relación con otras. Para recursos, consultar tipo y metadatos del catálogo. Para resultados, utilizar las cifras del estudio y la modalidad realmente evaluada.

## Referencias técnicas

Las referencias locales principales son Lab_Riesgos_UPEC.uproject; Config/DefaultEngine.ini, DefaultGame.ini, DefaultInput.ini y perfiles Android; Source/Lab_Riesgos_UPEC; MIGRACION.md; docs/tesis/descripcion_tecnica_simulador_2026-10-03.md; y las consultas de recursos y Blueprints conservadas en evidencia. Los anexos identifican el origen de cada inventario.

[E1] Epic Games. FBX Content Pipeline. Documentación Unreal Engine 5.7. https://dev.epicgames.com/documentation/en-us/unreal-engine/fbx-content-pipeline?application_version=5.7

[E2] Epic Games. glTF File Format Support. Documentación Unreal Engine 5.7. https://dev.epicgames.com/documentation/en-us/unreal-engine/gltf-file-format-support-in-unreal-engine?application_version=5.7

[E3] Epic Games. Physically Based Materials. Documentación Unreal Engine 5.7. https://dev.epicgames.com/documentation/en-us/unreal-engine/physically-based-materials-in-unreal-engine?application_version=5.7

[E4] Davis, F. D. 1989. Perceived Usefulness, Perceived Ease of Use, and User Acceptance of Information Technology. MIS Quarterly, 13, 3, 319 a 340. https://doi.org/10.2307/249008

[E5] Brooke, J. 1996. SUS A quick and dirty usability scale. https://hci-studies.org/methods-and-measures/downloads/SUS_Brooke1996.pdf
