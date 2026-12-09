class AnalysisResult:

    def __init__(self, result: dict[str, tuple[str, str]],):
        self.result = result

    def __str__(self):
        return_str = []
        for category, (value, source) in self.result.items():
            return_str.append(f"{category}: {value} (Source: {source})\n")
        return "\n".join(return_str)
