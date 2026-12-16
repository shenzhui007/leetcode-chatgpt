var expect = function(val) {
    return {
        toBe(other) {
            if (val !== other) throw Error('Not Equal');
            return true;
        },
        notToBe(other) {
            if (val === other) throw Error('Equal');
            return true;
        }
    };
};
