"""Fibonacci sonlarini dinamik dasturlash yordamida hisoblash."""


def fibonacci(n: int) -> int:
    """F(n) ni pastdan yuqoriga (bottom-up) usulda hisoblaydi."""
    if n < 0:
        raise ValueError("n manfiy bo'lmasligi kerak")

    # dp[i] — Fibonacci ketma-ketligining i-indeksdagi hadi.
    dp = [0] * (n + 1)
    if n >= 1:
        dp[1] = 1

    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]

    return dp[n]


if __name__ == "__main__":
    print(f"F(10) = {fibonacci(10)}")
    print(f"F(40) = {fibonacci(40)}")
