# Gestión de Afiliados - Caja Compensándote

## Descripción del Proyecto
El presente proyecto consiste en el desarrollo de una aplicación para gestionar el registro y la administración de afiliados a la caja de compensación "Compensándote". Este aplicativo ha sido elaborado como parte de la **Fase 3 - Componente práctico - Prácticas Simuladas** del curso 301305_80 de Estructura de Datos.

El programa implementa estructuras de datos lineales (Pila, Cola y Lista) para organizar la información en memoria, permitiendo realizar operaciones de inserción, eliminación y generación de reportes específicos según el comportamiento de cada estructura.

## Información Académica
*   **Curso**: 301305_80 - Estructura de Datos
*   **Fase**: Fase 3 - Componente práctico - Prácticas Simuladas
*   **Tutor**: Fidias Rafael Barros Montes
*   **Estudiante**: Cristian Andrés Castro Rojas

## Objetivo
Desarrollar una solución de software en Python con interfaz gráfica (GUI) que permita la gestión de datos de afiliados, aplicando conceptos avanzados de **Estructuras de Datos Lineales** (Pilas, Colas y Listas) y Programación Orientada a Objetos (POO).

## Funcionalidades
*   **Validación de seguridad**: Control de acceso mediante contraseña enmascarada ("Caja").
*   **Gestión de Estructuras**:
    *   **Pila (LIFO)**: Eliminación del último registro ingresado (desapilar).
    *   **Cola (FIFO)**: Eliminación del primer registro ingresado (desencolar).
    *   **Lista**: Eliminación por número de identificación específico.
*   **Formulario de Registro Avanzado**:
    *   Captura de Tipo y Nro. de Identificación, Nombre, Ingresos y Servicios.
    *   **Cálculo Automático**: Pre-cálculo en tiempo real de la Tarifa de Afiliación basado en reglas de negocio.
    *   **Selector de Fecha**: Incorporación de un calendario interactivo (`DateEntry`).
*   **Reportes Dinámicos**:
    *   Pila: Sumatoria total de tarifas de afiliación.
    *   Cola: Conteo total de afiliados registrados.
    *   Lista: Promedio de los ingresos de los afiliados.
*   **Interfaz Responsiva**: Visualización de datos en un componente `Treeview` con pre-carga de datos al seleccionar registros.

## Requisitos del Sistema
*   Python 3.10 o superior.
*   Librería externa **`tkcalendar`** (para el selector de fechas).
*   Librería externa **`babel`** (localización de fechas).

## Instalación y Ejecución
1.  Descargar o clonar el repositorio.
2.  Instalar las dependencias necesarias:
    ```bash
    pip install -r requirements.txt
    ```
3.  Ejecutar el archivo principal:
    ```bash
    python main.py
    ```

## Derechos de Autor
El contenido de este repositorio es de uso estrictamente académico.

Se prohíbe:
*   Copiar total o parcialmente el contenido.
*   Distribuir o modificar el material.
*   Presentarlo como trabajo propio sin autorización del autor.

Cualquier uso indebido de este material puede constituir una falta a la ética académica.
