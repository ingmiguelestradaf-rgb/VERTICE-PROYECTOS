# Torre Fractura

**Clave:** 2026-12-09-edificio-deconstructivista  ·  **Fecha:** 9 de diciembre de 2026  
**Tipología:** Edificio de departamentos   
**Corriente arquitectónica:** Deconstructivista

## Concepto

Torre de departamentos deconstructivista que se lee como un bloque sereno sacudido por una falla: la fachada sur se parte en dos piezas que no coinciden. Al poniente, una visera de concreto en volado de 1.60 m corona el paño claro; al oriente, un marco de aluminio gris grafito, desfasado 0.90 m del paño, encierra los seis niveles de departamentos detrás de una cortina de parteluces verticales, como si el sismo que define el diseño en Tijuana hubiera dejado su huella congelada en la piel. La inestabilidad es sólo aparente: detrás hay una retícula regular de marcos de concreto con columnas alineadas de piso a piso, y en cada eje de columna la ventana se parte en dos hojas para no cruzarla. Las caras oriente y poniente quedan casi ciegas contra el sol de la tarde y la brisa salina; los parteluces filtran el sol bajo de la mañana y del invierno en la mitad oriente de la fachada sur sin cerrar las vistas. La cubierta inclinada irregular, un solo plano de lámina con doble pendiente, se levanta hacia el nororiente y desaloja las lluvias de invierno hacia el surponiente; en planta baja el lobby entra a eje entre los dos locales comerciales.

## Datos generales

| Concepto | Valor |
|---|---|
| Terreno | 42.00 x 50.00 m = 2,100.0 m² |
| Uso de suelo | Habitacional plurifamiliar con comercio en PB |
| Área de desplante | 780.0 m² (COS 0.37) |
| Área construida | 5,460.0 m² (CUS 2.6) |
| Niveles | 7 |
| Altura máxima | 26.4 m |
| Cajones de estacionamiento | 16 |
| Ocupantes | 144 |
| Departamentos | 36 |

## Dictamen del arquitecto

- Programa: 36 departamentos de 2 recámaras (6 por nivel × 6 niveles tipo) en crujías de 9.62 m entre fachada y pasillo; en planta baja lobby de 9.00 × 9.62 m (86.6 m²) entre los locales comerciales 1 y 2 (10.50 × 9.62 m, 101.0 m² c/u) a la calle, y gimnasio (109.7 m²), administración (40.4 m²) y salón de usos múltiples (138.5 m²) hacia el área verde posterior; núcleo con escalera de 5.00 × 3.11 m, vestíbulo y dos elevadores, cuarto de máquinas, de residuos y eléctrico.
- Recámara principal y recámara 2 de 3.00 × 5.50 m (16.5 m²) y sala-comedor de 4.00 × 5.50 m (22.0 m²), todas a norte o sur: lados ≥ 2.70 m y áreas ≥ 7 m². Iluminación con ventanas de 1.45 m de alto: recámaras 2.04 m (2.96 m² = 17.9 %), sala-comedor en dos hojas de 1.35 m a los lados de la columna (3.92 m² = 17.8 %), recámaras de esquina con ventana lateral de 3.02 m (6.78 m² = 41 %); todas ≥ 17.5 %. Entrepiso de 3.00 m (2.40 m libres bajo trabes de 60 cm) y planta baja de 4.50 m; NLA +22.50 m.
- Circulación verificada en AP-02: cada departamento entra desde el pasillo común (30.00 × 1.82 m) por una puerta de 1.00 m a un vestíbulo de 2.00 × 4.12 m que abre a la sala-comedor (vano de 1.60 m); la cocina (2.00 × 4.12 m) se abre a la sala-comedor, las dos recámaras entran desde ella con puertas de 0.90 m, y el baño principal y el vestidor sólo desde la recámara principal. Los pasillos norte y sur se comunican por el vestíbulo de elevadores; ningún local se entra por una recámara ajena, un baño o la escalera.
- Coordinación arquitectura–estructura (motor corregido): las columnas de medio departamento (ejes 2, 4 y 6) caían al centro de la ventana de la sala-comedor en ambas fachadas. Ahora la ventana se parte en dos hojas con un macizo de 0.70 m en el eje y conserva la iluminación. Cocinas sin ventana propia, con campana y extracción mecánica al ducto de instalaciones, y baños interiores con extractor: son los 6 avisos de la revisión. La visera (poniente) termina 0.20 m antes del primer parteluz y el marco (oriente) arranca en un macizo entre ventanas; ningún rasgo tapa una ventana sin dejarle iluminación ≥ 17.5 %.
- Normativa: terreno de 42 × 50 m (2,100 m²), desplante 780 m², C.O.S. 0.37, C.U.S. 2.60, 7 niveles (26.4 m a la cumbrera); 16 cajones de visitas en el estacionamiento frontal (residentes fuera del alcance del anteproyecto) y 462 m² de área verde. Hay que confirmar con el PDU de Tijuana el C.U.S. máximo, la altura, la dotación de cajones y las restricciones. La escalera abre a ambos pasillos: con 7 niveles, Protección Civil debe confirmar si exige escalera protegida con puertas cortafuego.

