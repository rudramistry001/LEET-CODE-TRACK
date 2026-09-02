from typing import List
from collections import deque


class Solution:
    def minMoves(self, classroom: List[str], energy: int) -> int:
        m, n = len(classroom), len(classroom[0])

        # Give every litter cell an index for the bitmask.
        litter_id = [[-1] * n for _ in range(m)]

        start_r = start_c = 0
        litter_count = 0

        for r in range(m):
            for c in range(n):
                if classroom[r][c] == 'S':
                    start_r, start_c = r, c

                elif classroom[r][c] == 'L':
                    litter_id[r][c] = litter_count
                    litter_count += 1

        # Nothing to collect.
        if litter_count == 0:
            return 0

        # Bit = 1 means that litter still needs to be collected.
        full_mask = (1 << litter_count) - 1

        # visited[r][c][remaining_energy][mask]
        visited = set()
        visited.add((start_r, start_c, energy, full_mask))

        queue = deque()
        queue.append((start_r, start_c, energy, full_mask, 0))

        directions = [
            (1, 0),
            (-1, 0),
            (0, 1),
            (0, -1)
        ]

        while queue:
            r, c, curr_energy, mask, moves = queue.popleft()

            # All litter collected.
            if mask == 0:
                return moves

            # Cannot make another move.
            if curr_energy == 0:
                continue

            for dr, dc in directions:
                nr = r + dr
                nc = c + dc

                # Bounds and obstacle check.
                if (
                    nr < 0 or nr >= m or
                    nc < 0 or nc >= n or
                    classroom[nr][nc] == 'X'
                ):
                    continue

                cell = classroom[nr][nc]

                # Every move costs 1 energy.
                next_energy = curr_energy - 1

                # Reset immediately restores full energy.
                if cell == 'R':
                    next_energy = energy

                next_mask = mask

                # Collect litter.
                if cell == 'L':
                    idx = litter_id[nr][nc]
                    next_mask &= ~(1 << idx)

                state = (nr, nc, next_energy, next_mask)

                if state not in visited:
                    visited.add(state)
                    queue.append(
                        (nr, nc, next_energy, next_mask, moves + 1)
                    )

        return -1