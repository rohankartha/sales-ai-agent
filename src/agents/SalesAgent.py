from sqlalchemy import select
from data.db_seed import SessionLocal
from models.db_models import CompanyDB, PersonDB
from models.mappers import companydb_to_company, persondb_to_person
from models.models import Company, Person, Product

import google.generativeai as genai
import os
import json
from textwrap import dedent

from elevenlabs import ElevenLabs, play
import speech_recognition as sr

from MemoryService import MemoryService


class SalesAgent:


    # -----------------
    # Constructor
    # -----------------
    def __init__(self, memory_service: MemoryService):

        # Retrieve API keys from environment variables
        gemini_api_key = os.getenv("GEMINI_API_KEY")
        elevenlabs_api_key = os.getenv("ELEVENLABS_API_KEY")

        if not gemini_api_key:
            raise ValueError("Missing gemini api key")
        if not elevenlabs_api_key:
            raise ValueError("Missing eleven labs api key")

        # Connect to LLM
        genai.configure(api_key=gemini_api_key)
        self.llm = genai.GenerativeModel("gemini-1.5-flash")

        # Connect to voice clinet
        self.voice_client = ElevenLabs(api_key=elevenlabs_api_key)
        self.voice_id = "JBFqnCBsd6RMkjVDRZzb"

        # Variable to store current transcript
        self.transcript = []

        # Variable to store context
        self.context = None

        # Variable to store query constraints
        self.constraints = """Constraints:
                                - Max 2 sentences
                                - Conversational tone
                                - Only reference the product if relevant
                                - Do not invent missing facts"""
        
        # Memory-layer objest
        self.memory_service = memory_service


    # ----------
    # Transcript
    # ----------
    def update_transcript(self, speaker: str, text: str) -> None:
        self.transcript.append({
            "speaker": speaker,
            "text": text.strip(),
        })
        return
    
    def reset_transcript(self):
        self.transcript = []

    def _transcript_as_text(self) -> str:
        if not self.transcript:
            return "No transcript yet."

        return "\n".join(f'{line["speaker"]}: {line["text"]}' for line in self.transcript)


    # ----------
    # Pre-Call
    # ----------

    def learn_product(self, product: Product) -> None:
        self.product = product
        return

    def _prepare_precall(self, company_name: str, person_name: str) -> tuple[Person | None, Company | None]:

        person = None
        company = None

        company_names = self.memory_service.get_all_company_names()
        if company_name in company_names:
            company = self.memory_service.get_company(company_name=company_name)
            people_in_company = self.memory_service.get_all_people_in_company(company_name=company_name)

            if person_name in people_in_company:
                person = self.memory_service.get_person_in_company(person_name=person_name, 
                                                                   company_name=company_name)

        return person, company

    def _build_context(self, company_name: str, person_name: str) -> dict:
        
        person, company = self._prepare_precall(company_name, person_name)
        context = {
            "company_name": company_name,
            "person_name": person_name,
            "company": company.model_dump() if company else None,
            "person": person.model_dump() if person else None,
            "product": self.product.model_dump() if self.product else None,
        }
        self.context = json.dumps(context)

        return

    def _retrieve_learned_rules(self) -> str:
        if not self.learned_rules:
            return "No learned rules yet."

        return "\n".join(f"- {rule}" for rule in self.learned_rules)
    

    # ---------------
    # Prompt Building
    # ---------------

    def _build_opening_prompt(self, company_name: str, person_name: str,) -> str:
        context = self.context

        return dedent(f"""
        You are an AI sales agent making a live outbound call.

        Context:
        - Company: {context["company_name"]}
        - Person: {context["person_name"]}
        - Company data: {context["company"]}
        - Person data: {context["person"]}
        - Product data: {context["product"]}

        Previously learned rules:
        {self._learned_rules_as_text()}

        Task:
        Generate a short, natural opening line for a live sales call.

        Constraints:
        - Max 2 sentences
        - Conversational tone
        - Only reference the product if relevant
        - Do not invent missing facts
        """).strip()

    def _build_reply_prompt(self, user_text: str, company_name: str, person_name: str) -> str:
        context = self.context

        return dedent(f"""
        You are an AI sales agent in a live sales conversation.

        Context:
        - Company: {context["company_name"]}
        - Person: {context["person_name"]}
        - Company data: {context["company"]}
        - Person data: {context["person"]}
        - Product data: {context["product"]}

        Previously learned rules:
        {self._learned_rules_as_text()}

        Transcript so far:
        {self._transcript_as_text()}

        Customer's latest message:
        {user_text}

        Task:
        Write the next response from the sales agent.

        Constraints:
        {self.constraints}
        """).strip()
    

    # ---------------
    # LLM Querying
    # ---------------

    def generate_opening(self, company_name: str, person_name: str) -> str:
        prompt = self._build_opening_prompt(company_name, person_name)
        response = self.llm.generate_content(prompt)
        text = response.text.strip()

        self.add_transcript_line("agent", text)
        return text

    def respond(self, user_text: str, company_name: str, person_name: str) -> str:

        self.add_transcript_line("customer", user_text)

        prompt = self._build_reply_prompt(user_text, company_name, person_name)
        response = self.llm.generate_content(prompt)
        text = response.text.strip()

        self.add_transcript_line("agent", text)
        return text


    # ----------------------
    # Post-Call
    # ----------------------

    def analyze_call(self) -> dict:
        transcript_text = self._transcript_as_text()

        prompt = dedent(f"""
        Analyze the following sales call transcript.

        Transcript:
        {transcript_text}

        Return valid JSON with this exact schema:
        {{
          "summary": "brief summary",
          "customer_interest_level": "low|medium|high",
          "objections": ["objection 1", "objection 2"],
          "what_worked": ["item 1", "item 2"],
          "what_failed": ["item 1", "item 2"],
          "improvement_rules": ["rule 1", "rule 2"],
          "suggested_next_opening_strategy": "one short paragraph"
        }}

        Requirements:
        - Be concrete, not generic
        - Improvement rules should be reusable in future calls
        - Return JSON only
        """).strip()

        response = self.llm.generate_content(prompt)
        raw_text = response.text.strip()

        try:
            analysis = json.loads(raw_text)
        except json.JSONDecodeError:
            analysis = {
                "summary": raw_text,
                "customer_interest_level": "unknown",
                "objections": [],
                "what_worked": [],
                "what_failed": [],
                "improvement_rules": [],
                "suggested_next_opening_strategy": "",
            }

        return analysis

    def improve_from_call(self) -> dict:
        analysis = self.analyze_call()

        new_rules = analysis.get("improvement_rules", [])
        for rule in new_rules:
            if rule not in self.learned_rules:
                self.learned_rules.append(rule)

        return analysis


    # ----------------------
    # Speaking and Listening
    # ----------------------

    def speak(self, text: str) -> None:
        audio = self.voice_client.text_to_speech.convert(
            voice_id=self.voice_id,
            model_id="eleven_multilingual_v2",
            text=text,
        )
        play(audio)

    def listen(self) -> str:
        recognizer = sr.Recognizer()

        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(source)

        try:
            return recognizer.recognize_google(audio)
        except sr.UnknownValueError:
            return ""
        except sr.RequestError:
            return ""