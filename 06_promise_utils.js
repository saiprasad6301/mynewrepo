// Promise helpers
export const wait = ms => new Promise(r=>setTimeout(r, ms));
export async function retry(fn, attempts=3){
  let lastErr;
  for(let i=0;i<attempts;i++){ try{ return await fn(); }catch(e){ lastErr=e; } }
  throw lastErr;
}