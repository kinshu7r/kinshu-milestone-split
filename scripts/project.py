def run(job, base):
    """Allocate project fees with deterministic rounding."""
    total = job["total_minor"]
    milestones = job["milestones"]
    if type(total) is not int or total < 0 or not isinstance(milestones, list) or not milestones:
        raise ValueError("expected nonnegative integer total and at least one milestone")
    weights = [item["basis_points"] for item in milestones]
    if any(type(weight) is not int or weight < 0 for weight in weights) or sum(weights) != 10000:
        raise ValueError("basis points must be nonnegative integers that sum to 10000")
    names = [item["name"] for item in milestones]
    if any(not isinstance(name, str) or not name.strip() for name in names) or len(names) != len(set(names)):
        raise ValueError("milestone names must be unique and nonempty")
    portions = [divmod(total * weight, 10000) for weight in weights]
    amounts = [portion for portion, _ in portions]
    order = sorted(range(len(weights)), key=lambda index: (-portions[index][1], index))
    for index in order[:total - sum(amounts)]:
        amounts[index] += 1
    return {"total_minor": total, "milestones": [
        {"name": name, "amount_minor": amount} for name, amount in zip(names, amounts)
    ]}
