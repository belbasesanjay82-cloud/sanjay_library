def compound_interest(principal, rate, time, times_compounded=1):
    """Return compound interest for principal, annual rate (%), time (years), and compounding frequency."""
    amount = principal * (1 + (rate / 100) / times_compounded) ** (times_compounded * time)
    return amount - principal


def final_balance(principal, rate, time, times_compounded=1):
    """Return the total balance after adding compound interest to the principal."""
    return principal + compound_interest(principal, rate, time, times_compounded)