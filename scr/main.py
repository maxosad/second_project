from dotenv import load_dotenv
import os
# Загрузка переменных из .env
load_dotenv()

# Теперь переменные доступны через os.environ
author = os.getenv('AUTHOR')

def print_author():
# Допишите здесь ваш код
	print(f"Автор проекта: {author}")

if __name__ == "__main__":
	print_author()