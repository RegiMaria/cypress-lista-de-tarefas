#!/usr/bin/env python
"""Script de teste para a API - Tarefa 3.1"""
import requests
import json
import uuid

def test_create_task():
    """Testa o endpoint POST /tasks (Tarefa 3.1)"""
    print("=" * 60)
    print("TESTE: POST /tasks - Criar nova tarefa (Tarefa 3.1)")
    print("=" * 60)
    
    url = "http://localhost:5000/tasks"
    headers = {"Content-Type": "application/json"}
    data = {"title": "Minha nova tarefa"}
    
    try:
        response = requests.post(url, json=data, headers=headers)
        print(f"\n1. Status Code: {response.status_code}")
        
        # Verificar status 201
        if response.status_code == 201:
            print("   ✓ Status é 201 Created")
        else:
            print(f"   ✗ Esperado 201, recebido {response.status_code}")
            return False
        
        # Verificar resposta JSON
        task = response.json()
        print(f"\n2. Response JSON:")
        print(f"   {json.dumps(task, indent=2)}")
        
        # Verificar campos obrigatórios
        print(f"\n3. Verificar campos obrigatórios:")
        if 'id' not in task:
            print("   ✗ Campo 'id' ausente")
            return False
        print(f"   ✓ Campo 'id' presente: {task['id']}")
        
        if 'title' not in task:
            print("   ✗ Campo 'title' ausente")
            return False
        print(f"   ✓ Campo 'title' presente: {task['title']}")
        
        # Verificar que o título corresponde ao enviado
        if task['title'] != data['title']:
            print(f"   ✗ Título não corresponde. Enviado: '{data['title']}', Recebido: '{task['title']}'")
            return False
        print(f"   ✓ Título corresponde ao enviado")
        
        # Verificar formato UUID
        try:
            uuid_obj = uuid.UUID(task['id'])
            print(f"   ✓ ID é um UUID válido (versão {uuid_obj.version})")
        except ValueError:
            print(f"   ✗ ID não é um UUID válido: {task['id']}")
            return False
        
        print("\n" + "=" * 60)
        print("✓ TODOS OS TESTES PASSARAM!")
        print("=" * 60)
        return True
        
    except Exception as e:
        print(f"\n✗ ERRO: {str(e)}")
        return False

def test_multiple_tasks():
    """Testa criação de múltiplas tarefas e verifica IDs únicos"""
    print("\n\n" + "=" * 60)
    print("TESTE ADICIONAL: Criar múltiplas tarefas e verificar IDs únicos")
    print("=" * 60)
    
    url = "http://localhost:5000/tasks"
    ids = []
    
    for i in range(5):
        data = {"title": f"Tarefa teste {i+1}"}
        response = requests.post(url, json=data)
        
        if response.status_code != 201:
            print(f"✗ Falha ao criar tarefa {i+1}")
            return False
        
        task = response.json()
        ids.append(task['id'])
        print(f"  Tarefa {i+1} criada com ID: {task['id']}")
    
    # Verificar unicidade dos IDs
    if len(ids) == len(set(ids)):
        print(f"\n✓ Todos os {len(ids)} IDs são únicos")
        return True
    else:
        print(f"\n✗ IDs duplicados encontrados!")
        return False

if __name__ == "__main__":
    success1 = test_create_task()
    success2 = test_multiple_tasks()
    
    if success1 and success2:
        print("\n\n" + "=" * 60)
        print("✓✓✓ TAREFA 3.1 IMPLEMENTADA COM SUCESSO! ✓✓✓")
        print("=" * 60)
