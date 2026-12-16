var promiseAll = function(functions) {
    return new Promise((resolve, reject) => {
        const values = [];
        let left = functions.length;
        if (!left) resolve(values);
        functions.forEach((fn, i) => {
            fn().then(value => {
                values[i] = value;
                if (--left === 0) resolve(values);
            }, reject);
        });
    });
};
