// Array helpers
export const last = arr => arr[arr.length-1];
export const chunk = (arr, size=2) => Array.from({length: Math.ceil(arr.length/size)}, (_,i)=>arr.slice(i*size, i*size+size));