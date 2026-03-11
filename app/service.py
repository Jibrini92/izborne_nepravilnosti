from .get_overview import IrregularitiesSummarizer
import os
from dotenv import load_dotenv

load_dotenv()

class OverviewService:

    def __init__(self):
        api_key = os.getenv("OPENAI_API_KEY")
        self.summarizer = IrregularitiesSummarizer(api_key)

    def generate_overview(self, irregularities):
        return self.summarizer.get_overview(irregularities)