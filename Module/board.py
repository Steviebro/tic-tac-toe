
class Board:
    def __init__(self):
        self.state = [["1","2","3"],["4","5","6"],["7","8","9"]]
    
    def place(self, symbol: str, row: int, col: int):
        self.state[row][col] = symbol
        
        print("Data type is:", type(self.state[row][col]))
    
    def __str__(self):
        """
        1. Make new list called rows using: rows = []
        2. Perform action on each element in self.state with ["action" for row in self.state]
        3. Action is using join to insert "to_insert".join(between_these_listed_items)
        4. Now we have rows == [list of 3 strings]
        5. Use join to separate the 3 strings by a line
        """
        rows = [" | ".join(row) for row in self.state]
        return "\n---------\n".join(rows)
        
        








        
"""
BACKUP CODE - GRAVEYARD ----------------------------

Previous __str__ function:
    result = ""
    for index_r, row in enumerate(self.state):
        for index_c, col in enumerate(row):
            result += col
            if (index_c < len(row) - 1):
                result += " | "
        if (index_r < len(self.state) - 1):
            result += "\n" + "---------" + "\n"
            
    return result



"""
    