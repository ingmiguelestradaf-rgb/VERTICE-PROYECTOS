# Torre Cinco Puntos

**Clave:** 2026-12-13-edificio-moderna-bauhaus  ·  **Fecha:** 13 de diciembre de 2026  
**Tipología:** Edificio de departamentos   
**Corriente arquitectónica:** Moderna (Bauhaus / Movimiento Moderno)

## Concepto

Edificio de departamentos del Movimiento Moderno que aplica en Tijuana los cinco puntos de la arquitectura nueva: planta baja liberada sobre pilotis, planta libre sobre una retícula regular de marcos de concreto, fachada libre, ventanas corridas y azotea habitable. El volumen es un prisma blanco de aplanado liso que se separa del suelo: los pilotis dejan pasar la brisa marina del poniente bajo el edificio, dan sombra al acceso y unen visualmente la calle con el área verde posterior. Las ventanas corridas, en franjas horizontales continuas al norte y al sur, iluminan de forma pareja los departamentos y se protegen con el canto de la losa del sol alto de verano, mientras las testeras oriente y poniente quedan casi ciegas contra el sol de la tarde. El rojo primario de la Bauhaus aparece sólo en los cantos: la marquesina sobre los pilotis, las franjas de entrepiso y el volado de azotea que remata el prisma y sombrea el último nivel; la cubierta plana se prepara como azotea habitable para los residentes.

## Datos generales

| Concepto | Valor |
|---|---|
| Terreno | 48.00 x 50.00 m = 2,400.0 m² |
| Uso de suelo | Habitacional plurifamiliar con comercio en PB |
| Área de desplante | 936.0 m² (COS 0.39) |
| Área construida | 10,296.0 m² (CUS 4.29) |
| Niveles | 11 |
| Altura máxima | 34.5 m |
| Cajones de estacionamiento | 18 |
| Ocupantes | 240 |
| Departamentos | 60 |

## Dictamen del arquitecto

- Programa: 60 departamentos de 2 recámaras (6 por nivel × 10 niveles tipo, 240 ocupantes) en un prisma de 36.25 × 26.25 m; en planta baja de 4.50 m, lobby de 10.80 × 9.62 m (103.9 m²) entre los locales comerciales 1 y 2 (12.60 × 9.62 m, 121.2 m² c/u, con aparador a la calle) y, hacia el área verde posterior, gimnasio (131.6 m²), administración (48.5 m²) y salón de usos múltiples (166.2 m²); núcleo central con escalera, vestíbulo, dos elevadores, cuartos de máquinas, residuos y eléctrico y bodegas.
- Departamento tipo: recámara principal y recámara 2 de 3.60 × 5.50 m (19.8 m²), sala-comedor de 4.80 × 5.50 m (26.4 m²), cocina de 2.40 × 4.12 m, baño principal con vestidor y baño 2 con ventila alta: lados ≥ 2.70 m y áreas ≥ 7 m². Ventanas corridas de 1.45 m de alto (antepecho 0.90 m, cabezal 2.35 m bajo la trabe de 60 cm): recámaras 2.44 m = 3.54 m² (17.9 %), recámaras de esquina con ventana al frente y a la testera (≈ 40 %), sala-comedor en dos hojas de 1.75 m = 5.08 m² (19.2 %); todas ≥ 17.5 %. Entrepiso de 3.00 m (2.40 m libres bajo trabes), NLA +34.50 m.
- Circulación verificada en AP-02: cada departamento entra desde el pasillo común (36.00 × 1.82 m) a un vestíbulo que abre a la sala-comedor; la cocina se comunica con la sala-comedor, las recámaras tienen puerta propia desde la zona social, el baño 2 y la lavandería entran desde el vestíbulo y el baño principal sólo desde la recámara principal. Ningún local se entra por una recámara ajena, un baño o la escalera. Los 6 avisos de la revisión son las cocinas interiores, resueltas con campana y extracción mecánica al ducto de instalaciones.
- Rasgos del Movimiento Moderno: marquesina de concreto de 15 cm que vuela 1.20 m sobre 12 pilotis circulares de Ø 30 cm a ≤ 3.55 m entre ejes, ninguno frente a la puerta del lobby (motor corregido: antes quedaban 4 pilotis con claros de ~14 m frente a los aparadores); banda de ventanas corridas con paneles de aluminio en los 10 niveles tipo; volado de azotea al sur sobre el 65 % poniente del frente, que sombrea el último nivel. Ningún rasgo tapa ventanas; el rojo de acento sólo va en cantos.
- Normativa: terreno de 48 × 50 m (2,400 m²), desplante 936 m², C.O.S. 0.39, C.U.S. 4.29, 11 niveles (34.50 m), 10,296 m² construidos; 18 cajones de visitas al frente. El estacionamiento de residentes (≈ 1 cajón por departamento más locales) queda fuera del alcance y pediría sótano; hay que confirmar con el PDU de Tijuana el C.U.S., la altura y la dotación de cajones. Con más de 25 m de altura y una sola escalera, Protección Civil debe definir escalera protegida o presurizada con puertas cortafuego.

