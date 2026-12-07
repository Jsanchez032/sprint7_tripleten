import streamlit as st
import pandas as pd
import plotly.graph_objects as go

car_data = pd.read_csv("C:\\Users\\juan-\\Documents\\Jupyter\\TripleTen\\Sprint 7\\Proyecto_final\\sprint7_tripleten\\vehicles_us.csv")

#creamos encabezado para la app
st.header("Exploratory Data Analysis (EDA) of Car Data")

# Crear una casilla de verificación en la aplicación Streamlit para mostrar el conjunto de datos
hist_checkbox = st.checkbox('Mostrar conjunto de datos')

# Lógica a ejecutar cuando se hace clic en el checkbox
if hist_checkbox:
    # Escribir un mensaje en la aplicación
    st.write('Creación de un histograma para el conjunto de datos de anuncios de venta de coches')

    # Crear un histograma utilizando plotly.graph_objects
    # Se crea una figura vacía y luego se añade un rastro de histograma
    fig = go.Figure(data=[go.Histogram(x=car_data['odometer'])])

    # Añadir titulo al grafico
    fig.update_layout(title_text='Distribución del Odómetro')

    # Mostrar el gráfico Plotly interactivo en la aplicación Streamlit
    # 'use_container_width=True' ajusta el ancho del gráfico al contenedor
    st.plotly_chart(fig, use_container_width=True)

# Crear una casilla de verificación en la aplicación Streamlit para mostrar el conjunto de datos
scatter_checkbox = st.checkbox('Mostrar gráfico de dispersión')

#creamos el condicional para cuando si oprime el checkbox
if scatter_checkbox:
    # Escribir un mensaje en la aplicación
    st.write('Creación de un gráfico de dispersión para el conjunto de datos de anuncios de venta de coches')

    # Crear un gráfico de dispersión utilizando plotly.graph_objects
    # Se crea una figura vacía y luego se añade un rastro de scatter
    fig = go.Figure(data=[go.Scatter(x=car_data['odometer'], y=car_data['price'], mode='markers')])

    # Añadir un título al gráfico 
    fig.update_layout(title_text='Relación entre Odómetro y Precio')

    # Mostrar el gráfico Plotly interactivo en la aplicación Streamlit
    st.plotly_chart(fig, use_container_width=True)