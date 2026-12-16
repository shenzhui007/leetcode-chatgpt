var checkIfInstanceOf = function(obj, classFunction) {
    return obj != null && typeof classFunction === 'function' && !!classFunction.prototype &&
        Object.prototype.isPrototypeOf.call(classFunction.prototype, Object(obj));
};