## Dictamen de ingeniería

- Veredicto: construible con ajustes a nivel de predimensionamiento (proyecto ejecutivo nivel básico para edificios). La revisión automática terminó con 0 errores y 6 avisos de cocina interior. Ajustes: tanque de gas confinado en la azotea (ver gas) y estacionamiento de residentes. Se corrigió el motor: en layout.py los pilotis de la marquesina se detenían cuando no había macizo entre aparadores (claros de ~14 m en una losa de 15 cm); ahora se reparten a ≤ 4 m, fuera de puertas y portones de cochera. En render.py la ventana corrida medía 1.30 m de alto en lugar de los 1.45 m de A-05 y AP-03.
- Estructura: marcos dúctiles de concreto, f'c = 300 kg/cm², fy = 4,200 kg/cm², Q = 3, con núcleo de escaleras y elevadores en muros de concreto de 25 cm para controlar distorsiones (≤ 0.015). Ejes 1–7 a 6.00 m en X y A–F a 5.50 / 4.12 / 6.76 / 4.12 / 5.50 m en Y. Columnas C-1 de 70 × 70 cm (Pu ≈ 406 t; área tributaria 32.6 m², CM 650 + CV 190 kg/m², 11 niveles), trabes T-1 de 30 × 60 cm (claro 6.76 m ≈ L/11) y losa maciza perimetral de 15 cm en tableros de 6.00 × 6.76 m. Los pilotis de Ø 30 cm sólo cargan la marquesina y se ligan con contratrabe a la cimentación.
- Sismo y cimentación: W ≈ 7,671 t y cortante basal ≈ 818 t (10.7 % W), con c = 0.32 supuesto; hay que confirmarlo con el espectro del sitio (MDOC-CFE 2015). Las zapatas aisladas calculadas de 4.8 m se traslapan, por lo que va losa de cimentación con contratrabes de 42 × 85 cm, con q_adm supuesta de 15 t/m² (presión media ≈ 8.2 t/m² sobre 936 m²); evaluar pilas. Se requiere estudio de mecánica de suelos.
- Hidrosanitaria: dotación de 36.0 m³/día (240 hab. × 150 L); Qm / Qmd 0.42 / 0.50 L/s, con toma de Ø 32 mm; 540 muebles (1,080 UM, Hunter ≈ 12.55 L/s), alimentación general de Ø 100 mm, cisterna de 124 m³ (2 días + 51.5 m³ contra incendio) e hidroneumático dúplex de velocidad variable; calentador de paso a gas por departamento. Sanitaria: 1,200 UD con colector de Ø 200 mm al 2 % a la red de CESPT. Pluvial: 28.3 L/s sobre 1,017 m² de azotea, volado y marquesina, con 7 bajadas de Ø 100 mm (≈ 31.5 L/s) a pozo de absorción y excedencias a la calle.
- Eléctrica, gas e incendio: carga de 257.4 kW y demanda de 193.1 kW (214.5 kVA), con acometida en media tensión de 13.2 kV y transformador de 300 kVA (≈ 563 A, 2 conductores por fase de 500 kcmil Cu); medidor CFE y centro de carga por departamento; ≈ 1,160 luminarias LED; FV opcional de ≈ 48 kWp. Gas LP: tanque estacionario de 5,000 L en azotea (IG-01), con red de cobre tipo L de Ø 3/8" a 3/4", regulador de 2 etapas y medidor por departamento. Como la azotea es habitable, el tanque va en una zona cercada de acceso restringido, ventilada, a más de 3 m de flamas y del área de residentes, apoyado sobre trabes; otra opción es llevarlo al patio posterior a nivel de piso. Contra incendio: reserva de 51.5 m³, bomba eléctrica, de combustión y jockey, gabinetes con manguera de 30 m, detección de humo y extintores PQS a cada 15 m.
- Por confirmar: factibilidades de CESPT y CFE, estudio de mecánica de suelos y espectro sísmico del sitio. El nivel básico para edificios no incluye memoria de cálculo definitiva, presupuesto ni programa de obra. Falta la firma del DRO y corresponsables.

## Materiales y acabados

