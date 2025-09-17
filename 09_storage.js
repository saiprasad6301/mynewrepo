// LocalStorage small wrapper
export const save = (k,v) => localStorage.setItem(k, JSON.stringify(v));
export const load = (k) => { try{ return JSON.parse(localStorage.getItem(k)); }catch(e){ return null; } };