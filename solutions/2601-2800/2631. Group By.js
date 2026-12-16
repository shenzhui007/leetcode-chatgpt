Array.prototype.groupBy = function(fn) {
    const groups = Object.create(null);
    for (const value of this) (groups[fn(value)] ??= []).push(value);
    return groups;
};
