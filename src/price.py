RATES = {"basic": 10, "plus": 5}


def price(plan):
    return RATES[plan]


def label(plan):
    return "Plan name: " + plan
