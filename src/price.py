RATES = {"basic": 10, "plus": 20}


def price(plan):
    return RATES[plan]


def label(plan):
    return "Plan name: " + plan
