import streamlit as st
import pandas as pd
import plotly.express as px

# 1. Configuración inicial
st.set_page_config(page_title="Analítica de Ventas - Consultoría", layout="wide")

st.title("📊 Consultoría: Dashboard de Ventas Inteligente")
st.markdown("---")

# 2. Función de Limpieza Automática
def procesar_datos(df):
    """Limpia, estandariza y valida los datos del cliente."""
    # Convertir columnas a formato adecuado
    if 'Venta' in df.columns:
        df['Venta'] = pd.to_numeric(df['Venta'], errors='coerce')
        df = df.dropna(subset=['Venta'])
    
    if 'Fecha' in df.columns:
        df['Fecha'] = pd.to_datetime(df['Fecha'], errors='coerce')
        df = df.dropna(subset=['Fecha'])
        
    # Estandarización de textos
    if 'Categoria' in df.columns:
        df['Categoria'] = df['Categoria'].astype(str).str.strip().str.capitalize()
    
    return df

# 3. Interfaz de carga
st.sidebar.header("Carga de Datos")
uploaded_file = st.sidebar.file_uploader("Subir archivo del cliente (CSV/Excel)", type=["csv", "xlsx"])

if uploaded_file:
    # Leer archivo
    df = pd.read_csv(uploaded_file) if uploaded_file.name.endswith('.csv') else pd.read_excel(uploaded_file)
    
    # Aplicar limpieza
    df = procesar_datos(df)
    
    st.sidebar.success("Archivo procesado y limpio.")
    
    # 4. KPIs Principales
    col1, col2, col3 = st.columns(3)
    col1.metric("Venta Total", f"${df['Venta'].sum():,.0f}")
    col2.metric("Nº Transacciones", len(df))
    col3.metric("Ticket Promedio", f"${df['Venta'].mean():,.0f}")
    
    # 5. Visualizaciones
    st.markdown("---")
    c1, c2 = st.columns(2)
    
    with c1:
        st.subheader("Ventas por Categoría")
        fig_bar = px.bar(df.groupby('Categoria')['Venta'].sum().reset_index(), 
                         x='Categoria', y='Venta', color='Categoria')
        st.plotly_chart(fig_bar, use_container_width=True)
        
    with c2:
        st.subheader("Tendencia Temporal")
        fig_line = px.line(df.groupby('Fecha')['Venta'].sum().reset_index(), 
                           x='Fecha', y='Venta')
        st.plotly_chart(fig_line, use_container_width=True)
        
    # 6. Tabla detallada
    with st.expander("Ver tabla completa de datos"):
        st.dataframe(df)

else:
    st.info("👈 Por favor, carga el archivo de ventas del cliente para generar el análisis.")