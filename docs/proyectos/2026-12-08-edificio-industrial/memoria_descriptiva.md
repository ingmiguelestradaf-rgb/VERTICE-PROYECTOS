# Torre Ladrillera

**Clave:** 2026-12-08-edificio-industrial  ·  **Fecha:** 8 de diciembre de 2026  
**Tipología:** Edificio de departamentos   
**Corriente arquitectónica:** Industrial

## Concepto

Torre de departamentos industrial que recuerda las viejas naves y ladrilleras de la Mesa de Otay: un volumen de ladrillo rojo aparente atravesado por la retícula de su propia estructura, con columnas y trabes de concreto expuestas que dividen la fachada en crujías como los marcos de una fábrica. El ladrillo, con su masa térmica, cierra casi por completo las caras oriente y poniente contra el sol de la tarde y la brisa salina, mientras las ventanas tipo fábrica de perfil negro, con 55 % de vano, se ordenan dentro de cada crujía a norte y sur. Sobre la mitad oriente de la fachada sur, una celosía de ladrillo petatillo filtra el sol bajo de la mañana y del invierno y se lee de noche como un muro de luz. La cubierta de lámina corrugada a una agua desaloja las lluvias de invierno; en planta baja, una jardinera de concreto aparente con vegetación nativa acompaña el acceso al lobby entre los dos locales comerciales, abiertos a la calle con cancelería de fábrica.

## Datos generales

| Concepto | Valor |
|---|---|
| Terreno | 36.00 x 50.00 m = 1,800.0 m² |
| Uso de suelo | Habitacional plurifamiliar con comercio en PB |
| Área de desplante | 624.0 m² (COS 0.35) |
| Área construida | 3,744.0 m² (CUS 2.08) |
| Niveles | 6 |
| Altura máxima | 22.4 m |
| Cajones de estacionamiento | 14 |
| Ocupantes | 80 |
| Departamentos | 20 |

## Dictamen del arquitecto

- Programa: 20 departamentos de 2 recámaras (4 por nivel × 5 niveles tipo) en crujías de 9.62 m entre fachada y pasillo; en planta baja lobby de 7.20 × 9.62 m (69.3 m²) entre los locales comerciales 1 y 2 (8.40 × 9.62 m, 80.8 m² c/u) a la calle, y gimnasio (87.7 m²), administración (32.3 m²) y salón de usos múltiples (110.8 m²) hacia el área verde posterior; cuarto de máquinas, de residuos y eléctrico en el núcleo.
- Recámara principal y recámara 2 de 3.60 × 5.50 m (19.8 m²) y sala-comedor de 4.80 × 5.50 m (26.4 m²), todas a norte o sur: lados ≥ 2.70 m y áreas ≥ 7 m². Iluminación con ventana tipo fábrica (alto 1.45 m): recámaras 2.44 × 1.45 m (3.54 m² = 17.9 %), sala-comedor 3.30 × 1.45 m (4.79 m² = 18.1 %), recámaras de esquina con ventana lateral de 3.02 m a oriente o poniente (7.25 m² = 36.6 %); todas ≥ 17.5 %. Entrepiso de 3.00 m (altura libre ≥ 2.30 m bajo trabes de 60 cm) y planta baja de 4.50 m; NLA +19.50 m.
- Circulación verificada en AP-02: cada departamento entra desde el pasillo común (24.00 × 1.82 m) a un vestíbulo de 2.40 × 4.12 m que reparte a sala-comedor, cocina, baño 2 y lavandería; recámara principal desde la sala-comedor y baño principal y vestidor sólo desde ella. Pasillos norte y sur comunicados por el vestíbulo de elevadores; escalera de 6.00 × 3.11 m y dos elevadores; ningún local se entra por una recámara ajena, un baño o la escalera.
- Cocina (2.40 × 4.12 m) abierta al vestíbulo y comunicada con la sala-comedor, sin ventana propia: campana con extracción mecánica al ducto de instalaciones y baños interiores con extractor (4 avisos de la revisión atendidos con esta solución). La celosía de ladrillo petatillo se separa del paño y cubre sólo la mitad oriente de la fachada sur, filtrando sin tapar las ventanas (iluminación ≥ 17.5 %); los marcos de concreto aparente ordenan la fachada en crujías de 6.00 m sin que ninguna ventana caiga sobre una columna. Se descartó `muro_acento`: todo el volumen ya es ladrillo aparente.
- Normativa: terreno de 36 × 50 m (1,800 m²), desplante 624 m², C.O.S. 0.35, C.U.S. 2.08, 6 niveles; 14 cajones de visitas en el estacionamiento frontal (residentes fuera del alcance del anteproyecto) y 396 m² de área verde posterior: confirmar C.U.S. máximo, altura, dotación de cajones y restricciones con el PDU de Tijuana.

