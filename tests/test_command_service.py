from datetime import datetime
from services.command_service import process_command


def test_greeting():
    assert process_command("olá") == "Olá! Como posso ajudar?"


def test_identity():
    assert process_command("quem é você?") == "Sou ATLAS, seu assistente virtual."


def test_status():
    assert process_command("status") == "Todos os sistemas estão operacionais."


def test_unknown_command():
    assert process_command("comando inexistente") == "Ainda não reconheço esse comando."


def test_normalization():
    assert process_command("  OLÁ  ") == "Olá! Como posso ajudar?"

def test_current_time():
    expected_time = datetime.now().strftime("%H:%M")
    assert process_command("hora") == f"Agora são {expected_time}."


def test_current_date():
    expected_date = datetime.now().strftime("%d/%m/%Y")
    assert process_command("data") == f"Hoje é {expected_date}."