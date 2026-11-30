
from typing import List, Tuple
from data_models import Parcel


def _is_more_urgent(a: Parcel, b: Parcel) -> bool:
    if a.deadline != b.deadline:
        return a.deadline < b.deadline
    return a.priority >= b.priority


def merge_sort_parcels(parcels: List[Parcel]) -> List[Parcel]:
    if len(parcels) <= 1:
        return parcels

    mid = len(parcels) // 2
    left_half = merge_sort_parcels(parcels[:mid])
    right_half = merge_sort_parcels(parcels[mid:])

    return _merge(left_half, right_half)


def _merge(left: List[Parcel], right: List[Parcel]) -> List[Parcel]:
    sorted_list: List[Parcel] = []
    i = j = 0

    while i < len(left) and j < len(right):
        if _is_more_urgent(left[i], right[j]):
            sorted_list.append(left[i])
            i += 1
        else:
            sorted_list.append(right[j])
            j += 1

    sorted_list.extend(left[i:])
    sorted_list.extend(right[j:])
    return sorted_list


def knapsack_packing(
    parcels: List[Parcel], max_capacity: int
) -> Tuple[List[Parcel], int, int, List[List[int]]]:
    n = len(parcels)
    # dp[i][w] = max priority using first i parcels with weight limit w
    dp = [[0 for _ in range(max_capacity + 1)] for _ in range(n + 1)]

    # Build DP table bottom-up
    for i in range(1, n + 1):
        parcel = parcels[i - 1]
        for w in range(max_capacity + 1):
            if parcel.weight <= w:
                include_val = parcel.priority + dp[i - 1][w - parcel.weight]
                exclude_val = dp[i - 1][w]
                dp[i][w] = max(include_val, exclude_val)
            else:
                dp[i][w] = dp[i - 1][w]

    
    selected_parcels: List[Parcel] = []
    w = max_capacity
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            chosen = parcels[i - 1]
            selected_parcels.append(chosen)
            w -= chosen.weight

    selected_parcels.reverse()
    total_weight = sum(p.weight for p in selected_parcels)
    max_priority = dp[n][max_capacity]

    return selected_parcels, max_priority, total_weight, dp


def print_dp_table(dp: List[List[int]], parcels: List[Parcel]) -> None:
    max_w = len(dp[0]) - 1
    header = "Item \\ Cap | " + " ".join(f"{w:>3}" for w in range(max_w + 1))
    print("\n0/1 Knapsack DP Table (Values = Max Priority):")
    print("-" * len(header))
    print(header)
    print("-" * len(header))

    for i in range(len(dp)):
        label = "None (0)  " if i == 0 else f"{parcels[i - 1].parcel_id:<10}"
        row_vals = " ".join(f"{val:>3}" for val in dp[i])
        print(f"{label} | {row_vals}")
    print("-" * len(header))