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

(Lo que seria ejecutar el pytest desde la carpeta de "selenium_test") 

py -m pytest -v --html=reports/report.html --self-contained-html ; start reports/report.html 

(para que tanto las pruebas selenium y el visualizar los resultados sea automatico)