class SkillGapAnalyzer:
    def analyze_gap(self, student_skills, required_skills):
        matched = [s for s in required_skills if s in set(student_skills)]
        missing = [s for s in required_skills if s not in set(student_skills)]
        total = max(len(required_skills), 1)
        match_percentage = int((len(matched) / total) * 100)
        return {
            'match_percentage': match_percentage,
            'matched_skills': matched,
            'missing_skills': missing,
            'message': 'Computed skill gap using fallback analyzer.'
        }


class PlacementPredictor:
    def predict_readiness(self, cgpa, skills_count, backlogs):
        # Simple heuristic fallback.
        cgpa_score = max(min(float(cgpa), 10.0), 0.0) / 10.0  # 0..1
        skills_score = min(int(skills_count), 20) / 20.0  # 0..1
        backlogs_penalty = min(int(backlogs), 10) / 20.0  # 0..0.5
        readiness = (0.6 * cgpa_score + 0.4 * skills_score) * 100
        readiness = max(min(readiness - backlogs_penalty * 100, 100), 0)
        return float(readiness)

