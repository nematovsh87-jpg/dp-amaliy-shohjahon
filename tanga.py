"""Berilgan summani eng kam tanga bilan yig'ish masalasi."""

from typing import List, Optional


def eng_kam_tanga(tangalar: List[int], summa: int) -> Optional[int]:
    """Summa uchun kerakli eng kam tangalar sonini DP bilan topadi.

    Yig'ib bo'lmaydigan summa uchun None qaytaradi.
    """
    if summa < 0:
        raise ValueError("Summa manfiy bo'lmasligi kerak")
    if any(tanga <= 0 for tanga in tangalar):
        raise ValueError("Tanga qiymatlari musbat bo'lishi kerak")

    # dp[i] — i summani yig'ish uchun eng kam tanga soni.
    # summa + 1 qiymati hozircha erishib bo'lmaydigan holatni bildiradi.
    dp = [summa + 1] * (summa + 1)
    dp[0] = 0

    for joriy_summa in range(1, summa + 1):
        for tanga in tangalar:
            if tanga <= joriy_summa:
                dp[joriy_summa] = min(
                    dp[joriy_summa],
                    dp[joriy_summa - tanga] + 1,
                )

    if dp[summa] == summa + 1:
        return None
    return dp[summa]


if __name__ == "__main__":
    print(f"[1, 5, 6, 9] tangalar bilan 11: {eng_kam_tanga([1, 5, 6, 9], 11)}")
    print(f"[1, 3, 4] tangalar bilan 6: {eng_kam_tanga([1, 3, 4], 6)}")