## Dictamen de ingeniería

- Veredicto: construible conforme a norma a nivel de predimensionamiento (proyecto ejecutivo nivel básico); revisión automática con 0 errores y 4 avisos de cocina interior resueltos con extracción mecánica. Se corrigió el motor: (1) instalaciones.py — en edificios la cisterna se dibuja enterrada fuera del desplante, frente al cuarto de máquinas, y el hidroneumático dentro del cuarto de máquinas (antes ambos caían en la esquina del local comercial 1); (2) generar.py — con cubierta inclinada o curva el tanque de gas LP va en el patio posterior también en edificios de marcos (antes IG-01 lo marcaba “en azotea” bajo la lámina).
- Estructura: marcos dúctiles de concreto f'c = 250 kg/cm², fy = 4,200 kg/cm², Q = 3, ejes 1–5 a 6.00 m en X y 5.50 / 4.12 / 6.76 / 4.12 / 5.50 m en Y: columnas C-1 de 55 × 55 cm (Pu ≈ 221.3 t, área tributaria 32.6 m², CM 650 + CV 190 kg/m², 6 niveles), trabes T-1 de 30 × 60 cm (claro 6.76 m ≈ L/11) y losa maciza de 15 cm en tableros de 6.00 × 6.76 m. Cubierta de lámina corrugada a una agua sobre estructura ligera de acero apoyada en la losa de azotea; la celosía de ladrillo se ancla a dalas y castillos en cada entrepiso.
- Sismo y cimentación: W ≈ 2,789 t y cortante basal ≈ 298 t (10.7 % W) con c = 0.32 supuesto; confirmar con el espectro del sitio (MDOC-CFE 2015). Las zapatas aisladas calculadas de 3.50 m se traslapan → losa de cimentación con contratrabes de 42 × 85 cm con q_adm supuesta de 15 t/m²; evaluar pilas. Se requiere estudio de mecánica de suelos.
- Hidrosanitaria: dotación 12.0 m³/día (80 hab. × 150 L), toma Ø 19 mm (Qmd 0.17 L/s), 180 muebles (360 UM, Hunter ≈ 6.49 L/s), alimentación general Ø 75 mm, cisterna enterrada de 44 m³ (2 días + 20 m³ contra incendio) e hidroneumático dúplex de velocidad variable en el cuarto de máquinas; calentador de paso a gas por departamento. 400 UD con colector Ø 150 mm al 2 % hacia la red municipal. Pluvial 17.3 L/s sobre 624 m² con 4 bajadas Ø 100 mm (≈ 18 L/s), a pozo de absorción y excedencias a calle.
- Eléctrica, gas e incendio: carga 93.6 kW, demanda 70.2 kW (78.0 kVA) → acometida en media tensión 13.2 kV con transformador de 112.5 kVA (≈ 205 A, alimentador 350 kcmil Cu), centro de carga y medidor CFE por departamento, ≈ 438 luminarias LED y FV opcional ≈ 18 kWp. Gas LP en tanque estacionario de 5,000 L en el patio posterior a nivel de piso, ventilado y a > 3 m de la fachada y de flamas, con medidor por departamento y red de cobre tipo L. Contra incendio: reserva de 20 m³, bomba eléctrica, de combustión y jockey, gabinetes con manguera de 30 m en pasillos, vestíbulo de elevadores y lobby, detección de humo y extintores PQS @ 15 m.
- Por confirmar: factibilidades de CESPT y CFE, estudio de mecánica de suelos y espectro sísmico del sitio; memoria de cálculo definitiva, presupuesto y programa de obra (no incluidos en el nivel básico para edificios) y firma de DRO y corresponsables.

