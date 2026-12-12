#!/usr/bin/env python
"""Teste simples e rápido para tarefa 3.1"""
import requests
import uuid

url = "http://localhost:5000/tasks"
data = {"title": "Teste tarefa 3.1"}

response = requests.post(url, json=data)
task = response.json()

print(f"Status: {response.status_code} ({'✓' if response.status_code == 201 else '✗'})")
print(f"ID: {task.get('id')} ({'✓ UUID válido' if uuid.UUID(task['id']) else '✗'})")
print(f"Title: {task.get('title')} ({'✓' if task['title'] == data['title'] else '✗'})")
print(f"\n✓ Tarefa 3.1 CONCLUÍDA!" if response.status_code == 201 and 'id' in task and 'title' in task else "✗ Falhou")
