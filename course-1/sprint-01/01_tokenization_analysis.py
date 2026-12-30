import tiktoken

# Загружаем токенизатор (используется в GPT-4 / GPT-3.5)
encoding = tiktoken.get_encoding("cl100k_base")

# Возьмем типичный React/TS код
code_snippet = """
const handleInputChange = (e: React.ChangeEvent<HTMLInputElement>) => {
  setFormData(prev => ({ ...prev, [e.target.name]: e.target.value }));
};
"""

# Превращаем код в токены (числа)
tokens = encoding.encode(code_snippet)

# Превращаем числа обратно в текст
decoded_tokens = [encoding.decode([token]) for token in tokens]

print(f"Всего токенов: {len(tokens)}\n")
print("Как модель видит ваш код (разбивка на токены):")
for i, token in enumerate(decoded_tokens):
    # Заменяем пробелы на видимые символы
    print(f"{i:03d}: '{token.replace(' ', '·')}'")