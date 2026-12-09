from typing import Callable
from analysis_result import AnalysisResult


class Analyzer:

    def analyze(
        self,
        transcription: str,
        dyn_system_prompt: Callable[[str], str],
        find_value_dyn_prompt: Callable[[str], str],
        find_source_dyn_prompt: Callable[[str, str], str],
        categories: list[str],
    ) -> AnalysisResult:
        raise NotImplementedError("This method should be overridden by subclasses.")
