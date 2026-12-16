Array.prototype.snail = function(rowsCount, colsCount) {
    if (this.length !== rowsCount * colsCount) return [];
    return Array.from({length: rowsCount}, (_, r) =>
        Array.from({length: colsCount}, (_, c) =>
            this[c * rowsCount + (c % 2 ? rowsCount - 1 - r : r)]));
};
