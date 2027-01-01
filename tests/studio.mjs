// Compare the shipped browser engine with the Python builder. No dependencies.
import { readFileSync } from 'node:fs';
import { spawnSync } from 'node:child_process';
import { runInNewContext } from 'node:vm';
import { strict as assert } from 'node:assert';
import { fileURLToPath } from 'node:url';

const root = fileURLToPath(new URL('../', import.meta.url));
const html = readFileSync(root + 'studio.html','utf8');
const data = JSON.parse(html.split('<script id="library" type="application/json">')[1].split('</script>')[0]);
const engine = html.split('<script id="engine">')[1].split('</script>')[0];
const compose = runInNewContext(engine + '\ncompose', {}, {timeout: 2000});
const defaults = {camera:'auto',overlay:'off',light:'scene',weather:'scene',capture:'clean',
  reference:'none',sign:'',keep:'',exclude:'',mode:'directed'};
const inputs = Object.keys(data.scenes).flatMap(example=>[{example},{example,classic:true}]);
const groups = {cameras:'camera',overlays:'overlay',lights:'light',weather:'weather',
  captures:'capture',references:'reference'};
for (const [group, field] of Object.entries(groups)) {
  for (const key of Object.keys(data.options[group])) {
    inputs.push({scene:'A rain shelter.', [field]:key});
  }
}
inputs.push({scene:'SCENE: {scene} "station" $& <script> ', sign:'南京復興  B1', keep:'Two commuters',
  exclude:'Extra passengers', reference:'scene-style', overlay:'map', light:'interior'});
const python = spawnSync(process.env.PYTHON || 'python', ['shot.py','--batch','-'], {
  cwd:root, input:inputs.map(x=>JSON.stringify(x)).join('\n'), encoding:'utf8', timeout:30000
});
assert.equal(python.status,0,python.stderr);
const records = python.stdout.trim().split(/\r?\n/).map(line=>JSON.parse(line));
assert.equal(records.length,inputs.length);
for (const [idx, request] of inputs.entries()) {
  const preset = data.scenes[request.example] ?? {};
  const state = {...defaults,...preset,...request,mode:request.classic?'classic':'directed'};
  assert.equal(compose(data,state),records[idx].prompt,JSON.stringify(request));
}
for (const scene of ['', 'SCENE: ', '   ', '[scene]', '{scene}']) {
  assert.equal(compose(data,{...defaults,scene}),'');
}
console.log(records.length+' prompt parity checks and 5 invalid inputs passed.');