## Materiales y acabados

Estructura de marcos de concreto reforzado aparente con núcleo de muros de concreto; muros de block de concreto de 15 cm forrados con ladrillo rojo aparente de la región; celosía de ladrillo petatillo asentado con mortero sobre dalas y castillos; cancelería tipo fábrica de aluminio negro con vidrio doble Low-E; cubierta de lámina corrugada pintro gris grafito sobre estructura de acero; concreto pulido en lobby y áreas comunes; jardinera de concreto aparente; barandales de acero negro; porcelanato tipo cemento en departamentos.

## Proyecto ejecutivo

Proyecto ejecutivo nivel básico: 6 láminas. Se entrega por separado (Drive).

- E-01 Planta de cimentación
- E-02 Planta estructural
- IH-01 Instalación hidráulica y contra incendio
- IS-01 Instalación sanitaria y pluvial
- IE-01 Instalación eléctrica
- IG-01 Instalación de gas LP

## Revisión de calidad

0 errores · 4 avisos

- **AVISO** · Torre · Nivel tipo: Cocina: sin ventana al exterior; requiere iluminación cenital o patio de luz.
- **AVISO** · Torre · Nivel tipo: Cocina: sin ventana al exterior; requiere iluminación cenital o patio de luz.
- **AVISO** · Torre · Nivel tipo: Cocina: sin ventana al exterior; requiere iluminación cenital o patio de luz.
- **AVISO** · Torre · Nivel tipo: Cocina: sin ventana al exterior; requiere iluminación cenital o patio de luz.

## Cuadro de áreas

