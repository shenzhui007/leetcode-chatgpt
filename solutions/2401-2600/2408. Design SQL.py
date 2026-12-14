from typing import List

class SQL:
    def __init__(self, names: List[str], columns: List[int]):
        self.widths = dict(zip(names, columns))
        self.rows = {name: {} for name in names}
        self.next_id = dict.fromkeys(names, 1)

    def ins(self, name: str, row: List[str]) -> bool:
        if self.widths.get(name) != len(row):
            return False
        row_id = self.next_id[name]
        self.rows[name][row_id] = tuple(row)
        self.next_id[name] += 1
        return True

    def rmv(self, name: str, rowId: int) -> None:
        if name in self.rows:
            self.rows[name].pop(rowId, None)

    def sel(self, name: str, rowId: int, columnId: int) -> str:
        row = self.rows.get(name, {}).get(rowId, ())
        return row[columnId - 1] if 1 <= columnId <= len(row) else '<null>'

    def exp(self, name: str) -> List[str]:
        return [str(row_id) + ',' + ','.join(row)
                for row_id, row in self.rows.get(name, {}).items()]
