def calculate_total(scores):
    return sum(scores) if scores else 0

def calculate_average(scores):
    if not scores:
        return 0
    return sum(scores) / len(scores)

def find_highest(scores):
    return max(scores) if scores else None

def find_lowest(scores):
    return min(scores) if scores else None

def get_score_summary(scores):
    return {
        "total": calculate_total(scores),
        "average": calculate_average(scores),
        "highest": find_highest(scores),
        "lowest": find_lowest(scores)
    }

if __name__ == "__main__":
    data = [50, 70, 20, 8, 2]
    stats = get_score_summary(data)
    print(f"Quiz Results: {stats}")