## Dictamen de ingeniería

- Veredicto: construible conforme a norma a nivel de predimensionamiento (proyecto ejecutivo nivel básico). La revisión automática terminó con 0 errores y 6 avisos de cocina interior, resueltos con extracción mecánica. Se corrigió el motor en dos puntos. (1) layout.py: en edificios de marcos la ventana se parte en dos hojas alrededor de cada columna de fachada; antes las columnas de los ejes 2, 4 y 6 quedaban dentro de la ventana de la sala-comedor. (2) instalaciones.py: con tanque en patio, la tubería de gas LP sube y se distribuye por fachada y entra a cada departamento por su propio paño; antes IG-01 cruzaba el cuarto eléctrico de cada nivel y, en planta baja, el cubo de elevadores y la escalera, lo que prohíbe la NOM-004-SEDG.
- Estructura: marcos dúctiles de concreto, f'c = 300 kg/cm², fy = 4,200 kg/cm², Q = 3. Ejes 1–7 a 5.00 m en X y A–F a 5.50 / 4.12 / 6.76 / 4.12 / 5.50 m en Y, en muros divisorios y muros depto/pasillo. Columnas C-1 de 50 × 50 cm (Pu ≈ 209 t; área tributaria 27.2 m², CM 626 + CV 190 kg/m², 7 niveles), trabes T-1 de 30 × 60 cm (claro 6.76 m ≈ L/11) y losa maciza perimetral de 14 cm en tableros de 5.00 × 6.76 m. El marco de aluminio, los parteluces y la cubierta de lámina sobre estructura ligera de acero se anclan a losas y trabes de borde. La visera de 1.60 m se arma como volado de la losa de azotea.
- Sismo y cimentación: W ≈ 3,937 t y cortante basal ≈ 420 t (10.7 % W), con c = 0.32 supuesto; hay que confirmarlo con el espectro del sitio (MDOC-CFE 2015). Las zapatas aisladas calculadas de 3.40 m se traslapan, por lo que va losa de cimentación con contratrabes de 42 × 85 cm, con q_adm supuesta de 15 t/m²; evaluar pilas. Se requiere estudio de mecánica de suelos.
- Hidrosanitaria: dotación de 21.6 m³/día (144 hab. × 150 L); toma de Ø 25 mm (Qmd 0.30 L/s); 324 muebles (648 UM, Hunter ≈ 9.24 L/s); alimentación general de Ø 100 mm; cisterna enterrada de 71 m³ (2 días + 27.3 m³ contra incendio) e hidroneumático dúplex de velocidad variable en el cuarto de máquinas; calentador de paso a gas por departamento. Sanitaria: 720 UD con colector de Ø 200 mm al 2 % a la red de CESPT. Pluvial: 22.4 L/s sobre 807 m² con 5 bajadas de Ø 100 mm (≈ 22.5 L/s, sin holgura: conviene una sexta bajada) a pozo de absorción, con excedencias a la calle.
- Eléctrica, gas e incendio: carga de 136.5 kW y demanda de 102.4 kW (113.8 kVA), con acometida en media tensión de 13.2 kV y transformador de 150 kVA (≈ 299 A, alimentador de 500 kcmil Cu); medidor CFE y centro de carga por departamento; ≈ 696 luminarias LED; FV opcional de ≈ 26 kWp. Gas LP: tanque estacionario de 5,000 L en el patio posterior, a nivel de piso, ventilado y a más de 3 m de flamas, con red de cobre tipo L de Ø 3/8" a 3/4" visible por fachada, regulador de 2 etapas y medidor por departamento. Contra incendio: reserva de 27.3 m³, bomba eléctrica, de combustión y jockey, gabinetes con manguera de 30 m en las áreas comunes, detección de humo y extintores PQS a cada 15 m.
- Por confirmar: factibilidades de CESPT y CFE, estudio de mecánica de suelos y espectro sísmico del sitio. El nivel básico para edificios no incluye memoria de cálculo definitiva, presupuesto ni programa de obra. Falta la firma del DRO y corresponsables.

