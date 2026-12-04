# Módulo mecánico no inteligente — revisión A

![Módulo montado](mechanical-wheel-assembled.png)

![Vista explotada](mechanical-wheel-exploded.png)

## Objetivo

Alternativa sin electrónica al SmartWheel para el mismo robot. Conserva la rueda de césped de 120 mm de núcleo y 136 mm de diámetro exterior con banda TPU de V-treads, pero omite Arduino Nano, DRV8871, MT3608, sensor Hall, magneto, conectores y soportes de placas. Incluye el motor N20, un asiento PETG y tapa snap de dos ganchos para retener el motor sin agujeros, el acople rígido, el eje independiente de 5 mm, dos rodamientos, anillos retenedores, collares, hub, tornillería e insertos.

## Interfaz de montaje común

El eje de rueda mantiene el centro en `Z = 0 mm`. El plano de contacto con el chasis está en `Z = -20 mm`, igual que el CAD del SmartWheel actual. La placa de montaje tiene una huella nominal de 48 × 44 × 4 mm y cuatro insertos/pernos M3 en un patrón de 36 × 34 mm. Los soportes unen el carrier al flange. Se muestra una placa de chasis de 3 mm y una placa posterior de 2 mm como referencias supuestas para explicar el montaje; hay que sustituir estas cotas por las medidas reales del vehículo cuadrado antes de liberar fabricación.

La fijación elegida es una placa plana atornillada con cuatro M3 hacia insertos térmicos M3 del carrier. Distribuye el esfuerzo sobre el cuerpo, permite quitar la rueda y evita depender de que el chasis sea PETG. El patrón es común con SmartWheel; validar que el vehículo tenga material suficiente alrededor de los agujeros y que el cuadrado no interfiera con la rueda o el motor. Longitud inicial de tornillo M3×12, calculada para el espesor asumido del conjunto; verificarla con el espesor medido.

## Archivos

- `MechanicalWheel-ReviewA.FCStd`: conjunto editable de FreeCAD.
- `BuildMechanicalWheel.FCMacro`: genera modelo e informe desde la configuración central.
- `RenderMechanicalWheel.FCMacro`: guarda vistas a color ensamblada y explotada.
- `geometry-report.txt`: comprobaciones geométricas de la revisión A.
- `mechanical-wheel-assembled.png`, `mechanical-wheel-exploded.png`: visualizaciones para revisar el concepto.
- `../../config/assembly.json` → `mechanical_only_review`: dimensiones fuente en mm y estados de evidencia.

## Revisión actual y límites

El informe confirma la coincidencia nominal del eje, plano de montaje, patrón de pernos, separación de extremos del eje y holgura envolvente al girar la rueda 360°. Las formas CAD son envelopes simplificados; no son una verificación de carga estructural, rendimiento sobre césped, ni una confirmación de roscas, tolerancias o ajuste de impresión. Las cotas del motor, acople, collares y retenedores son estimadas. Las cotas del cuerpo del vehículo siguen pendientes. El requisito de redondeo mínimo de 0,5 mm para aristas impresas queda como puerta de fabricación; este modelo de revisión aún no valida todas las aristas. No se incluyen exportaciones STL de fabricación.

Antes de aprobar: comparar ambas variantes contra el vehículo real; confirmar espesor, dimensiones y agujeros de su cuerpo; verificar los elementos comprados y las longitudes de eje/acople; revisar la interfaz común y la accesibilidad de tornillos; hacer análisis de carga y prototipo de ajuste. Después de esa revisión se puede decidir si preparar piezas de fabricación.

## Regenerar

Con FreeCAD 1.1:

```powershell
& 'C:\Program Files\FreeCAD 1.1\bin\freecadcmd.exe' 'studies\mechanical-only\BuildMechanicalWheel.FCMacro'
& 'C:\Program Files\FreeCAD 1.1\bin\freecad.exe' 'studies\mechanical-only\RenderMechanicalWheel.FCMacro'
```
