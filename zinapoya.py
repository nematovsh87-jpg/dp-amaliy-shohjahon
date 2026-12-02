"""Zinadan bir yoki ikki qadam bilan chiqish usullarini hisoblash."""


def chiqish_usullari(n: int) -> int:
    """n pog'onali zinadan chiqish usullari sonini DP bilan topadi."""
    if n < 0:
        raise ValueError("Zina pog'onalari soni manfiy bo'lmasligi kerak")

    # dp[i] — i-pog'onaga chiqish usullari soni.
    # Oxirgi qadam 1 yoki 2 pog'ona bo'lishi mumkin.
    dp = [0] * (n + 1)
    dp[0] = 1

    for i in range(1, n + 1):
        dp[i] = dp[i - 1]
        if i >= 2:
            dp[i] += dp[i - 2]

    return dp[n]


if __name__ == "__main__":
    print(f"10 zina uchun chiqish usullari: {chiqish_usullari(10)}")
