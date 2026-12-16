var flat = function(arr, n) {
    const result = [];
    function visit(items, depth) {
        for (const item of items) {
            if (depth && Array.isArray(item)) visit(item, depth - 1);
            else result.push(item);
        }
    }
    visit(arr, n);
    return result;
};