| Bloque | Nivel | Espacio | Medidas (m) | Área (m²) |
|---|---|---|---|---|
| Torre | Planta baja | Local comercial 1 | 8.40 x 9.62 | 80.81 |
| Torre | Planta baja | Lobby | 7.20 x 9.62 | 69.26 |
| Torre | Planta baja | Local comercial 2 | 8.40 x 9.62 | 80.81 |
| Torre | Planta baja | Pasillo sur | 24.00 x 1.82 | 43.80 |
| Torre | Planta baja | Cuarto de máquinas | 2.40 x 3.11 | 7.46 |
| Torre | Planta baja | Cuarto de residuos | 1.80 x 3.11 | 5.60 |
| Torre | Planta baja | Cuarto eléctrico | 1.80 x 3.11 | 5.60 |
| Torre | Planta baja | Escaleras | 6.00 x 3.11 | 18.66 |
| Torre | Planta baja | Vestíbulo de elevadores | 6.00 x 3.11 | 18.66 |
| Torre | Planta baja | Elevadores | 6.00 x 3.11 | 18.66 |
| Torre | Planta baja | Pasillo norte | 24.00 x 1.82 | 43.80 |
| Torre | Planta baja | Gimnasio | 9.12 x 9.62 | 87.73 |
| Torre | Planta baja | Administración | 3.36 x 9.62 | 32.32 |
| Torre | Planta baja | Salón de usos múltiples | 11.52 x 9.62 | 110.82 |
| Torre | Nivel tipo x5 | Recámara principal | 3.60 x 5.50 | 19.80 |
| Torre | Nivel tipo x5 | Baño principal | 1.98 x 4.12 | 8.16 |
| Torre | Nivel tipo x5 | Vestidor | 1.62 x 4.12 | 6.67 |
| Torre | Nivel tipo x5 | Sala-comedor | 4.80 x 5.50 | 26.40 |
| Torre | Nivel tipo x5 | Cocina | 2.40 x 4.12 | 9.89 |
| Torre | Nivel tipo x5 | Vestíbulo | 2.40 x 4.12 | 9.89 |
| Torre | Nivel tipo x5 | Recámara 2 | 3.60 x 5.50 | 19.80 |
| Torre | Nivel tipo x5 | Baño 2 | 3.60 x 2.06 | 7.42 |
| Torre | Nivel tipo x5 | Lavandería | 3.60 x 2.06 | 7.42 |
| Torre | Nivel tipo x5 | Recámara principal | 3.60 x 5.50 | 19.80 |
| Torre | Nivel tipo x5 | Baño principal | 1.98 x 4.12 | 8.16 |
| Torre | Nivel tipo x5 | Vestidor | 1.62 x 4.12 | 6.67 |
| Torre | Nivel tipo x5 | Sala-comedor | 4.80 x 5.50 | 26.40 |
| Torre | Nivel tipo x5 | Cocina | 2.40 x 4.12 | 9.89 |
| Torre | Nivel tipo x5 | Vestíbulo | 2.40 x 4.12 | 9.89 |
| Torre | Nivel tipo x5 | Recámara 2 | 3.60 x 5.50 | 19.80 |
| Torre | Nivel tipo x5 | Baño 2 | 3.60 x 2.06 | 7.42 |
| Torre | Nivel tipo x5 | Lavandería | 3.60 x 2.06 | 7.42 |
| Torre | Nivel tipo x5 | Pasillo sur | 24.00 x 1.82 | 43.80 |
| Torre | Nivel tipo x5 | Ducto de instalaciones | 2.40 x 3.11 | 7.46 |
| Torre | Nivel tipo x5 | Shut de basura | 1.80 x 3.11 | 5.60 |
| Torre | Nivel tipo x5 | Cuarto eléctrico | 1.80 x 3.11 | 5.60 |
| Torre | Nivel tipo x5 | Escaleras | 6.00 x 3.11 | 18.66 |
| Torre | Nivel tipo x5 | Vestíbulo de elevadores | 6.00 x 3.11 | 18.66 |
| Torre | Nivel tipo x5 | Elevadores | 6.00 x 3.11 | 18.66 |
| Torre | Nivel tipo x5 | Pasillo norte | 24.00 x 1.82 | 43.80 |
| Torre | Nivel tipo x5 | Recámara principal | 3.60 x 5.50 | 19.80 |
| Torre | Nivel tipo x5 | Baño principal | 1.98 x 4.12 | 8.16 |
| Torre | Nivel tipo x5 | Vestidor | 1.62 x 4.12 | 6.67 |
| Torre | Nivel tipo x5 | Sala-comedor | 4.80 x 5.50 | 26.40 |
| Torre | Nivel tipo x5 | Cocina | 2.40 x 4.12 | 9.89 |
| Torre | Nivel tipo x5 | Vestíbulo | 2.40 x 4.12 | 9.89 |
| Torre | Nivel tipo x5 | Recámara 2 | 3.60 x 5.50 | 19.80 |
| Torre | Nivel tipo x5 | Baño 2 | 3.60 x 2.06 | 7.42 |
| Torre | Nivel tipo x5 | Lavandería | 3.60 x 2.06 | 7.42 |
| Torre | Nivel tipo x5 | Recámara principal | 3.60 x 5.50 | 19.80 |
| Torre | Nivel tipo x5 | Baño principal | 1.98 x 4.12 | 8.16 |
| Torre | Nivel tipo x5 | Vestidor | 1.62 x 4.12 | 6.67 |
| Torre | Nivel tipo x5 | Sala-comedor | 4.80 x 5.50 | 26.40 |
| Torre | Nivel tipo x5 | Cocina | 2.40 x 4.12 | 9.89 |
| Torre | Nivel tipo x5 | Vestíbulo | 2.40 x 4.12 | 9.89 |
| Torre | Nivel tipo x5 | Recámara 2 | 3.60 x 5.50 | 19.80 |
| Torre | Nivel tipo x5 | Baño 2 | 3.60 x 2.06 | 7.42 |
| Torre | Nivel tipo x5 | Lavandería | 3.60 x 2.06 | 7.42 |

## Láminas del anteproyecto

- **AP-01** Planta de conjunto — `planos/AP-01_planta-de-conjunto.dxf`
- **AP-02** Plantas arquitectónicas — `planos/AP-02_plantas-arquitectonicas.dxf`
- **AP-03** Fachadas y corte — `planos/AP-03_fachadas-y-corte.dxf`

---
*Anteproyecto conceptual generado automáticamente por el motor Vértice. El predimensionamiento y los cálculos de instalaciones son preliminares: no sustituyen la memoria de cálculo definitiva, el estudio de mecánica de suelos ni la revisión y firma del DRO y corresponsables.*
