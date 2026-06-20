import re
import json


class MedicalTextAnalyzer:
    def __init__(self):
        self.symptomes = [
            "fièvre", "toux", "douleur thoracique", "fatigue",
            "nausée", "vomissement", "essoufflement", "mal de tête",
            "douleur abdominale", "vertige"
        ]

        self.diagnostics = [
            "bronchite aiguë", "pneumonie", "asthme",
            "diabète", "hypertension", "grippe",
            "infection urinaire", "migraine"
        ]

        self.traitements = [
            "paracétamol", "ibuprofène", "amoxicilline",
            "repos", "insuline", "ventoline",
            "antibiotique", "hydratation"
        ]

        self.antecedents = [
            "asthme", "diabète", "hypertension",
            "allergie", "maladie cardiaque"
        ]

        self.examens = [
            "scanner", "IRM", "radiographie",
            "prise de sang", "ECG", "échographie"
        ]

    def clean_text(self, text):
        text = text.lower()
        text = re.sub(r"\s+", " ", text)
        text = text.strip()
        return text

    def extract_terms(self, text, term_list):
        found_terms = []

        for term in term_list:
            pattern = r"\b" + re.escape(term.lower()) + r"\b"
            if re.search(pattern, text):
                found_terms.append(term)

        return list(set(found_terms))

    def analyze(self, medical_text):
        cleaned_text = self.clean_text(medical_text)

        result = {
            "symptomes": self.extract_terms(cleaned_text, self.symptomes),
            "diagnostics": self.extract_terms(cleaned_text, self.diagnostics),
            "traitements": self.extract_terms(cleaned_text, self.traitements),
            "antecedents": self.extract_terms(cleaned_text, self.antecedents),
            "examens": self.extract_terms(cleaned_text, self.examens)
        }

        return result


if __name__ == "__main__":
    
    text = """
        Le patient consulte pour une douleur thoracique et un essoufflement.
        Il présente aussi une hypertension connue.
        Un ECG et une prise de sang sont réalisés.
        Traitement proposé : repos et ibuprofène.
        """

    analyzer = MedicalTextAnalyzer()
    result = analyzer.analyze(text)

    print(json.dumps(result, indent=4, ensure_ascii=False))