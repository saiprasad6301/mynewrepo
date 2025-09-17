// Small utilities
export const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
export const uid = (len=6) => Math.random().toString(36).slice(2,2+len);