// DOM helper - simple selector and on()
export function $$(sel, ctx=document){ return Array.from((ctx||document).querySelectorAll(sel)); }
export function on(el, ev, cb){ el.addEventListener(ev, cb); }