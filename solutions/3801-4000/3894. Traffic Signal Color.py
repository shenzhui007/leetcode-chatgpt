class Solution:
    def trafficSignal(self, timer: int) -> str:
        if 30 < timer <= 90:
            return "Red"
        return {0: "Green", 30: "Orange"}.get(timer, "Invalid")
