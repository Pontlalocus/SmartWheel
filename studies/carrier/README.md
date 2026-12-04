# Estudio de impresión del portador Smart Wheel

## Resultado

[Conjunto montado](conjunto-portador.png) · [Vista de despiece](despiece-portador.png) · [Piezas evaluadas](piezas-portador.png)

Para un módulo, el portador revisado y su bandeja Nano consumen juntos **11,882 m de filamento**, incluidos **2,429 m de soporte e interfaz**. El original en orientación publicada con soporte orgánico consume **12,090 m**, incluidos **2,904 m de soporte**. El ahorro simulado es **0,475 m de soporte (16,4 %) y 0,208 m de material total (1,7 %)**. La mejora principal es el soporte que se retira. Las piezas permanentes utilizan unos 0,267 m más de filamento y el montaje añade dos tornillos M2 × 10 con tuercas. Un cambio pequeño de perfil puede invertir el ahorro de material total.

La captura del usuario muestra ramas bajo bandejas y brazos elevados. Para cuantificar la diferencia se volvió a laminar el STL v0.1. La captura por sí sola no identifica el perfil, las longitudes de filamento ni el consumo real del servicio.

## Fase 1 · Auditoría del conjunto

Se usó como referencia el portador integrado en el módulo de rueda. Se superpusieron los tres modelos de placas recibidas a sus posiciones en el conjunto anterior y se repitió la comprobación en la variante. Los volúmenes indican invasión de sólidos nominales en mm³. Un cero indica que el cálculo no detectó invasión superior a 0,001 mm³.

| Interfaz | Datos disponibles | Resultado y decisión |
| --- | --- | --- |
| DRV8871 | PCB provisionalmente identificado con la envolvente exterior de 24,62 × 21,20, espesor medido 1,26. Alturas y agujeros en el registro dimensional. | El modelo anterior era de 25 × 17. Invasión del portador 73,518. Se amplió hacia fuera, se ajustó la altura de los clips y se abrieron zonas para terminales. Invasión final 0. |
| MT3608 | PCB medido 30,15 × 17,06 × 1,20. USB hasta 31,40. Cuatro headers y componentes en posiciones aproximadas según fotos. | El modelo anterior era de 36 × 17. Invasión 47,702. Se centró la placa, acortó el soporte y alivió el extremo USB para soltar los clips. Invasión final 0. |
| A3144 | PCB 19,2 × 15 × 1,4. Los 8 mm se miden desde el eje de los pines. El origen de los 14 mm del sensor sigue pendiente. | La cuna anterior era de 18 × 8. La superposición invadía portador 35,210, cubo 1,470 e imán 0,925. Se invirtió la cuna, se unieron los dos carriles y se situó la cara exterior del encapsulado a 1 mm nominal del imán. Invasión final 0. Confirmar punto sensible y lectura con el imán real. |
| Arduino Nano y adaptador de cinco pines | Nano 45 × 18 nominal, adaptador 16 × 10 × 1,6 y paso 2,54. | Clips y accesos nominales comprobados. Pendientes medidas del Nano recibido, espesor, USB, soldadura, enchufe y radio de curvatura de conductores. |
| N20, abrazadera y almohadilla | Cuerpo 26 × 12 × 10 supuesto, eje D nominal de 3. | El CAD verifica cierre, extracción y acceso. Faltan sección real de la caja, longitud y plano del eje, y compresión de la almohadilla. |
| Eje, acoplamiento, collarines, calces y retenedores | Eje nominal Ø5 × 55, acoplamiento 3–5 de Ø10 × 15 y collarines de Ø10 × 4 en el modelo. | Coaxialidad nominal en X, holgura radial calculada del acoplamiento 2 mm. Pendientes medidas de los componentes, tornillos prisioneros y juego axial del montaje. |
| Dos rodamientos 685 | Envolvente de catálogo 5 × 11 × 5. Separación CAD entre centros 21. | La medida de catálogo coincide con los alojamientos nominales. Pendientes diámetro impreso, ajuste y giro con el eje instalado. |
| Cubo, rueda, tacos e imán | Núcleo Ø120 × 55, exterior con tacos Ø136, imán nominal Ø5 × 2. | Envolventes de giro completo sin choque nominal. Holgura Hall nominal 0,90 mm en el tope axial modelado. Falta verificar excentricidad, cara sensible y deformación bajo carga. |
| Unión al vehículo, placa posterior e insertos | Patrón 36 × 34, cuatro M3, panel supuesto de 3 y placa posterior de 2. Tornillería M2/M3 e insertos representados por envolventes. | Verificar espesor del panel, patrón y largo útil de tornillos e insertos en el vehículo. |
| Cableado y masa | Las rutas anteriores tenían 11 cruces pendientes. El objetivo de masa es inferior a 150 g por módulo. | El arnés anterior requiere revisión con las placas recolocadas. Pesar el conjunto equipado. El consumo de impresión incluye soporte y no equivale a su masa instalada. |

[Registro dimensional](../../docs/dimensions.md) · [Interferencias de las placas](measured-overlaps.csv) · [Comprobaciones de geometría y rotación](geometry-report.txt)

## Fase 2 · Geometría y laminación

