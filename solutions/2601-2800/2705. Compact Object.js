var compactObject = function(obj) {
    if (Array.isArray(obj)) return obj.filter(Boolean).map(compactObject);
    if (obj === null || typeof obj !== 'object') return obj;
    return Object.fromEntries(Object.entries(obj)
        .filter(([, v]) => v)
        .map(([k, v]) => [k, compactObject(v)]));
};