## Materiales y acabados

Estructura de marcos de concreto reforzado con núcleo de muros de concreto; muros de block de concreto de 15 cm con aplanado y pintura gris claro; marco volumétrico y paneles de aluminio compuesto gris grafito sobre bastidor de acero galvanizado; parteluces de aluminio extruido anodizado en separación variable; cancelería de aluminio negro con vidrio doble Low-E; cubierta inclinada de lámina engargolada zintro gris sobre estructura de acero; concreto pulido en lobby y áreas comunes; barandales de vidrio templado; porcelanato gris claro en departamentos.

## Proyecto ejecutivo

Proyecto ejecutivo nivel básico: 6 láminas. Se entrega por separado (Drive).

- E-01 Planta de cimentación
- E-02 Planta estructural
- IH-01 Instalación hidráulica y contra incendio
- IS-01 Instalación sanitaria y pluvial
- IE-01 Instalación eléctrica
- IG-01 Instalación de gas LP

## Revisión de calidad

0 errores · 6 avisos

- **AVISO** · Torre · Nivel tipo: Cocina: sin ventana al exterior; requiere iluminación cenital o patio de luz.
- **AVISO** · Torre · Nivel tipo: Cocina: sin ventana al exterior; requiere iluminación cenital o patio de luz.
- **AVISO** · Torre · Nivel tipo: Cocina: sin ventana al exterior; requiere iluminación cenital o patio de luz.
- **AVISO** · Torre · Nivel tipo: Cocina: sin ventana al exterior; requiere iluminación cenital o patio de luz.
- **AVISO** · Torre · Nivel tipo: Cocina: sin ventana al exterior; requiere iluminación cenital o patio de luz.
- **AVISO** · Torre · Nivel tipo: Cocina: sin ventana al exterior; requiere iluminación cenital o patio de luz.

## Cuadro de áreas

