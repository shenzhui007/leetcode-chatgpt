var cancellable = function(generator) {
    let cancel;
    const signal = new Promise((_, reject) => {
        cancel = () => reject('Cancelled');
    });
    const promise = (async () => {
        let step = generator.next();
        let cancelled = false;
        while (!step.done) {
            let value;
            try {
                value = await (cancelled ? step.value : Promise.race([step.value, signal]));
            } catch (error) {
                if (error === 'Cancelled') cancelled = true;
                step = generator.throw(error);
                continue;
            }
            step = generator.next(value);
        }
        return step.value;
    })();
    return [cancel, promise];
};
