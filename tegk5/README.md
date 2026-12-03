# Código: transporte relacional y holonomía efectiva en una red tetraédrica K₅

Código que genera las tablas y comprobaciones del manuscrito *"Transporte relacional y holonomía efectiva en una red tetraédrica K₅"* (versión revisada, diciembre de 2026). Autor del manuscrito: Miguel Ángel Franco León.

## Requisitos y uso

Python 3 con `numpy` y `scipy` (`pip install -r requirements.txt`).

```
python scripts/01_tabla1_barrido_original.py     # un script
./run_all.sh                                     # todos (salidas en resultados/)
TEG_QUICK=1 ./run_all.sh                         # prueba de humo: reduce los conteos; las cifras NO coinciden
```

Con 8 procesos en paralelo, los scripts 01–05, 07–12 tardaron unos 2–3 minutos cada uno; el 04 y el 06 son los más lentos (varios minutos). Las salidas de referencia (corrida completa) están en `resultados_referencia/`. Todas las semillas son deterministas, así que una corrida completa debe coincidir con esas salidas hasta el último decimal (misma versión de NumPy; con otra versión pueden aparecer diferencias en la última cifra).

## Correspondencia con el documento

| Script | Contenido en el documento | Semilla |
|---|---|---|
| `01_tabla1_barrido_original.py` | Tabla 1 (barrido, residuo, cond(A)) | 20261202 + 100·i_p + r |
| `02_nulos_Q_alpha.py` | 8.1 y 8.2 (nulos de Q y de ᾱ) | default_rng(1) |
| `03_tablas2_3_gauge_T_desacoplamiento.py` | Tablas 2 y 3, sección 8.4 | default_rng(5) |
| `04_tabla4_holonomia_invariante.py` | Tabla 4 (Δ = ᾱ_inv − nulo, tres modelos) | 20261202 + 100·i_p + r |
| `05_tablas5_6_condicionamiento_equilibrio.py` | Tablas 5 y 6 | 100 + t (Tabla 5), 300 + t (Tabla 6) |
| `06_tabla7_barrido_Jc_T.py ferro` | Tabla 7 y texto de 11.7 (p₋ = 0.8, 0.9) | 777 + 1000·int(10p) + r |
| `07_tabla8_nulo_forma_por_nodo.py` | Tabla 8 e invariancia por marcos locales | 9000 + t; default_rng(99) |
| `08_seccion11_8_angulo_solido_barrido.py` | 11.8: Ω̄ frente a nulos (sin acoplar y ferro) | 5000 + t + 7·int(100p) |
| `09_seccion11_8_clases_K4.py` | 11.8: Ω por clase, mezcla de clases, Ω a igual satisfacción | default_rng(11), default_rng(5) |
| `10_tabla9_acoplamiento_por_clase.py` | Tabla 9 y comparación en la clase 2 | 900 + t; 2000 + t |
| `11_seccion11_9_calibracion_geometrica.py` | 11.9 y Tabla 10 (conexión geométrica, SVD de normales) | default_rng(3), (8), (21), (77) |
| `12_seccion11_10_cierre_minkowski.py` | 11.10 y Tabla 11 | 6000 + t; default_rng(9) |

Los módulos están en `tegk5/`: `teg_k5.py` (modelo, SVD, holonomía ingenua, Q), `inv.py` (transporte invariante de gauge), `coup.py` (acoplamiento por origen), `chi.py` y `cluster.py` (ángulo sólido), `k4.py` (clúster K₄ aislado y probabilidades de clase), `closure.py` (déficit ε̂ y α por triángulo), `geo.py` (frontera exacta de un 4-símplex, déficit de Regge y conexión geométrica).

## Convenciones y advertencias

- `r[i, k]` es el vector relacional con origen i y destino k. La diagonal `r[i, i]` existe en el array pero no interviene en la dinámica ni en los observables (cualquier suma sobre el eje k debe excluirla).
- Dinámica con Γ = 1, J = 0.5, Δt = 0.004, 800 pasos (salvo donde se indica). Todos los errores son errores estándar (desviación muestral / √n).
- Los nulos barajados dependen del orden en que se consume el generador aleatorio. Por eso, en el script 12, la fila κ = 0 se calcula al final con un generador propio; en el script 11, la fila σ = 0 se ejecuta aunque no se imprima.
- La identidad «ángulo de la holonomía geométrica = déficit de Regge plegado» está verificada numéricamente (error 3.6·10⁻¹⁰), no demostrada. El argumento de rigidez regular de 11.10 no está comprobado numéricamente.
- La calibración geométrica es sobre la frontera de un solo 4-símplex; no hay límite continuo.
