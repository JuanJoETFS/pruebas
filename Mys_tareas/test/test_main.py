# tests/test_main.py

import pytest
from src.gestor_tareas import GestorTareas

def test_agregar_tarea():
    g = GestorTareas()
    tarea = g.agregar_tarea("Estudiar Python")
    assert tarea in g.tareas

def test_completar_tarea():
    g = GestorTareas()
    g.agregar_tarea("Hacer la compra")
    assert g.completar_tarea(0) is True
    assert g.tareas[0]["completada"] is True

def test_eliminar_tarea():
    g = GestorTareas()
    g.agregar_tarea("Dormir")
    eliminada = g.eliminar_tarea(0)
    assert eliminada["descripcion"] == "Dormir"
    assert len(g.tareas) == 0
