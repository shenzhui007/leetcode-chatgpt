class TimeLimitedCache {
    constructor() {
        this.cache = new Map();
    }
    set(key, value, duration) {
        const old = this.cache.get(key);
        if (old) clearTimeout(old.timer);
        const timer = setTimeout(() => this.cache.delete(key), duration);
        this.cache.set(key, { value, timer });
        return !!old;
    }
    get(key) {
        return this.cache.get(key)?.value ?? -1;
    }
    count() {
        return this.cache.size;
    }
}
