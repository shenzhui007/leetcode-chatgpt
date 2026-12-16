class Calculator {
    constructor(value) { this.value = value; }
    add(x) { this.value += x; return this; }
    subtract(x) { this.value -= x; return this; }
    multiply(x) { this.value *= x; return this; }
    divide(x) {
        if (x === 0) throw Error('Division by zero is not allowed');
        this.value /= x;
        return this;
    }
    power(x) { this.value **= x; return this; }
    getResult() { return this.value; }
}
