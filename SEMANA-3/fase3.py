from pathlib import Path
import numpy as np
import pandas as pd

# ==========================================
# 1. CARGA DE DATOS
# ==========================================
ruta_datos = Path(__file__).resolve().parent.parent / "DATOS"
ruta_salida = Path(__file__).resolve().parent

df_student_info = pd.read_csv(ruta_datos / "studentInfo.csv")
df_assessments = pd.read_csv(ruta_datos / "assessments.csv")
df_student_assessment = pd.read_csv(ruta_datos / "studentAssessment.csv")
df_courses = pd.read_csv(ruta_datos / "courses.csv")

# ==========================================
# 2. ELIMINACIÓN DE DUPLICADOS EXACTOS
# ==========================================
df_student_info = df_student_info.drop_duplicates().copy()
df_assessments = df_assessments.drop_duplicates().copy()
df_student_assessment = df_student_assessment.drop_duplicates().copy()

# ==========================================
# 3. LIMPIEZA DE STUDENT_INFO
# ==========================================
df_student_info["gender"] = df_student_info["gender"].str.strip().str.upper()

df_student_info["imd_band"] = (
    df_student_info["imd_band"]
    .replace({"10-20": "10-20%", "?": np.nan})
    .fillna("Unknown")
)

df_student_info["highest_education"] = df_student_info["highest_education"].fillna("Unknown")

# Corregir intentos previos negativos (< 0 -> 0)
df_student_info.loc[df_student_info["num_of_prev_attempts"] < 0, "num_of_prev_attempts"] = 0

# Corregir outlier centinela 9999 en créditos e imputar mediana
df_student_info.loc[df_student_info["studied_credits"] >= 1000, "studied_credits"] = np.nan
df_student_info["studied_credits"] = df_student_info["studied_credits"].fillna(
    df_student_info["studied_credits"].median()
)

# ==========================================
# 4. LIMPIEZA DE ASSESSMENTS Y STUDENT_ASSESSMENT
# ==========================================
def limpiar_dias(serie):
    limpia = (
        serie.astype(str)
        .str.replace("day", "", case=False, regex=False)
        .str.strip()
        .replace({"?": np.nan, "nan": np.nan, "None": np.nan})
    )
    return pd.to_numeric(limpia, errors="coerce").astype("Int64")

df_assessments["date"] = limpiar_dias(df_assessments["date"])
df_assessments.loc[df_assessments["weight"] >= 999, "weight"] = np.nan  # Centinela 999

df_student_assessment["date_submitted"] = limpiar_dias(df_student_assessment["date_submitted"])
df_student_assessment["score"] = pd.to_numeric(
    df_student_assessment["score"].replace("?", np.nan), errors="coerce"
)

# ==========================================
# 5. FILTRAR PRIMERA EVALUACIÓN TMA (EVALUACIÓN SUMATIVA 1)
# ==========================================
tma_validas = df_assessments[
    (df_assessments["assessment_type"] == "TMA") & (df_assessments["date"].notna())
].copy()

primera_tma = (
    tma_validas.sort_values("date")
    .groupby(["code_module", "code_presentation"], as_index=False)
    .first()
)

# ==========================================
# 6. CRUCE DE TABLAS Y VARIABLES DERIVADAS
# ==========================================
df_base = pd.merge(
    df_student_info,
    primera_tma[["code_module", "code_presentation", "id_assessment", "date", "weight"]],
    on=["code_module", "code_presentation"],
    how="inner",
)

df_final = pd.merge(
    df_base,
    df_student_assessment[["id_assessment", "id_student", "date_submitted", "is_banked", "score"]],
    on=["id_assessment", "id_student"],
    how="left",
    validate="one_to_one",
)

df_final["entrego_tma1"] = df_final["date_submitted"].notna()
df_final["dias_diferencia"] = df_final["date_submitted"] - df_final["date"]

# Convertir las condiciones a booleanos puros de NumPy (fillna(False))
cond_no_entregada = df_final["date_submitted"].isna().to_numpy()
cond_a_tiempo = (df_final["dias_diferencia"] <= 0).fillna(False).to_numpy()
cond_atrasada = (df_final["dias_diferencia"] > 0).fillna(False).to_numpy()

df_final["estado_entrega_tma1"] = np.select(
    [cond_no_entregada, cond_a_tiempo, cond_atrasada],
    ["Pendiente / No entregada", "A tiempo", "Atrasada"],
    default="Desconocido",
)

# ==========================================
# 7. VERIFICACIÓN Y EXPORTACIÓN
# ==========================================
print("\n=== RESUMEN DEL DATASET LIMPIO (SEMANA 3) ===")
print(f"Total registros finales: {len(df_final)} (sin duplicados)")
print("\nDistribución de estado de entrega en Primera TMA:")
print(df_final["estado_entrega_tma1"].value_counts(dropna=False))
print("\nCruce Estado de Entrega TMA1 vs Resultado Final (% por fila):")
print((pd.crosstab(df_final["estado_entrega_tma1"], df_final["final_result"], normalize="index") * 100).round(2))

archivo_salida = ruta_salida / "dataset_limpio_semana3.csv"
df_final.to_csv(archivo_salida, index=False)
print(f"\nArchivo exportado con éxito en: {archivo_salida}")

# ==========================================
# 8. TABLAS COMPARATIVAS: ANTES VS DESPUÉS
# ==========================================

# Cargar copias crudas solo para contabilizar el estado "Antes"
raw_student_info = pd.read_csv(ruta_datos / "studentInfo.csv")
raw_assessments = pd.read_csv(ruta_datos / "assessments.csv")
raw_student_assessment = pd.read_csv(ruta_datos / "studentAssessment.csv")
raw_courses = pd.read_csv(ruta_datos / "courses.csv")

