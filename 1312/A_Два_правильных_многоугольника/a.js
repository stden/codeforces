const nums = require('fs').readFileSync(0, 'utf8').split(/\s+/).filter(x => x.length > 0).map(Number);
const t = nums[0];
const ans = [];
for (let i = 0; i < t; i++) {
    const n = nums[1 + 2 * i];
    const m = nums[2 + 2 * i];
    // Вершины m-угольника — каждая (n / m)-я вершина n-угольника, значит, n должно делиться на m.
    ans.push(n % m === 0 ? 'YES' : 'NO');
}
console.log(ans.join('\n'));