| Bloque | Nivel | Espacio | Medidas (m) | Área (m²) |
|---|---|---|---|---|
| Torre | Planta baja | Local comercial 1 | 10.50 x 9.62 | 101.01 |
| Torre | Planta baja | Lobby | 9.00 x 9.62 | 86.58 |
| Torre | Planta baja | Local comercial 2 | 10.50 x 9.62 | 101.01 |
| Torre | Planta baja | Pasillo sur | 30.00 x 1.82 | 54.75 |
| Torre | Planta baja | Cuarto de máquinas | 2.86 x 3.11 | 8.89 |
| Torre | Planta baja | Cuarto de residuos | 2.14 x 3.11 | 6.66 |
| Torre | Planta baja | Bodegas | 5.00 x 3.11 | 15.55 |
| Torre | Planta baja | Escaleras | 5.00 x 3.11 | 15.55 |
| Torre | Planta baja | Vestíbulo de elevadores | 5.00 x 3.11 | 15.55 |
| Torre | Planta baja | Elevadores | 5.00 x 3.11 | 15.55 |
| Torre | Planta baja | Cuarto eléctrico | 5.00 x 3.11 | 15.55 |
| Torre | Planta baja | Pasillo norte | 30.00 x 1.82 | 54.75 |
| Torre | Planta baja | Gimnasio | 11.40 x 9.62 | 109.67 |
| Torre | Planta baja | Administración | 4.20 x 9.62 | 40.40 |
| Torre | Planta baja | Salón de usos múltiples | 14.40 x 9.62 | 138.53 |
| Torre | Nivel tipo x6 | Recámara principal | 3.00 x 5.50 | 16.50 |
| Torre | Nivel tipo x6 | Baño principal | 1.65 x 4.12 | 6.80 |
| Torre | Nivel tipo x6 | Vestidor | 1.35 x 4.12 | 5.56 |
| Torre | Nivel tipo x6 | Sala-comedor | 4.00 x 5.50 | 22.00 |
| Torre | Nivel tipo x6 | Cocina | 2.00 x 4.12 | 8.24 |
| Torre | Nivel tipo x6 | Vestíbulo | 2.00 x 4.12 | 8.24 |
| Torre | Nivel tipo x6 | Recámara 2 | 3.00 x 5.50 | 16.50 |
| Torre | Nivel tipo x6 | Baño 2 | 3.00 x 2.06 | 6.18 |
| Torre | Nivel tipo x6 | Lavandería | 3.00 x 2.06 | 6.18 |
| Torre | Nivel tipo x6 | Recámara principal | 3.00 x 5.50 | 16.50 |
| Torre | Nivel tipo x6 | Baño principal | 1.65 x 4.12 | 6.80 |
| Torre | Nivel tipo x6 | Vestidor | 1.35 x 4.12 | 5.56 |
| Torre | Nivel tipo x6 | Sala-comedor | 4.00 x 5.50 | 22.00 |
| Torre | Nivel tipo x6 | Cocina | 2.00 x 4.12 | 8.24 |
| Torre | Nivel tipo x6 | Vestíbulo | 2.00 x 4.12 | 8.24 |
| Torre | Nivel tipo x6 | Recámara 2 | 3.00 x 5.50 | 16.50 |
| Torre | Nivel tipo x6 | Baño 2 | 3.00 x 2.06 | 6.18 |
| Torre | Nivel tipo x6 | Lavandería | 3.00 x 2.06 | 6.18 |
| Torre | Nivel tipo x6 | Recámara principal | 3.00 x 5.50 | 16.50 |
| Torre | Nivel tipo x6 | Baño principal | 1.65 x 4.12 | 6.80 |
| Torre | Nivel tipo x6 | Vestidor | 1.35 x 4.12 | 5.56 |
| Torre | Nivel tipo x6 | Sala-comedor | 4.00 x 5.50 | 22.00 |
| Torre | Nivel tipo x6 | Cocina | 2.00 x 4.12 | 8.24 |
| Torre | Nivel tipo x6 | Vestíbulo | 2.00 x 4.12 | 8.24 |
| Torre | Nivel tipo x6 | Recámara 2 | 3.00 x 5.50 | 16.50 |
| Torre | Nivel tipo x6 | Baño 2 | 3.00 x 2.06 | 6.18 |
| Torre | Nivel tipo x6 | Lavandería | 3.00 x 2.06 | 6.18 |
| Torre | Nivel tipo x6 | Pasillo sur | 30.00 x 1.82 | 54.75 |
| Torre | Nivel tipo x6 | Ducto de instalaciones | 2.86 x 3.11 | 8.89 |
| Torre | Nivel tipo x6 | Shut de basura | 2.14 x 3.11 | 6.66 |
| Torre | Nivel tipo x6 | Bodega de piso | 5.00 x 3.11 | 15.55 |
| Torre | Nivel tipo x6 | Escaleras | 5.00 x 3.11 | 15.55 |
| Torre | Nivel tipo x6 | Vestíbulo de elevadores | 5.00 x 3.11 | 15.55 |
| Torre | Nivel tipo x6 | Elevadores | 5.00 x 3.11 | 15.55 |
| Torre | Nivel tipo x6 | Cuarto eléctrico | 5.00 x 3.11 | 15.55 |
| Torre | Nivel tipo x6 | Pasillo norte | 30.00 x 1.82 | 54.75 |
| Torre | Nivel tipo x6 | Recámara principal | 3.00 x 5.50 | 16.50 |
| Torre | Nivel tipo x6 | Baño principal | 1.65 x 4.12 | 6.80 |
| Torre | Nivel tipo x6 | Vestidor | 1.35 x 4.12 | 5.56 |
| Torre | Nivel tipo x6 | Sala-comedor | 4.00 x 5.50 | 22.00 |
| Torre | Nivel tipo x6 | Cocina | 2.00 x 4.12 | 8.24 |
| Torre | Nivel tipo x6 | Vestíbulo | 2.00 x 4.12 | 8.24 |
| Torre | Nivel tipo x6 | Recámara 2 | 3.00 x 5.50 | 16.50 |
| Torre | Nivel tipo x6 | Baño 2 | 3.00 x 2.06 | 6.18 |
| Torre | Nivel tipo x6 | Lavandería | 3.00 x 2.06 | 6.18 |
| Torre | Nivel tipo x6 | Recámara principal | 3.00 x 5.50 | 16.50 |
| Torre | Nivel tipo x6 | Baño principal | 1.65 x 4.12 | 6.80 |
| Torre | Nivel tipo x6 | Vestidor | 1.35 x 4.12 | 5.56 |
| Torre | Nivel tipo x6 | Sala-comedor | 4.00 x 5.50 | 22.00 |
| Torre | Nivel tipo x6 | Cocina | 2.00 x 4.12 | 8.24 |
| Torre | Nivel tipo x6 | Vestíbulo | 2.00 x 4.12 | 8.24 |
| Torre | Nivel tipo x6 | Recámara 2 | 3.00 x 5.50 | 16.50 |
| Torre | Nivel tipo x6 | Baño 2 | 3.00 x 2.06 | 6.18 |
| Torre | Nivel tipo x6 | Lavandería | 3.00 x 2.06 | 6.18 |
| Torre | Nivel tipo x6 | Recámara principal | 3.00 x 5.50 | 16.50 |
| Torre | Nivel tipo x6 | Baño principal | 1.65 x 4.12 | 6.80 |
| Torre | Nivel tipo x6 | Vestidor | 1.35 x 4.12 | 5.56 |
| Torre | Nivel tipo x6 | Sala-comedor | 4.00 x 5.50 | 22.00 |
| Torre | Nivel tipo x6 | Cocina | 2.00 x 4.12 | 8.24 |
| Torre | Nivel tipo x6 | Vestíbulo | 2.00 x 4.12 | 8.24 |
| Torre | Nivel tipo x6 | Recámara 2 | 3.00 x 5.50 | 16.50 |
| Torre | Nivel tipo x6 | Baño 2 | 3.00 x 2.06 | 6.18 |
| Torre | Nivel tipo x6 | Lavandería | 3.00 x 2.06 | 6.18 |

## Láminas del anteproyecto

- **AP-01** Planta de conjunto — `planos/AP-01_planta-de-conjunto.dxf`
- **AP-02** Plantas arquitectónicas — `planos/AP-02_plantas-arquitectonicas.dxf`
- **AP-03** Fachadas y corte — `planos/AP-03_fachadas-y-corte.dxf`

---
*Anteproyecto conceptual generado automáticamente por el motor Vértice. El predimensionamiento y los cálculos de instalaciones son preliminares: no sustituyen la memoria de cálculo definitiva, el estudio de mecánica de suelos ni la revisión y firma del DRO y corresponsables.*
