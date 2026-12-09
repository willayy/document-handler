from analyzer import Analyzer
from analysis_result import AnalysisResult
from typing import Callable
from openai import OpenAI


class OpenAiAnalyzer(Analyzer):

    def analyze(
        self,
        transcription: str,
        dyn_system_prompt: Callable[[str], str],
        find_value_dyn_prompt: Callable[[str], str],
        find_source_dyn_prompt: Callable[[str, str], str],
        categories: list[str],
    ) -> AnalysisResult:
        analasys_result = AnalysisResult({})
        client = OpenAI(base_url="http://localhost:1234/v1", api_key="lm-studio")
        for category in categories:

            value_response = client.chat.completions.create(
                model="local-model",  # Use any string, LM Studio will use the loaded model
                messages=[
                    {
                        "role": "system",
                        "content": f"{dyn_system_prompt(transcription)}",
                    },
                    {"role": "user", "content": f"{find_value_dyn_prompt(category)}"},
                ],
                temperature=0.7,
                max_tokens=150,
            )

            value = value_response.choices[0].message.content

            source_response = client.chat.completions.create(
                model="local-model",  # Use any string, LM Studio will use the loaded model
                messages=[
                    {
                        "role": "system",
                        "content": f"{dyn_system_prompt(transcription)}",
                    },
                    {
                        "role": "user",
                        "content": f"{find_source_dyn_prompt(category, value)}",
                    },
                ],
                temperature=0.7,
                max_tokens=150,
            )

            source = source_response.choices[0].message.content

            analasys_result.result[category] = (
                value,
                source,
            )

        return analasys_result
