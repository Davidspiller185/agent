from report import Report
class MissionControl:
    @staticmethod
    def analyze_report(r: Report):
        if r.urgency_level>=4:
            print("immediate response required")
        elif r.urgency_level==3:
            print("high priority. monitor closely")
        else:
            print("routine analysis")

