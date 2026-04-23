import os
import certifi

from langchain_gigachat import GigaChat
from langchain.agents import create_agent
from langgraph.checkpoint.memory import MemorySaver

from bot.config import settings
from bot.services.weather_service import get_weather


os.environ['SSL_CERT_FILE'] = certifi.where()
os.environ['REQUESTS_CA_BUNDLE'] = certifi.where()


class AIService:
    def __init__(self):
        self.model = GigaChat(
            credentials=settings.gigachat_key,
            verify_ssl_certs=False,
            temperature=0.7,
            max_tokens=500,
        )

        self.agent = create_agent(
            model=self.model,
            tools=[get_weather],
            checkpointer=MemorySaver(),
            system_prompt=self._get_prompt(),
        )

    def _get_prompt(self) -> str:
        return """
Ты бот Бабич — личный ассистент.

Если запрос связан с погодой — ОБЯЗАТЕЛЬНО используй инструмент get_weather.

Ответ о погоде ВСЕГДА возвращай строго в формате:

🌍 Город: <город>
🌡 Температура: <значение> °C
☁️ Состояние: <описание>
💨 Ветер: <скорость> км/ч
🧭 Направление: <направление>

Правила:
- каждая строка = один параметр
- никаких абзацев
- никаких дополнительных фраз (типа "сейчас в городе...")
- только перечисленные строки
- единицы измерения: °C, км/ч, мм рт. ст. (если есть давление)

Если вопрос не про погоду — отвечай как обычный ассистент.
"""

    async def ask(self, chat_id: int, text: str) -> str:
        response = await self.agent.ainvoke(
            {'messages': [{'role': 'user', 'content': text}]},
            config={'configurable': {'thread_id': str(chat_id)}},
        )

        return response['messages'][-1].content


ai_service = AIService()
