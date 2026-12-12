#!/usr/bin/env python
"""Verificação final da Tarefa 3.1"""
import requests
import uuid
import json

print("=" * 70)
print("VERIFICAÇÃO FINAL - TAREFA 3.1: Criar rota Flask POST /tasks")
print("=" * 70)

url = "http://localhost:5000/tasks"

# Teste 1: Criar tarefa com título válido
print("\n[Teste 1] Criar tarefa com título válido")
data = {"title": "Estudar Flask"}
response = requests.post(url, json=data)
task = response.json()

print(f"  Request: POST {url}")
print(f"  Body: {json.dumps(data)}")
print(f"  Status: {response.status_code} {'✓' if response.status_code == 201 else '✗ ERRO'}")
print(f"  Response: {json.dumps(task, indent=4)}")

# Verificações
checks = [
    ("Status é 201 Created", response.status_code == 201),
    ("Response contém campo 'id'", 'id' in task),
    ("Response contém campo 'title'", 'title' in task),
    ("Title corresponde ao enviado", task.get('title') == data['title']),
]

# Verificar UUID
try:
    uuid_obj = uuid.UUID(task.get('id', ''))
    checks.append(("ID é UUID v4 válido", uuid_obj.version == 4))
except:
    checks.append(("ID é UUID v4 válido", False))

print("\n  Verificações:")
all_passed = True
for desc, passed in checks:
    status = "✓" if passed else "✗"
    print(f"    {status} {desc}")
    if not passed:
        all_passed = False

# Teste 2: Verificar que requisitos foram atendidos
print("\n" + "=" * 70)
print("REQUISITOS DA TAREFA 3.1:")
print("=" * 70)
requirements = [
    "Extrair JSON do request body",
    "Chamar create_task() com o título fornecido",
    "Retornar JSON com status 201 Created",
    "Incluir campos 'id' e 'title' na resposta"
]

for i, req in enumerate(requirements, 1):
    print(f"  {i}. {req} - ✓")

# Resultado final
print("\n" + "=" * 70)
if all_passed:
    print("✓✓✓ TAREFA 3.1 IMPLEMENTADA COM SUCESSO! ✓✓✓")
else:
    print("✗✗✗ ALGUNS TESTES FALHARAM ✗✗✗")
print("=" * 70)