El soporte Nano se divide mediante dos uniones solapadas de 7 mm. La bandeja se apoya directamente sobre la cama al imprimir. El cuerpo conserva la bancada, el eje y los dos alojamientos de rodamiento en una pieza. Dos alojamientos de Ø2,2 mm y apoyos de Ø8 mm reciben los M2. En el CAD ambos sólidos son válidos, las envolventes de las fijaciones pasan las comprobaciones de giro y las cinco placas/adaptadores conservan la retención nominal por dos clips.

Se calcularon seis orientaciones cardinales por pieza y tres estilos de soporte de PrusaSlicer 2.9.7 (rejilla, ajustado y orgánico), para un total de **54 laminaciones** entre original, cuerpo revisado y bandeja. PETG de referencia, filamento de 1,75 mm, boquilla de 0,4, capas de 0,20, tres perímetros, relleno del 20 %, umbral de soporte 45°, distancia de contacto 0,20 mm. Los demás parámetros proceden de los valores de la CLI. Se sumó la extrusión de movimientos XY del G-code por función, incluidos los movimientos de interfaz en el soporte. Las dos piezas nuevas se laminaron por separado.

Se aplicó la función ReLU por triángulo elevado sobre la primera capa. Para área A, normal exterior n y vector vertical de impresión u, la puntuación es la suma de A × max(0, −n·u − cos(45°)), en mm² ponderados. Penaliza caras descendentes pronunciadas. Puentes, altura de ramas, accesibilidad y huella en la cama dependen de la geometría circundante. Por eso se laminaron **todas** las orientaciones y se eligió por consumo del G-code. Por ejemplo, −X tiene mejor puntuación geométrica en el cuerpo revisado, pero +Z consume menos con soporte orgánico. El mínimo comunicado corresponde a este conjunto discreto de alternativas.

| Caso, siempre +Z hacia arriba | Soporte con interfaz (m) | Total (m) |
| --- | ---: | ---: |
| Original, rejilla | 6,431 | 15,617 |
| Original, orgánico | 2,904 | 12,090 |
| Cuerpo revisado, orgánico | 2,269 | 10,505 |
| Bandeja Nano, orgánico | 0,322 | 1,540 |
| Ambas piezas, orgánico en las dos | 2,591 | 12,045 |
| Bandeja Nano, ajustado | 0,160 | 1,377 |
| **Ambas piezas, orgánico en cuerpo y ajustado en bandeja** | **2,429** | **11,882** |

Con el mismo soporte orgánico en todas las piezas, el ahorro atribuible al cambio geométrico es **10,8 % en soporte y 0,4 % en total**. El estilo ajustado en la bandeja explica el ahorro adicional. Para cuatro módulos bajo las mismas condiciones, la combinación elegida ahorraría unos 1,90 m de soporte y 0,83 m de filamento total.

### Vistas de las trayectorias calculadas

El verde representa la pieza y el naranja el soporte. Las imágenes muestran una de cada dos capas para facilitar la inspección.

| Original con árboles | Portador revisado | Bandeja separada |
| --- | --- | --- |
| ![Original](original.png) | ![Portador](portador.png) | ![Bandeja](bandeja.png) |

### Revisión física antes de fabricación

1. Superponer las placas reales y comprobar altura de soldaduras, inserción, acceso al ajuste del MT3608 y extracción de cada conector. Medir el Nano y el panel del vehículo.
2. Comprobar la lectura Hall durante una vuelta y con el eje en ambos topes. Medir la distancia mínima al imán durante el giro.
3. Probar el montaje vertical de la bandeja y el acceso a cabeza y tuerca. El solape asienta cara contra cara y debe ajustarse con una muestra de la impresora. Verificar radios de al menos 0,5 mm en los cantos nuevos y libres antes de liberar la pieza.
4. Aplicar los ensayos existentes de 5 N sobre la bandeja, 30 N radiales de servicio, 50 N radiales durante 10 s y 15 N laterales en ambos sentidos. Revisar fisuras, juego de la unión, giro libre del eje y deformación residual. La laminación no valida la resistencia entre capas.
5. Comparar con el proveedor usando su perfil para PETG, misma altura de capa, relleno y número de perímetros en ambos diseños. Revisar la primera capa y las ramas dentro de alojamientos y clips. Registrar material y peso reales de soporte y pieza.

### Archivos y reproducción

[Abrir el conjunto de estudio en FreeCAD](SmartWheelV3.FCStd). Los objetos imprimibles evaluados son Carrier y NanoTray; ambos se estudiaron con +Z hacia arriba en la posición elegida. El archivo es una variante para revisión. La versión publicada v0.1 sigue siendo la referencia para comparar resultados.

Con el Python de FreeCAD, ejecutar `build_review.py`, `check_boards.py` y `render_models.py` para generar el conjunto, detectar interferencias y reproducir las vistas. Para repetir cada barrido, pasar a `slice_study.py` el STL publicado o el FCStd del estudio, el ejecutable de PrusaSlicer y el CSV de destino. Elegir `--style organic`, `snug` o `grid` y, para la bandeja, `--part NanoTray`. Los CSV contienen toda la matriz por orientación. La opción `--preview` genera la proyección de las trayectorias para +Z.
