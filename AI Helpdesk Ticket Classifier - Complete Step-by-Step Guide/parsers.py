class ResumeParser:
    def parse_resume(self, file_path):
        # Fallback parser: returns empty skills and a neutral ATS score.
        # This keeps the Flask app runnable without ML dependencies.
        return {
            'skills': [],
            'ats_score': 50
        }

