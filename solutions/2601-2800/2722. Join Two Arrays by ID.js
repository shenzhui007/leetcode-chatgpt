var join = function(arr1, arr2) {
    const items = new Map();
    for (const obj of [...arr1, ...arr2]) {
        items.set(obj.id, { ...items.get(obj.id), ...obj });
    }
    return [...items.values()].sort((a, b) => a.id - b.id);
};
