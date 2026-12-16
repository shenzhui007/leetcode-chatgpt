var inorderTraversal = function*(arr) {
    const stack = [arr];
    while (stack.length) {
        const x = stack.pop();
        if (!Array.isArray(x)) yield x;
        else for (let i = x.length - 1; i >= 0; i--) stack.push(x[i]);
    }
};
