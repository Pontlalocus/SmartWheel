# Banda V-tread de una pieza

[Modelo nativo de la banda](V-Tread-TPU.FCStd) · [Conjunto en FreeCAD](SmartWheelV3.FCStd) · [Rueda montada](rueda-montada.png) · [Despiece](rueda-despiece.png)

La banda anular de TPU une los doce tacos del diseño v0.1 mediante una pared continua de 0,90 mm. Conserva el diámetro exterior nominal de 136 mm, 44 mm de ancho de banda y 24 tetones alineados con los alojamientos del núcleo PETG. La pared continua permite laminar el aro con el eje vertical y transmite el esfuerzo entre tacos. El montaje previsto es deformar la banda y asentar los tetones por sectores. Quedan por comprobar a mano el montaje sobre el borde del núcleo, la retención bajo par y la resistencia de la unión entre capas con el TPU del proveedor.

El CAD de estudio contiene la banda como un sólido válido y la malla de laminación se comprobó como una sola pieza cerrada. El modelo nativo separado coloca la cara lateral de la banda en la cama. [Informe geométrico del conjunto](geometry-report.txt)

| Por rueda | 12 tacos separados | Banda de una pieza |
| --- | ---: | ---: |
| Piezas de TPU | 12 | 1 |
| Volumen CAD (cm³) | 24,78 | 32,32 |
| Filamento, ensayo sin soporte (m) | 10,531 | 13,479 |

La prueba con soporte orgánico estimó 15,122 m para la banda, incluidos 1,643 m de soporte. El ensayo sin soporte confirma que el laminador genera trayectorias para el modelo. La impresión y retirada de soporte de los tetones interiores requieren verificación física. Los valores se obtuvieron en PrusaSlicer 2.9.7, capas de 0,20 mm, boquilla de 0,40 mm, dos perímetros y 15 % de relleno. [Resultados de laminación](slicing.csv) · [Vista de trayectorias](banda-laminada.png)

Para cuatro ruedas, el pedido baja de 48 tacos a 4 bandas de TPU. Si la tarifa incluye un cargo por pieza, el ahorro en ese concepto es de 11 cargos por rueda. La cotización baja si esos 11 cargos superan el coste adicional de material, tiempo y soporte. El precio final depende del perfil y la tarifa del proveedor.

El script `build_review.py` regenera el conjunto y su informe. `evaluate.py` genera la banda independiente, las imágenes y las cifras de laminación con el ejecutable de PrusaSlicer como argumento. Las mallas y el G-code se usan de forma temporal para el estudio.
