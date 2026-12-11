def tier(total: float) -> str:
    if total >= 1000:
        return "gold"
    if total >= 250:
        return "silver"
    return "standard"
