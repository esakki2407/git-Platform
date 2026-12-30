def recharge(amount):
    if amount > 0:
        print(f"Recharge successful! Amount: {amount}")
        return True
    else:
        print("Invalid recharge amount!")
        return False
if __name__ == "__main__":
    recharge(100)
