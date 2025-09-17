// String utilities
export const capitalize = s => s && s[0].toUpperCase()+s.slice(1);
export const slugify = s => s.toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/(^-|-$)/g,'');