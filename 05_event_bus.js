// Tiny event bus
const bus = new Map();
export const emit = (k, v) => (bus.get(k)||[]).forEach(cb=>cb(v));
export const onEvent = (k, cb) => (bus.set(k, (bus.get(k)||[]).concat(cb)), ()=>bus.set(k, (bus.get(k)||[]).filter(x=>x!==cb)));