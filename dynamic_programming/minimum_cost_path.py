# Youtube Explanation: https://www.youtube.com/watch?v=lBRtnuxg-gU

from __future__ import annotations


def minimum_cost_path(matrix: list[list[int]]) -> int:
    """
    Find the minimum cost traced by all possible paths from top left to bottom right in
    a given matrix

    >>> minimum_cost_path([[2, 1], [3, 1], [4, 2]])
    6

    >>> minimum_cost_path([[2, 1, 4], [2, 1, 3], [3, 2, 1]])
    7
    """

    costs = matrix[0].copy()
    for j in range(1, len(costs)):
        costs[j] += costs[j - 1]

    for i in range(1, len(matrix)):
        costs[0] += matrix[i][0]
        for j in range(1, len(costs)):
            # The current column still holds the cost from the row above.
            costs[j] = matrix[i][j] + min(costs[j], costs[j - 1])

    return costs[-1]


if __name__ == "__main__":
    import doctest

    doctest.testmod()
