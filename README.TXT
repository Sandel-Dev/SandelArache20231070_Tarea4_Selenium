# Tarea 4 – Pruebas automatizadas con Selenium

1. Descripción del sistema

Sistema web sencillo para gestión de tareas con:
 Pantalla de Login (`login.html`)
 Pantalla de tareas (`tasks.html`)
 CRUD de tareas (crear, editar, eliminar)
 Persistencia simulada con `localStorage`

 Y automatizacion de pruebas con Selenium 

2. Requisitos para ejecutar las pruebas

Tener instalado Python 3

Y ejecutar en la terminal los comandos:

cd selenium_test

(Lo que te mueve a la carpeta donde están todas las pruebas de Selenium,
 junto con su configuración y asi pytest puede encontrarlas correctamente 
 y ejecutar el proyecto sin warnings) 

py -m pytest -v --html=reports/report.html --self-contained-html ; start reports/report.html 

(para que se hagan las pruebas de selenium y automaticamente te abra el html con los resultados de las pruebass)