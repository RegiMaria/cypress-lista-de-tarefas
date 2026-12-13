"""
Script de teste simples para validar o endpoint GET /tasks
"""
import requests
import json

BASE_URL = 'http://localhost:5000'

def test_get_tasks_empty():
    """Teste: GET /tasks deve retornar array vazio quando não há tarefas"""
    response = requests.get(f'{BASE_URL}/tasks')
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    
    assert response.status_code == 200, "Status deve ser 200"
    assert response.json() == [], "Deve retornar array vazio"
    print("✓ Teste 1 passou: lista vazia retorna array vazio\n")

def test_get_tasks_with_data():
    """Teste: GET /tasks deve retornar todas as tarefas cadastradas"""
    # Criar algumas tarefas
    task1 = requests.post(f'{BASE_URL}/tasks', json={'title': 'Tarefa 1'}).json()
    task2 = requests.post(f'{BASE_URL}/tasks', json={'title': 'Tarefa 2'}).json()
    
    print(f"Tarefa 1 criada: {task1}")
    print(f"Tarefa 2 criada: {task2}")
    
    # Listar tarefas
    response = requests.get(f'{BASE_URL}/tasks')
    tasks = response.json()
    
    print(f"Status: {response.status_code}")
    print(f"Tarefas retornadas: {tasks}")
    
    assert response.status_code == 200, "Status deve ser 200"
    assert len(tasks) == 2, "Deve retornar 2 tarefas"
    assert any(t['id'] == task1['id'] for t in tasks), "Tarefa 1 deve estar na lista"
    assert any(t['id'] == task2['id'] for t in tasks), "Tarefa 2 deve estar na lista"
    print("✓ Teste 2 passou: todas as tarefas são retornadas\n")

def test_content_type():
    """Teste: Response deve ter Content-Type application/json"""
    response = requests.get(f'{BASE_URL}/tasks')
    content_type = response.headers.get('Content-Type')
    
    print(f"Content-Type: {content_type}")
    
    assert 'application/json' in content_type, "Content-Type deve ser application/json"
    print("✓ Teste 3 passou: Content-Type correto\n")

if __name__ == '__main__':
    print("=" * 50)
    print("Testando endpoint GET /tasks")
    print("=" * 50)
    print()
    
    try:
        print("IMPORTANTE: Certifique-se de que o servidor Flask está rodando\n")
        
        test_get_tasks_empty()
        test_get_tasks_with_data()
        test_content_type()
        
        print("=" * 50)
        print("✓ TODOS OS TESTES PASSARAM!")
        print("=" * 50)
    except AssertionError as e:
        print(f"\n✗ TESTE FALHOU: {e}")
    except requests.exceptions.ConnectionError:
        print("\n✗ ERRO: Não foi possível conectar ao servidor.")
        print("Certifique-se de que o Flask está rodando em http://localhost:5000")
    except Exception as e:
        print(f"\n✗ ERRO INESPERADO: {e}")
