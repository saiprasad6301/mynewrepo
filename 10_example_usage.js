// Example usage of modules (put in an HTML module script type="module")
import { uid } from './03_utils.js';
import { wait } from './06_promise_utils.js';
console.log('Generated id:', uid());
await wait(100); console.log('Done waiting');