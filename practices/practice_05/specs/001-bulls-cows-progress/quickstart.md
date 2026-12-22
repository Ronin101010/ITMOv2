# Quickstart: Validate Progress Scoring




   - Input: (bulls=0, cows=0, N=4) → Expected score: 0
   - Input: (bulls=4, cows=0, N=4) → Expected score: 100

   - Compare (bulls=1, cows=0, N=4) vs (bulls=0, cows=1, N=4) → First must be greater.
   - With bulls fixed at 1, increase cows from 0 to 1 → Score must not decrease.

   - (bulls=2, cows=0, N=4) and (bulls=3, cows=0, N=6) both represent “halfway or better”. Ensure scale is not inflated solely by larger N.

   - Input: (bulls=3, cows=2, N=4) → Validation error.
   - Input: (bulls=-1, cows=1, N=4) → Validation error.

