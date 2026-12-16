function memoize(fn) {
    const root = new Map();
    const result = Symbol();
    return function(...args) {
        let node = root;
        for (const arg of args) {
            if (!node.has(arg)) node.set(arg, new Map());
            node = node.get(arg);
        }
        if (!node.has(result)) node.set(result, fn(...args));
        return node.get(result);
    };
}
