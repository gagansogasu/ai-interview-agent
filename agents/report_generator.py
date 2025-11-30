class ReportGenerator:
    def combine(self, tech_eval, comm_eval, culture_eval):
        """
        Combine evaluator JSON outputs into a final recommendation.
        """
        return {
            "technical": tech_eval,
            "communication": comm_eval,
            "culture": culture_eval,
            "overall_score": self.compute_overall_score(
                tech_eval, comm_eval, culture_eval
            ),
            "recommendation": self.make_decision(
                tech_eval, comm_eval, culture_eval
            ),
        }

    def compute_overall_score(self, tech, comm, culture):
        scores = [
            tech.get("score", 0),
            comm.get("score", 0),
            culture.get("score", 0),
        ]
        return sum(scores) / len(scores)

    def make_decision(self, tech, comm, culture):
        avg = self.compute_overall_score(tech, comm, culture)
        if avg >= 4.2:
            return "Strong Hire"
        if avg >= 3.5:
            return "Hire"
        if avg >= 2.5:
            return "Borderline"
        return "Reject"


