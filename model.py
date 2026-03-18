# model.py

import json
import re

from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage


class SLMModel:

    def __init__(self, model_name="qwen2.5:7b"):

        self.llm = ChatOllama(
            model=model_name,
            temperature=0.1
        )

        self.messages = []
        self.logs = []

    def reset_with_prompt(self, prompt):

        # Reset conversation but keep system prompt
        self.messages = [SystemMessage(content=prompt)]

    def update_system_prompt(self, prompt):

        if self.messages:
            self.messages[0] = SystemMessage(content=prompt)
        else:
            self.reset_with_prompt(prompt)

    def extract_json(self, text):

        try:
            return json.loads(text)
        except:
            pass

        match = re.search(r"\{.*\}", text, re.DOTALL)

        if match:
            try:
                return json.loads(match.group())
            except:
                pass

        return {"reply": text, "fields": {}}

    def stream(self, user_message):

        self.messages.append(HumanMessage(content=user_message))

        stream = self.llm.stream(self.messages)

        full_text = ""

        for chunk in stream:

            token = chunk.content
            full_text += token
            yield token

        self.logs.append(full_text)

        self.messages.append(AIMessage(content=full_text))

    def parse_last(self):

        if not self.logs:
            return {"fields": {}}

        data = self.extract_json(self.logs[-1])

        # CASE 1: correct format
        if "fields" in data:
            return data

        # CASE 2: flat format (model mistake)
        # treat entire dict as fields
        return {"fields": data}

    def get_logs(self):

        return self.logs