# --- TABLA 1: COMPARATIVA DE FILAS Y DUPLICADOS ---
comparativa_filas = pd.DataFrame([
    {
        "Tabla": "studentInfo",
        "Filas_Antes": len(raw_student_info),
        "Duplicados_Antes": raw_student_info.duplicated().sum(),
        "Filas_Despues": len(df_student_info),
        "Duplicados_Despues": df_student_info.duplicated().sum(),
    },
    {
        "Tabla": "assessments",
        "Filas_Antes": len(raw_assessments),
        "Duplicados_Antes": raw_assessments.duplicated().sum(),
        "Filas_Despues": len(df_assessments),
        "Duplicados_Despues": df_assessments.duplicated().sum(),
    },
    {
        "Tabla": "studentAssessment",
        "Filas_Antes": len(raw_student_assessment),
        "Duplicados_Antes": raw_student_assessment.duplicated().sum(),
        "Filas_Despues": len(df_student_assessment),
        "Duplicados_Despues": df_student_assessment.duplicated().sum(),
    },
    {
        "Tabla": "courses",
        "Filas_Antes": len(raw_courses),
        "Duplicados_Antes": raw_courses.duplicated().sum(),
        "Filas_Despues": len(df_courses),
        "Duplicados_Despues": df_courses.duplicated().sum(),
    },
])
comparativa_filas["Registros_Eliminados"] = (
    comparativa_filas["Filas_Antes"] - comparativa_filas["Filas_Despues"]
)

print("\n=== TABLA 1: ANTES VS DESPUÉS (VOLUMEN Y DUPLICADOS) ===")
print(comparativa_filas.to_markdown(index=False))

# --- TABLA 2: AUDITORÍA DE ERRORES E INCONSISTENCIAS ---
errores_detectados = pd.DataFrame([
    {
        "Tabla": "studentInfo",
        "Columna": "gender",
        "Anomalia_Detectada": "Minúsculas inconsistentes ('f', 'm')",
        "Casos_Antes": raw_student_info["gender"].isin(["f", "m"]).sum(),
        "Casos_Despues": df_student_info["gender"].isin(["f", "m"]).sum(),
        "Accion_Aplicada": "Estandarización a mayúsculas (.upper())",
    },
    {
        "Tabla": "studentInfo",
        "Columna": "imd_band",
        "Anomalia_Detectada": "Formato sin '%' ('10-20') y carácter '?'",
        "Casos_Antes": raw_student_info["imd_band"].isin(["10-20", "?"]).sum(),
        "Casos_Despues": df_student_info["imd_band"].isin(["10-20", "?"]).sum(),
        "Accion_Aplicada": "Homologación a '10-20%' e imputación 'Unknown'",
    },
    {
        "Tabla": "studentInfo",
        "Columna": "num_of_prev_attempts",
        "Anomalia_Detectada": "Valores negativos imposibles (< 0)",
        "Casos_Antes": (raw_student_info["num_of_prev_attempts"] < 0).sum(),
        "Casos_Despues": (df_student_info["num_of_prev_attempts"] < 0).sum(),
        "Accion_Aplicada": "Reemplazo de valores negativos por 0",
    },
    {
        "Tabla": "studentInfo",
        "Columna": "studied_credits",
        "Anomalia_Detectada": "Outlier centinela (>= 9999) y nulos",
        "Casos_Antes": (raw_student_info["studied_credits"] >= 1000).sum() + raw_student_info["studied_credits"].isna().sum(),
        "Casos_Despues": (df_student_info["studied_credits"] >= 1000).sum() + df_student_info["studied_credits"].isna().sum(),
        "Accion_Aplicada": "Conversión de 9999 a NaN e imputación con mediana",
    },
    {
        "Tabla": "assessments",
        "Columna": "date",
        "Anomalia_Detectada": "Prefijo texto 'day ' y carácter '?'",
        "Casos_Antes": raw_assessments["date"].astype(str).str.contains("day|\\?", regex=True).sum(),
        "Casos_Despues": 0,
        "Accion_Aplicada": "Extracción numérica entera (Int64) y '?' -> NaN",
    },
    {
        "Tabla": "assessments",
        "Columna": "weight",
        "Anomalia_Detectada": "Outlier centinela (>= 999)",
        "Casos_Antes": (raw_assessments["weight"] >= 999).sum(),
        "Casos_Despues": (df_assessments["weight"] >= 999).sum(),
        "Accion_Aplicada": "Conversión de valor centinela 999 a NaN",
    },
    {
        "Tabla": "studentAssessment",
        "Columna": "date_submitted",
        "Anomalia_Detectada": "Prefijo texto 'day ' en fechas de entrega",
        "Casos_Antes": raw_student_assessment["date_submitted"].astype(str).str.contains("day", case=False).sum(),
        "Casos_Despues": 0,
        "Accion_Aplicada": "Limpieza de prefijo y conversión a entero (Int64)",
    },
    {
        "Tabla": "studentAssessment",
        "Columna": "score",
        "Anomalia_Detectada": "Carácter '?' impidiendo tipo numérico",
        "Casos_Antes": (raw_student_assessment["score"] == "?").sum(),
        "Casos_Despues": 0,
        "Accion_Aplicada": "Conversión de '?' a NaN y casteo a float64",
    },
])

print("\n=== TABLA 2: AUDITORÍA DE ERRORES E INCONSISTENCIAS ===")
print(errores_detectados.to_markdown(index=False))