Estructura de marcos de concreto reforzado con núcleo de escalera y elevadores; columnas circulares exentas de concreto aparente en planta baja (pilotis); muros de block de concreto de 15 cm con aplanado liso de cemento-arena y pintura vinílica blanca mate; cantos de losa, marquesina y volado de azotea con pintura roja óxido; ventanas corridas de aluminio natural anodizado con vidrio doble claro; barandales de tubo de acero pintado blanco; azotea plana habitable con impermeabilizante prefabricado y pendiente del 2 % a bajadas pluviales; piso de concreto pulido en planta baja y lobby; porcelanato gris claro en departamentos.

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
| Torre | Planta baja | Local comercial 1 | 12.60 x 9.62 | 121.21 |
| Torre | Planta baja | Lobby | 10.80 x 9.62 | 103.90 |
| Torre | Planta baja | Local comercial 2 | 12.60 x 9.62 | 121.21 |
| Torre | Planta baja | Pasillo sur | 36.00 x 1.82 | 65.70 |
| Torre | Planta baja | Cuarto de máquinas | 3.43 x 3.11 | 10.66 |
| Torre | Planta baja | Cuarto de residuos | 2.57 x 3.11 | 8.00 |
| Torre | Planta baja | Bodegas | 6.00 x 3.11 | 18.66 |
| Torre | Planta baja | Escaleras | 6.00 x 3.11 | 18.66 |
| Torre | Planta baja | Vestíbulo de elevadores | 6.00 x 3.11 | 18.66 |
| Torre | Planta baja | Elevadores | 6.00 x 3.11 | 18.66 |
| Torre | Planta baja | Cuarto eléctrico | 6.00 x 3.11 | 18.66 |
| Torre | Planta baja | Pasillo norte | 36.00 x 1.82 | 65.70 |
| Torre | Planta baja | Gimnasio | 13.68 x 9.62 | 131.60 |
| Torre | Planta baja | Administración | 5.04 x 9.62 | 48.48 |
| Torre | Planta baja | Salón de usos múltiples | 17.28 x 9.62 | 166.23 |
| Torre | Nivel tipo x10 | Recámara principal | 3.60 x 5.50 | 19.80 |
| Torre | Nivel tipo x10 | Baño principal | 1.98 x 4.12 | 8.16 |
| Torre | Nivel tipo x10 | Vestidor | 1.62 x 4.12 | 6.67 |
| Torre | Nivel tipo x10 | Sala-comedor | 4.80 x 5.50 | 26.40 |
| Torre | Nivel tipo x10 | Cocina | 2.40 x 4.12 | 9.89 |
| Torre | Nivel tipo x10 | Vestíbulo | 2.40 x 4.12 | 9.89 |
| Torre | Nivel tipo x10 | Recámara 2 | 3.60 x 5.50 | 19.80 |
| Torre | Nivel tipo x10 | Baño 2 | 3.60 x 2.06 | 7.42 |
| Torre | Nivel tipo x10 | Lavandería | 3.60 x 2.06 | 7.42 |
| Torre | Nivel tipo x10 | Recámara principal | 3.60 x 5.50 | 19.80 |
| Torre | Nivel tipo x10 | Baño principal | 1.98 x 4.12 | 8.16 |
| Torre | Nivel tipo x10 | Vestidor | 1.62 x 4.12 | 6.67 |
| Torre | Nivel tipo x10 | Sala-comedor | 4.80 x 5.50 | 26.40 |
| Torre | Nivel tipo x10 | Cocina | 2.40 x 4.12 | 9.89 |
| Torre | Nivel tipo x10 | Vestíbulo | 2.40 x 4.12 | 9.89 |
| Torre | Nivel tipo x10 | Recámara 2 | 3.60 x 5.50 | 19.80 |
| Torre | Nivel tipo x10 | Baño 2 | 3.60 x 2.06 | 7.42 |
| Torre | Nivel tipo x10 | Lavandería | 3.60 x 2.06 | 7.42 |
| Torre | Nivel tipo x10 | Recámara principal | 3.60 x 5.50 | 19.80 |
| Torre | Nivel tipo x10 | Baño principal | 1.98 x 4.12 | 8.16 |
| Torre | Nivel tipo x10 | Vestidor | 1.62 x 4.12 | 6.67 |
| Torre | Nivel tipo x10 | Sala-comedor | 4.80 x 5.50 | 26.40 |
| Torre | Nivel tipo x10 | Cocina | 2.40 x 4.12 | 9.89 |
| Torre | Nivel tipo x10 | Vestíbulo | 2.40 x 4.12 | 9.89 |
| Torre | Nivel tipo x10 | Recámara 2 | 3.60 x 5.50 | 19.80 |
| Torre | Nivel tipo x10 | Baño 2 | 3.60 x 2.06 | 7.42 |
| Torre | Nivel tipo x10 | Lavandería | 3.60 x 2.06 | 7.42 |
| Torre | Nivel tipo x10 | Pasillo sur | 36.00 x 1.82 | 65.70 |
| Torre | Nivel tipo x10 | Ducto de instalaciones | 3.43 x 3.11 | 10.66 |
| Torre | Nivel tipo x10 | Shut de basura | 2.57 x 3.11 | 8.00 |
| Torre | Nivel tipo x10 | Bodega de piso | 6.00 x 3.11 | 18.66 |
| Torre | Nivel tipo x10 | Escaleras | 6.00 x 3.11 | 18.66 |
| Torre | Nivel tipo x10 | Vestíbulo de elevadores | 6.00 x 3.11 | 18.66 |
| Torre | Nivel tipo x10 | Elevadores | 6.00 x 3.11 | 18.66 |
| Torre | Nivel tipo x10 | Cuarto eléctrico | 6.00 x 3.11 | 18.66 |
| Torre | Nivel tipo x10 | Pasillo norte | 36.00 x 1.82 | 65.70 |
| Torre | Nivel tipo x10 | Recámara principal | 3.60 x 5.50 | 19.80 |
| Torre | Nivel tipo x10 | Baño principal | 1.98 x 4.12 | 8.16 |
| Torre | Nivel tipo x10 | Vestidor | 1.62 x 4.12 | 6.67 |
| Torre | Nivel tipo x10 | Sala-comedor | 4.80 x 5.50 | 26.40 |
| Torre | Nivel tipo x10 | Cocina | 2.40 x 4.12 | 9.89 |
| Torre | Nivel tipo x10 | Vestíbulo | 2.40 x 4.12 | 9.89 |
| Torre | Nivel tipo x10 | Recámara 2 | 3.60 x 5.50 | 19.80 |
| Torre | Nivel tipo x10 | Baño 2 | 3.60 x 2.06 | 7.42 |
| Torre | Nivel tipo x10 | Lavandería | 3.60 x 2.06 | 7.42 |
| Torre | Nivel tipo x10 | Recámara principal | 3.60 x 5.50 | 19.80 |
| Torre | Nivel tipo x10 | Baño principal | 1.98 x 4.12 | 8.16 |
| Torre | Nivel tipo x10 | Vestidor | 1.62 x 4.12 | 6.67 |
| Torre | Nivel tipo x10 | Sala-comedor | 4.80 x 5.50 | 26.40 |
| Torre | Nivel tipo x10 | Cocina | 2.40 x 4.12 | 9.89 |
| Torre | Nivel tipo x10 | Vestíbulo | 2.40 x 4.12 | 9.89 |
| Torre | Nivel tipo x10 | Recámara 2 | 3.60 x 5.50 | 19.80 |
| Torre | Nivel tipo x10 | Baño 2 | 3.60 x 2.06 | 7.42 |
| Torre | Nivel tipo x10 | Lavandería | 3.60 x 2.06 | 7.42 |
| Torre | Nivel tipo x10 | Recámara principal | 3.60 x 5.50 | 19.80 |
| Torre | Nivel tipo x10 | Baño principal | 1.98 x 4.12 | 8.16 |
| Torre | Nivel tipo x10 | Vestidor | 1.62 x 4.12 | 6.67 |
| Torre | Nivel tipo x10 | Sala-comedor | 4.80 x 5.50 | 26.40 |
| Torre | Nivel tipo x10 | Cocina | 2.40 x 4.12 | 9.89 |
| Torre | Nivel tipo x10 | Vestíbulo | 2.40 x 4.12 | 9.89 |
| Torre | Nivel tipo x10 | Recámara 2 | 3.60 x 5.50 | 19.80 |
| Torre | Nivel tipo x10 | Baño 2 | 3.60 x 2.06 | 7.42 |
| Torre | Nivel tipo x10 | Lavandería | 3.60 x 2.06 | 7.42 |

## Láminas del anteproyecto

- **AP-01** Planta de conjunto — `planos/AP-01_planta-de-conjunto.dxf`
- **AP-02** Plantas arquitectónicas — `planos/AP-02_plantas-arquitectonicas.dxf`
- **AP-03** Fachadas y corte — `planos/AP-03_fachadas-y-corte.dxf`

---
*Anteproyecto conceptual generado automáticamente por el motor Vértice. El predimensionamiento y los cálculos de instalaciones son preliminares: no sustituyen la memoria de cálculo definitiva, el estudio de mecánica de suelos ni la revisión y firma del DRO y corresponsables.*
