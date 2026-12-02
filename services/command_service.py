from datetime import datetime


def process_command(command: str) -> str:
    command = command.lower().strip()

    if command in ["olá", "oi", "olá, atlas!"]:
        return "Olá! Como posso ajudar?"

    elif command == "quem é você?":
        return "Sou ATLAS, seu assistente virtual."

    elif command == "status":
        return "Todos os sistemas estão operacionais."

    elif command in ["hora", "que horas são?", "horas"]:
        current_time = datetime.now().strftime("%H:%M")
        return f"Agora são {current_time}."

    elif command in ["data", "que dia é hoje?", "data de hoje"]:
        current_date = datetime.now().strftime("%d/%m/%Y")
        return f"Hoje é {current_date}."

    else:
        return "Ainda não reconheço esse comando."