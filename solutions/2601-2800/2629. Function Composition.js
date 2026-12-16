var compose = function(functions) {
    return x => functions.reduceRight((value, fn) => fn(value), x);
};
