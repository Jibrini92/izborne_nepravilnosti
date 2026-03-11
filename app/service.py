from .get_overview import IrregularitiesSummarizer
import os


class OverviewService:

    def __init__(self):
        api_key = os.getenv("OPENAI_API_KEY")

        if not api_key:
            raise ValueError("OPENAI_API_KEY environment variable not set")

        self.summarizer = IrregularitiesSummarizer(api_key)

    def generate_overview(self, irregularities):
        return self.summarizer.get_overview(irregularities) 